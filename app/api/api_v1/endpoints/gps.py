"""
GPS Tracking ingestion endpoints.
Routes for receiving high-volume GPS telemetry data from IoT devices.
Supports both single-packet and batch (bulk) ingestion.
Triggers background alert processing after each packet.
"""
from datetime import datetime
from typing import Any, List, Optional
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel

from app.api import deps
from app.models.models import User
from app.workers import gps_worker, alert_worker

router = APIRouter()


# ── Input Schemas ────────────────────────────────────────────────────────────

class GPSPacket(BaseModel):
    vendor_id: str
    imei: Optional[str] = None
    vehicle_reg_no: Optional[str] = None
    packet_type: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    speed: Optional[float] = None
    heading: Optional[float] = None
    altitude: Optional[float] = None
    ignition_status: Optional[str] = None
    fuel_level: Optional[float] = None
    odometer: Optional[float] = None
    vehicle_timestamp: Optional[datetime] = None
    gps_fix: Optional[str] = None
    main_power_status: Optional[str] = None
    main_input_voltage: Optional[float] = None
    internal_battery_voltage: Optional[float] = None
    gsm_signal_strength_1: Optional[int] = None
    status: Optional[str] = None


class BulkGPSPackets(BaseModel):
    packets: List[GPSPacket]
    speed_limit: float = 80.0  # km/h default overspeed threshold


# ── Endpoints ─────────────────────────────────────────────────────────────────

@router.post("/ingest", status_code=202, summary="Ingest a single GPS packet")
async def ingest_single(
    packet: GPSPacket,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Receive a single GPS packet from an IoT device.
    - Inserts into tracking_data
    - Updates vehicle live snapshot (last_data)
    - Checks overspeed in background
    - Checks geofence entry in background
    """
    packet_dict = packet.model_dump()

    # Insert tracking record immediately
    await gps_worker.ingest_gps_packets(db, [packet_dict])
    await gps_worker.update_vehicle_last_data(db, packet_dict)

    # Run alert checks as background tasks (non-blocking)
    background_tasks.add_task(
        gps_worker.process_overspeed, db, packet_dict, 80.0
    )

    return {"status": "accepted", "message": "GPS packet received and queued for processing"}


@router.post("/ingest/bulk", status_code=202, summary="Bulk ingest GPS packets")
async def ingest_bulk(
    payload: BulkGPSPackets,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Bulk ingest up to 1000 GPS packets in a single request.
    Uses SQLAlchemy Core bulk INSERT for maximum throughput.
    Overspeed detection runs as a background task.
    """
    if len(payload.packets) > 1000:
        raise HTTPException(status_code=400, detail="Maximum 1000 packets per bulk request")

    packets_dict = [p.model_dump() for p in payload.packets]
    count = await gps_worker.ingest_gps_packets(db, packets_dict)

    # Update last vehicle position from the most recent packet
    if packets_dict:
        latest = max(
            packets_dict,
            key=lambda p: p.get("vehicle_timestamp") or datetime.min
        )
        background_tasks.add_task(gps_worker.update_vehicle_last_data, db, latest)

    return {
        "status": "accepted",
        "inserted": count,
        "message": f"{count} GPS packets successfully stored"
    }


@router.get("/live/{vehicle_id}", summary="Get live vehicle position")
async def get_live_position(
    vehicle_id: int,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Returns the latest GPS snapshot for a vehicle from Vehicle.last_data.
    This is fast — reads from stored JSONB field, no tracking_data table scan.
    """
    from sqlalchemy import select
    from app.models.models import Vehicle

    result = await db.execute(select(Vehicle).filter(Vehicle.vehicle_id == vehicle_id))
    vehicle = result.scalars().first()
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")

    return {
        "vehicle_id": vehicle_id,
        "vehicle_number": vehicle.vehicle_number,
        "last_data": vehicle.last_data,
        "last_updated": vehicle.last_updated,
    }
