"""
Alert processing worker.
Handles geofence entry/exit detection and creates Alert records.
Runs as part of GPS packet processing pipeline.
"""
import math
from datetime import datetime
from typing import Dict, Any, List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, insert
from app.models.models import Alerts, Geofence, Vehicle


def _haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Calculate distance in meters between two lat/lon points."""
    R = 6_371_000  # Earth radius in meters
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


async def check_geofence_alerts(
    db: AsyncSession,
    vehicle_id: int,
    latitude: float,
    longitude: float,
    packet_time: datetime,
):
    """
    Check all circular geofences against the current vehicle position.
    Creates 'geofence_enter' alert if the vehicle enters a known geofence.
    """
    result = await db.execute(
        select(Geofence).filter(Geofence.lat.isnot(None), Geofence.long.isnot(None))
    )
    geofences = result.scalars().all()

    for gf in geofences:
        if gf.radius is None:
            continue
        distance = _haversine_distance(latitude, longitude, gf.lat, gf.long)
        if distance <= gf.radius:
            # Vehicle is inside this geofence — create alert
            alert = Alerts(
                alert_type="geofence_enter",
                vehicle_id=vehicle_id,
                message=f"Vehicle entered geofence: {gf.geofence_name}",
                location={"latitude": latitude, "longitude": longitude},
                datetime=packet_time,
                geofence_name=gf.geofence_name,
            )
            db.add(alert)

    await db.commit()


async def create_alert(
    db: AsyncSession,
    alert_type: str,
    vehicle_id: int,
    message: str,
    location: Optional[Dict] = None,
    trip_id: Optional[int] = None,
    geofence_name: Optional[str] = None,
    at_datetime: Optional[datetime] = None,
) -> Alerts:
    """Generic helper to create an Alert record."""
    alert = Alerts(
        alert_type=alert_type,
        vehicle_id=vehicle_id,
        message=message,
        location=location,
        trip_id=trip_id,
        geofence_name=geofence_name,
        datetime=at_datetime or datetime.utcnow(),
    )
    db.add(alert)
    await db.commit()
    await db.refresh(alert)
    return alert
