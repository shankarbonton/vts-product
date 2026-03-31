"""
Report generation worker.
Generates fuel and trip summary reports asynchronously via FastAPI BackgroundTasks.
"""
from datetime import date, datetime
from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.models.models import (
    FuelEntry, FuelConsumptionDaily, TripDetails, TripExpense,
    TrackingData, Vehicle
)


async def generate_fuel_daily_summary(
    db: AsyncSession,
    vehicle_id: int,
    for_date: date,
) -> Optional[FuelConsumptionDaily]:
    """
    Compute and upsert a FuelConsumptionDaily row for a vehicle on a given date.
    Called as a BackgroundTask after fuel entry creation or end-of-day cron.
    """
    # Sum all fuel entries for the day
    result = await db.execute(
        select(
            func.sum(FuelEntry.liters).label("total_refueled"),
            func.sum(FuelEntry.amount).label("total_amount"),
        )
        .filter(
            FuelEntry.vehicle_id == vehicle_id,
            func.date(FuelEntry.date) == for_date,
            FuelEntry.is_deleted == False,
        )
    )
    row = result.first()
    total_refueled = float(row.total_refueled or 0)

    # Check tracking data for odometer range
    tracking_result = await db.execute(
        select(
            func.min(TrackingData.odometer).label("opening_odo"),
            func.max(TrackingData.odometer).label("closing_odo"),
            func.min(TrackingData.fuel_level).label("closing_fuel"),
            func.max(TrackingData.fuel_level).label("opening_fuel"),
        )
        .filter(
            TrackingData.vehicle_reg_no.isnot(None),
            func.date(TrackingData.vehicle_timestamp) == for_date,
        )
    )
    td = tracking_result.first()

    # Check if record already exists
    existing = await db.execute(
        select(FuelConsumptionDaily).filter(
            FuelConsumptionDaily.vehicle_id == vehicle_id,
            FuelConsumptionDaily.consumption_date == for_date,
        )
    )
    record = existing.scalars().first()

    values = {
        "total_refueled": total_refueled,
        "opening_fuel": float(td.opening_fuel or 0) if td else 0,
        "closing_fuel": float(td.closing_fuel or 0) if td else 0,
        "opening_odometer": float(td.opening_odo or 0) if td else 0,
        "closing_odometer": float(td.closing_odo or 0) if td else 0,
    }

    if record:
        for k, v in values.items():
            setattr(record, k, v)
        db.add(record)
    else:
        record = FuelConsumptionDaily(
            vehicle_id=vehicle_id,
            consumption_date=for_date,
            **values,
        )
        db.add(record)

    await db.commit()
    await db.refresh(record)
    return record


async def generate_trip_summary(
    db: AsyncSession,
    trip_id: int,
) -> dict:
    """
    Compute a trip cost breakdown by aggregating TripExpense and TollEntry records.
    Returns a dict summary — useful for end-of-trip reports and PDF generation.
    """
    result = await db.execute(
        select(TripDetails).filter(TripDetails.trip_id == trip_id)
    )
    trip = result.scalars().first()
    if not trip:
        return {"error": f"Trip {trip_id} not found"}

    # Aggregate expenses
    expense_result = await db.execute(
        select(TripExpense).filter(
            TripExpense.trip_id == trip_id,
            TripExpense.is_deleted == False,
        )
    )
    expenses = expense_result.scalars().all()

    total_toll = sum(e.total_toll_expense or 0 for e in expenses)
    total_fuel = sum(e.total_fuel_expense or 0 for e in expenses)
    total_food = sum(e.food_expense or 0 for e in expenses)
    total_stay = sum(e.stay_expense or 0 for e in expenses)
    total_maintenance = sum(e.maintenance_expense or 0 for e in expenses)
    grand_total = sum(e.total_expense or 0 for e in expenses)

    return {
        "trip_id": trip_id,
        "vehicle_id": trip.vehicle_id,
        "status": trip.status,
        "start_date": str(trip.start_date),
        "end_date": str(trip.end_date),
        "total_distance": trip.total_distance,
        "expenses": {
            "toll": total_toll,
            "fuel": total_fuel,
            "food": total_food,
            "stay": total_stay,
            "maintenance": total_maintenance,
            "total": grand_total,
        }
    }
