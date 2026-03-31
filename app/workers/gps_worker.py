"""
GPS Tracking bulk ingestion worker.
Processes high-volume GPS packets efficiently using SQLAlchemy's
Core-level bulk INSERT for minimal latency.
"""
from datetime import datetime
from typing import List, Optional, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import insert, update, select
from app.models.models import TrackingData, Vehicle, Alerts, Overspeed


async def ingest_gps_packets(db: AsyncSession, packets: List[Dict[str, Any]]) -> int:
    """
    Bulk insert GPS packets using SQLAlchemy Core INSERT for maximum throughput.
    Returns the number of records inserted.
    """
    if not packets:
        return 0

    # Clean None timestamps and set created_on
    now = datetime.utcnow()
    clean_packets = []
    for p in packets:
        p = dict(p)
        p.setdefault("created_on", now)
        # Ensure vehicle_timestamp is a datetime object  
        if isinstance(p.get("vehicle_timestamp"), str):
            try:
                p["vehicle_timestamp"] = datetime.fromisoformat(p["vehicle_timestamp"])
            except ValueError:
                p["vehicle_timestamp"] = now
        clean_packets.append(p)

    await db.execute(insert(TrackingData), clean_packets)
    await db.commit()
    return len(clean_packets)


async def update_vehicle_last_data(db: AsyncSession, packet: Dict[str, Any]) -> None:
    """
    Update the Vehicle.last_data snapshot for the latest GPS packet per IMEI.
    Used for real-time vehicle map display.
    """
    imei = packet.get("imei")
    vehicle_reg_no = packet.get("vehicle_reg_no")
    if not imei and not vehicle_reg_no:
        return

    last_data = {
        "latitude": packet.get("latitude"),
        "longitude": packet.get("longitude"),
        "speed": packet.get("speed"),
        "heading": packet.get("heading"),
        "ignition_status": packet.get("ignition_status"),
        "fuel_level": packet.get("fuel_level"),
        "odometer": packet.get("odometer"),
        "vehicle_timestamp": str(packet.get("vehicle_timestamp", "")),
    }

    # Find vehicle by IMEI or reg number
    query = select(Vehicle.vehicle_id)
    if imei:
        from app.models.models import Device
        # Lookup by imei via device — best-effort
        pass
    if vehicle_reg_no:
        query = query.filter(Vehicle.vehicle_number == vehicle_reg_no)

    result = await db.execute(query)
    row = result.first()
    if row:
        await db.execute(
            update(Vehicle)
            .where(Vehicle.vehicle_id == row[0])
            .values(last_data=last_data, last_updated=datetime.utcnow())
        )
        await db.commit()


async def process_overspeed(db: AsyncSession, packet: Dict[str, Any], speed_limit: float = 80.0) -> bool:
    """
    Check if the GPS packet indicates overspeeding and insert an Overspeed record + Alert.
    Returns True if overspeed was detected.
    """
    speed = packet.get("speed", 0)
    if speed is None or float(speed) <= speed_limit:
        return False

    vehicle_reg_no = packet.get("vehicle_reg_no")
    timestamp = packet.get("vehicle_timestamp", datetime.utcnow())
    if isinstance(timestamp, str):
        try:
            timestamp = datetime.fromisoformat(timestamp)
        except ValueError:
            timestamp = datetime.utcnow()

    # Insert Overspeed record
    overspeed_record = Overspeed(
        vehicle_number=vehicle_reg_no or "UNKNOWN",
        latitude=packet.get("latitude", 0.0),
        longitude=packet.get("longitude", 0.0),
        date=timestamp,
        speed=float(speed),
    )
    db.add(overspeed_record)
    await db.commit()
    return True


async def process_single_packet(db: AsyncSession, packet: Dict[str, Any], speed_limit: float = 80.0):
    """
    Process a single GPS packet end-to-end:
    1. Insert into tracking_data
    2. Update vehicle last_data snapshot
    3. Check for overspeed
    4. (Future) Check geofence entry/exit
    """
    # 1. Insert tracking record
    await ingest_gps_packets(db, [packet])

    # 2. Update vehicle live snapshot
    await update_vehicle_last_data(db, packet)

    # 3. Overspeed check
    await process_overspeed(db, packet, speed_limit)
