"""
Report generation endpoints.
Provides fuel consumption daily summaries and trip expense reports.
Heavy computation runs as background tasks.
"""
from datetime import date, datetime
from typing import Any
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.models import User
from app.workers import report_worker

router = APIRouter()


@router.post(
    "/fuel/daily/{vehicle_id}",
    status_code=202,
    summary="Generate fuel daily summary for a vehicle"
)
async def generate_fuel_daily(
    vehicle_id: int,
    for_date: date,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Trigger fuel daily summary generation for a vehicle on a given date.
    Aggregates FuelEntry records and TrackingData odometer/fuel readings.
    Result is stored in fuel_consumption_daily table.
    """
    background_tasks.add_task(
        report_worker.generate_fuel_daily_summary, db, vehicle_id, for_date
    )
    return {
        "status": "queued",
        "message": f"Fuel daily summary for vehicle {vehicle_id} on {for_date} is being generated"
    }


@router.get(
    "/fuel/daily/{vehicle_id}",
    summary="Get fuel daily summary for a vehicle on a date"
)
async def get_fuel_daily(
    vehicle_id: int,
    for_date: date,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Retrieve the stored fuel daily summary for a vehicle on a given date.
    """
    from sqlalchemy import select
    from app.models.models import FuelConsumptionDaily

    result = await db.execute(
        select(FuelConsumptionDaily).filter(
            FuelConsumptionDaily.vehicle_id == vehicle_id,
            FuelConsumptionDaily.consumption_date == for_date,
        )
    )
    record = result.scalars().first()
    if not record:
        raise HTTPException(
            status_code=404,
            detail=f"No fuel summary found for vehicle {vehicle_id} on {for_date}"
        )
    return {
        "vehicle_id": record.vehicle_id,
        "date": str(record.consumption_date),
        "total_refueled": float(record.total_refueled or 0),
        "total_consumption": float(record.total_consumption or 0),
        "opening_fuel": float(record.opening_fuel or 0),
        "closing_fuel": float(record.closing_fuel or 0),
        "opening_odometer": float(record.opening_odometer or 0),
        "closing_odometer": float(record.closing_odometer or 0),
        "suspected_theft": float(record.suspected_theft or 0),
    }


@router.get(
    "/trip/{trip_id}",
    summary="Get trip expense summary"
)
async def get_trip_report(
    trip_id: int,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Fetch a complete trip cost breakdown: toll, fuel, food, stay, maintenance.
    """
    report = await report_worker.generate_trip_summary(db, trip_id=trip_id)
    if "error" in report:
        raise HTTPException(status_code=404, detail=report["error"])
    return report
