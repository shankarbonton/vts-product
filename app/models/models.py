from datetime import datetime
from sqlalchemy import (
    Column, Integer, String, Float, Boolean, ForeignKey, 
    DateTime, Date, Numeric, Text, JSON, Time, BigInteger, 
    UniqueConstraint, Index
)
from sqlalchemy.orm import relationship, backref
from sqlalchemy.sql import func
from sqlalchemy.dialects.postgresql import JSONB, BYTEA

from app.db.base_class import Base

class AlertReadStatus(Base):
    __tablename__ = 'alert_read_status'
    id = Column(Integer, primary_key=True)
    alert_id = Column(Integer, ForeignKey('alerts.alert_id'), nullable=False)
    read_status = Column(String())
    user_id = Column(Integer, ForeignKey('user.user_id'))

    alert = relationship('Alerts', backref=backref('read_statuses', lazy='dynamic'))
    user = relationship('User', backref=backref('alert_reads', lazy='dynamic'))

class Alerts(Base):
    __tablename__ = 'alerts'
    alert_id = Column(Integer, primary_key=True)
    alert_type = Column(String(), nullable=False)
    vehicle_id = Column(Integer, ForeignKey('vehicle.vehicle_id'), nullable=False)
    message = Column(String())
    location = Column(JSON)
    trip_id = Column(Integer, ForeignKey('trip_details.trip_id'))
    datetime = Column(DateTime)
    to_datetime = Column(DateTime)
    geofence_name = Column(String())
    duration = Column(Time)

    vehicle = relationship('Vehicle', backref=backref('alerts', lazy='dynamic'))

class DocumentReminder(Base):
    __tablename__ = 'document_reminder'
    id = Column(Integer, primary_key=True)
    document_type_id = Column(Integer, ForeignKey('document_type.id'), nullable=False)
    vehicle_id = Column(Integer, ForeignKey('vehicle.vehicle_id'), nullable=True)

    next_due_date = Column(Date, nullable=False)
    notify_before_days = Column(Integer, nullable=False)
    interval_months = Column(Integer, nullable=False)
    issuing_company = Column(String())
    amount = Column(Float, nullable=False)
    photo_front = Column(String())
    photo_back = Column(String())
    note = Column(Text)
    created_at = Column(DateTime, server_default=func.now())
    status = Column(String())

    document_type = relationship('DocumentType', backref=backref('reminders', lazy='dynamic'))
    vehicle = relationship('Vehicle', backref=backref('document_reminders', lazy='dynamic'))

class DocumentType(Base):
    __tablename__ = 'document_type'
    id = Column(Integer, primary_key=True)
    name = Column(String(), nullable=False, unique=True)
    description = Column(String())

class DriverDetails(Base):
    __tablename__ = 'driver_details'
    driver_id = Column(Integer, primary_key=True)
    driver_name = Column(String(100))
    address = Column(String(255))
    employee_id = Column(String(50))
    dob = Column(Date)
    license_number = Column(String(50))
    license_exp_date = Column(Date)
    contact_number = Column(String(50))

class FuelConsumptionDaily(Base):
    __tablename__ = 'fuel_consumption_daily'
    __table_args__ = (
        UniqueConstraint(
            'vehicle_id',
            'consumption_date',
            name='uq_fuel_daily_vehicle_date'
        ),
    )
    id = Column(Integer, primary_key=True)
    vehicle_id = Column(Integer, ForeignKey('vehicle.vehicle_id'))
    consumption_date = Column(Date, nullable=False)
    total_consumption = Column(Numeric, server_default='0')
    total_refueled = Column(Numeric, server_default='0')
    suspected_theft = Column(Numeric, server_default='0')
    created_at = Column(DateTime, server_default=func.now())
    opening_fuel = Column(Numeric, server_default='0')
    closing_fuel = Column(Numeric, server_default='0')
    opening_odometer = Column(Numeric, server_default='0')
    closing_odometer = Column(Numeric, server_default='0')
    diesel_price = Column(Numeric)

    vehicle = relationship('Vehicle', backref=backref('fuel_daily', lazy='dynamic'))

class FuelEntry(Base):
    __tablename__ = 'fuel_entry'
    fuel_id = Column(Integer, primary_key=True)
    vehicle_id = Column(Integer, ForeignKey('vehicle.vehicle_id'), nullable=False)
    trip_id = Column(Integer, ForeignKey('trip_details.trip_id'))
    date = Column(DateTime(timezone=True), nullable=False)
    liters = Column(Float, nullable=False)
    amount = Column(Float, nullable=False)
    price_per_liter = Column(Float, nullable=False)
    odometer_reading = Column(Float)
    note = Column(String())
    is_deleted = Column(Boolean, nullable=False, server_default='false')
    deleted_at = Column(DateTime(timezone=True))

    vehicle = relationship('Vehicle', backref=backref('fuel_entries', lazy='dynamic'))

class FuelEvents(Base):
    __tablename__ = 'fuel_events'
    __table_args__ = (
        Index(
            'idx_fuel_events_vehicle_time',
            'vehicle_id',
            'timestamp'
        ),
    )
    id = Column(Integer, primary_key=True)
    vehicle_id = Column(Integer, ForeignKey('vehicle.vehicle_id'))
    event_type = Column(String())
    amount = Column(Numeric)
    timestamp = Column(DateTime, nullable=False)
    odometer = Column(Numeric, server_default='0')
    vehicle = relationship('Vehicle', backref=backref('fuel_events', lazy='dynamic'))

class Geofence(Base):
    __tablename__ = 'geofence'
    geofence_id = Column(Integer, primary_key=True)
    geofence_name = Column(String(50))
    lat = Column(Float)
    long = Column(Float)
    radius = Column(Float)
    coordinates = Column(JSON)
    created_on = Column(DateTime, default=datetime.utcnow, nullable=True)
    created_by = Column(String(100))
    modified_on = Column(DateTime)
    modified_by = Column(String(100))
    geofence_geom = Column(JSON, nullable=True)

class Location(Base):
    __tablename__ = 'location'
    location_id = Column(Integer, primary_key=True)
    lat = Column(Float, nullable=False)
    long = Column(Float, nullable=False)
    address = Column(String())
    custom_labels = Column(String())
    created_on = Column(DateTime)
    location_code = Column(Integer)
    created_by = Column(String())
    modified_on = Column(DateTime)
    modified_by = Column(String())
    name = Column(String(), nullable=False)
    category = Column(String())

class Log(Base):
    __tablename__ = 'log'
    id = Column(Integer, primary_key=True)
    timestamp = Column(DateTime)
    level = Column(String())
    message = Column(Text)
    filename = Column(String())
    func_name = Column(String())
    line_no = Column(Integer)

class MapVehicleType(Base):
    __tablename__ = 'map_vehicle_type'
    id = Column(Integer, primary_key=True)
    company_id = Column(Integer, ForeignKey('company.company_id'), nullable=False)
    vehicle_type_id = Column(Integer, ForeignKey('vehicle_type.id'), nullable=False)
    speed_limit = Column(String(), nullable=False)

    company = relationship('Company', backref=backref('map_vehicle_types', lazy='dynamic'))

class Module(Base):
    __tablename__ = 'modules'
    id = Column(Integer, primary_key=True)
    module_name = Column(String(), nullable=False, unique=True)
    module_key = Column(String())

class Overspeed(Base):
    __tablename__ = 'overspeed'
    id = Column(Integer, primary_key=True)
    vehicle_number = Column(String(), nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    date = Column(DateTime, nullable=False)
    speed = Column(Float, nullable=False)

class Permission(Base):
    __tablename__ = 'permission'
    permission_id = Column(Integer, primary_key=True)
    permission_name = Column(String(), nullable=False, unique=True)
    permission_type = Column(String(), nullable=False)

class RP(Base):
    __tablename__ = 'permission_mapping'
    pid = Column(Integer, primary_key=True)
    role_id = Column(Integer, ForeignKey('role.role_id'))
    permissions = Column(JSON, nullable=False)

class Permit(Base):
    __tablename__ = 'permit'
    permit_id = Column(Integer, primary_key=True)
    permit_name = Column(String())
    expiry_date = Column(Date())

class PlantGeofence(Base):
    __tablename__ = 'plant_geofence'
    geofence_id = Column(Integer, primary_key=True)
    geofence_name = Column(String())
    lat = Column(Float)
    long = Column(Float)
    radius = Column(Float)
    coordinates = Column(JSON)
    created_on =  Column(DateTime, default=datetime.utcnow, nullable=True)
    created_by = Column(String())
    modified_on = Column(DateTime)
    modified_by = Column(String())
    geofence_geom = Column(JSON, nullable=True)

class Role(Base):
    __tablename__ = 'role'
    role_id = Column(Integer, primary_key=True)
    role_name = Column(String(), nullable=False, unique=True)

class Role_Permission(Base):
    __tablename__ = 'role_permission'
    role_permission_id = Column(Integer, primary_key=True)
    role_id = Column(Integer, ForeignKey('role.role_id'), nullable=True)
    permission_id = Column(Integer, ForeignKey('permission.permission_id'), nullable=True)
    role = relationship('Role', backref=backref('role_permissions', lazy=True))
    permission = relationship('Permission', backref=backref('role_permissions', lazy=True))

class RolePermissions(Base):
    __tablename__ = 'role_permissions'
    id = Column(Integer, primary_key=True)
    role_id = Column(Integer, ForeignKey('role.role_id'), nullable=True)
    module_id = Column(Integer, ForeignKey('modules.id'))
    submodule_id = Column(Integer, ForeignKey('submodules.id'))
    create_permission = Column(Boolean)
    read_permission = Column(Boolean)
    update_permission = Column(Boolean)
    delete_permission = Column(Boolean)
    approval_permission = Column(Boolean)

class Route(Base):
    __tablename__ = 'routes'
    route_id = Column(Integer, primary_key=True)
    route_name = Column(String(), nullable=False, unique=True)
    start_location = Column(Integer, ForeignKey('location.location_id'))
    end_location = Column(Integer, ForeignKey('location.location_id'))
    checkpoints = Column(JSON)
    route_path = Column(JSON)
    created_by = Column(Integer)
    modified_on = Column(DateTime)
    modified_by = Column(Integer)
    distance = Column(String())
    estimatedTime = Column(String())
    created_on = Column(DateTime)
    start_location_rel = relationship('Location', foreign_keys=[start_location], backref=backref('start_routes', lazy='dynamic'))
    end_location_rel = relationship('Location', foreign_keys=[end_location], backref=backref('end_routes', lazy='dynamic'))

class Component(Base):
    __tablename__ = 'components'
    id = Column(Integer, primary_key=True)
    name = Column(String())

class Company(Base):
    __tablename__ = 'company'
    company_id = Column(Integer, primary_key=True)
    name = Column(String())

class Device(Base):
    __tablename__ = 'device'
    device_id = Column(Integer, primary_key=True)
    name = Column(String())

class ServiceDetail(Base):
    __tablename__ = 'service_details'
    id = Column(Integer, primary_key=True)
    service_name = Column(String(), nullable=False)
    component_id = Column(Integer, ForeignKey('components.id', ondelete='CASCADE'), nullable=False)

    component = relationship('Component', backref=backref('service_details', lazy='dynamic', cascade="all, delete-orphan"))

class ServiceEntry(Base):
    __tablename__ = 'service_entry'
    id = Column(Integer, primary_key=True)
    date = Column(DateTime, server_default=func.now(), nullable=False)
    in_time = Column(DateTime)
    out_time = Column(DateTime)
    odo_km = Column(Float)
    odo_hr = Column(Float)
    service_type = Column(String())
    component_id = Column(Integer, ForeignKey('components.id'), nullable=False)
    service_id = Column(Integer, ForeignKey('service_details.id'), nullable=False)
    vehicle_id = Column(Integer, ForeignKey('vehicle.vehicle_id'), nullable=True)

    amount = Column(Float)
    note = Column(Text)

    component = relationship('Component')
    service = relationship('ServiceDetail')
    vehicle = relationship('Vehicle', backref=backref('service_entries', lazy='dynamic'))

class Submodule(Base):
    __tablename__ = 'submodules'
    id = Column(Integer, primary_key=True)
    module_id = Column(Integer, ForeignKey('modules.id', ondelete='CASCADE'))
    submodule_name = Column(String(), nullable=False)
    submodule_key = Column(String())
    module = relationship('Module', backref=backref('submodules', lazy='dynamic', cascade="all, delete-orphan"))

class TollEntry(Base):
    __tablename__ = 'toll_entry'
    toll_id = Column(Integer, primary_key=True)
    vehicle_id = Column(Integer, ForeignKey('vehicle.vehicle_id', ondelete='CASCADE'), nullable=False)
    trip_id = Column(Integer, ForeignKey('trip_details.trip_id', ondelete='CASCADE'), nullable=False)
    date = Column(DateTime(timezone=True), nullable=False)
    toll_name = Column(String(), nullable=False)
    vendor = Column(String(), nullable=False)
    amount = Column(Float(), nullable=False)
    is_deleted = Column(Boolean(), nullable=True, default=False, server_default='false')
    deleted_at = Column(DateTime(timezone=True))

    vehicle = relationship('Vehicle', backref='toll_entries')
    trip = relationship('TripDetails', backref='toll_entries')

class TrackingData(Base):
    __tablename__ = 'tracking_data'
    id = Column(Integer, primary_key=True)
    vendor_id = Column(String(), nullable=False)
    packet_type = Column(String())
    message_id = Column(String())
    packet_status = Column(String())
    imei = Column(String())
    vehicle_reg_no = Column(String())
    gps_fix = Column(String())
    latitude = Column(Float)
    latitude_dir = Column(String())
    longitude = Column(Float)
    longitude_dir = Column(String())
    speed = Column(Float)
    heading = Column(Float)
    altitude = Column(Float)
    network_operator_name = Column(String())
    ignition_status = Column(String())
    main_power_status = Column(String())
    main_input_voltage = Column(Float)
    internal_battery_voltage = Column(Float)
    emergency_status = Column(String())
    tamper_alert = Column(String())
    gsm_signal_strength_1 = Column(Integer)
    cell_id_1 = Column(String())
    gsm_signal_strength_2 = Column(Integer)
    cell_id_2 = Column(String())
    digital_input_status = Column(String())
    vehicle_timestamp = Column(DateTime)
    created_on = Column(DateTime)
    status = Column(String())
    fuel_level = Column(Numeric)
    odometer = Column(Numeric)

class TripDetails(Base):
    __tablename__ = 'trip_details'
    trip_id = Column(Integer, primary_key=True)
    manufacturer_depo = Column(String(), nullable=False)
    eso_name = Column(String(), nullable=False)
    eso_number = Column(BigInteger(), nullable=False)
    start_location = Column(String(), nullable=False)
    start_date = Column(DateTime(), server_default=func.now(), nullable=False)
    end_date = Column(Date())
    end_location = Column(String(), nullable=False)
    total_distance = Column(String())
    driver_number = Column(String())
    status = Column(String())
    vehicle_id = Column(Integer, ForeignKey('vehicle.vehicle_id'), nullable=False)
    route_id = Column(Integer, ForeignKey('routes.route_id'), nullable=False)
    driver_id = Column(Integer, ForeignKey('driver_details.driver_id'), nullable=False)
    trip_category = Column(String())
    is_deleted = Column(Boolean(), server_default='false')
    deleted_at = Column(DateTime())

    vehicle = relationship('Vehicle')
    route = relationship('Route')
    driver = relationship('DriverDetails')

class TripExpense(Base):
    __tablename__ = 'trip_expense'
    expense_id = Column(Integer, primary_key=True)
    trip_id = Column(Integer, ForeignKey('trip_details.trip_id'), nullable=False)
    vehicle_id = Column(Integer, ForeignKey('vehicle.vehicle_id'), nullable=False)
    vehicle = relationship('Vehicle', backref=backref('trip_expenses', lazy='dynamic'))
    total_toll_expense = Column(Float, nullable=False, server_default='0.0')
    total_fuel_expense = Column(Float, nullable=False, server_default='0.0')
    food_expense = Column(Float, nullable=False, server_default='0.0')
    stay_expense = Column(Float, nullable=False, server_default='0.0')
    maintenance_expense = Column(Float, nullable=False, server_default='0.0')
    total_expense = Column(Float, nullable=False, server_default='0.0')
    remarks = Column(String())
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at = Column(DateTime(timezone=True))
    is_deleted = Column(Boolean(), nullable=False, server_default='false')
    deleted_at = Column(DateTime(timezone=True))
    other_expense = Column(JSON)
    driver_id = Column(Integer, ForeignKey('driver_details.driver_id'), nullable=True)
    driver = relationship('DriverDetails', backref=backref('trip_expenses', lazy='dynamic'))
    trip = relationship('TripDetails', backref=backref('trip_expenses', lazy='dynamic'))

class User(Base):
    __tablename__ = 'user'
    user_id = Column(Integer, primary_key=True)
    username = Column(String(), nullable=False, unique=True)
    password = Column(String(), nullable=False)
    company_id = Column(Integer, ForeignKey('company.company_id'), nullable=False)
    role_id = Column(Integer, ForeignKey('role.role_id'), nullable=False)
    last_active = Column(DateTime)
    modified_on = Column(DateTime)
    modified_by = Column(Integer)
    contact_number = Column(String(), nullable=False, unique=True)

    company = relationship('Company')
    role = relationship('Role')

class VehicleGroup(Base):
    __tablename__ = "vehicle_groups"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(Text)
    created_by = Column(String, nullable=False)
    modified_on = Column(DateTime)
    modified_by = Column(String)
    company_id = Column(Integer, ForeignKey("company.company_id"), nullable=False)
    created_on = Column(DateTime, server_default=func.now())

class VehicleType(Base):
    __tablename__ = "vehicle_type"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    speed_limit = Column(Integer)
    company_id = Column(Integer, ForeignKey("company.company_id"))

class Vehicle(Base):
    __tablename__ = 'vehicle'
    vehicle_id = Column(Integer, primary_key=True)
    vehicle_number = Column(String(), nullable=False)
    engine_number = Column(String())
    chassis_number = Column(String())
    vehicle_status = Column(String())
    company_id = Column(Integer, ForeignKey('company.company_id'), nullable=False)
    device_id = Column(Integer, ForeignKey('device.device_id'))
    permits = Column(JSON)
    vehicle_type_id = Column(Integer, ForeignKey('vehicle_type.id'), nullable=False, server_default='1')
    last_updated = Column(DateTime)
    vehicle_incharge = Column(String())
    incharge_contact = Column(String())
    vehicle_group_id = Column(Integer, ForeignKey('vehicle_groups.id'), nullable=False, server_default='1')
    last_data = Column(JSONB)
    status = Column(String())
    ownership_type = Column(String())
    plant = Column(String())
    run_time = Column(String())
    idle_time = Column(String())
    stop_time = Column(String())
    offline_time = Column(String())
    plant_owner = Column(String())
    prev_fuel = Column(Numeric, server_default='0')
    current_fuel = Column(Numeric, server_default='0')
    is_deleted = Column(Boolean, server_default='false')
    bearing = Column(Float)
    run_time_sec = Column(BigInteger, server_default='0')
    idle_time_sec = Column(BigInteger, server_default='0')
    stop_time_sec = Column(BigInteger, server_default='0')
    in_trip = Column(Boolean, server_default='false', nullable=False)
    trip_data = Column(JSONB, nullable=True)
    company = relationship('Company')
    device = relationship('Device')

class VehicleBehaviorEvent(Base):
    __tablename__ = "vehicle_behavior_events"
    id = Column(Integer, primary_key=True)
    vehicle_id = Column(Integer, ForeignKey("vehicle.vehicle_id"), nullable=False)
    event_type = Column(String, nullable=False)
    event_time = Column(DateTime, nullable=False, server_default=func.now())
    speed = Column(Numeric)
    bearing = Column(Numeric)
    latitude = Column(Numeric)
    longitude = Column(Numeric)
    severity = Column(Numeric)
    created_at = Column(DateTime, server_default=func.now())

class VehicleDocument(Base):
    __tablename__ = "vehicle_documents"
    id = Column(Integer, primary_key=True)
    vehicle_id = Column(Integer, ForeignKey("vehicle.vehicle_id"), nullable=False)
    document_type = Column(String, nullable=False)
    document_number = Column(String, nullable=False)
    issue_date = Column(Date)
    expiry_date = Column(Date)
    file_url = Column(String)
    created_by = Column(Integer, nullable=False)
    updated_by = Column(Integer)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime)
    file = Column(BYTEA)

class VehiclePermit(Base):
    __tablename__ = "vehicle_permit"
    vehicle_permit_id = Column(Integer, primary_key=True)
    vehicle_id = Column(Integer, ForeignKey("vehicle.vehicle_id"))
    permit_id = Column(Integer, ForeignKey('permit.permit_id'))

class VehicleStatus(Base):
    __tablename__ = "vehicle_status"
    vehicle_status_id = Column(Integer, primary_key=True)
    vehicle_id = Column(Integer, ForeignKey("vehicle.vehicle_id"), nullable=False)
    geofence_id = Column(Integer, ForeignKey("geofence.geofence_id"))
    status = Column(Text)
    last_updated = Column(DateTime)

class VehicleUsageDaily(Base):
    __tablename__ = "vehicle_usage_daily"
    __table_args__ = (
        UniqueConstraint("vehicle_id", "usage_date", name="vehicle_usage_daily_vehicle_id_usage_date_key"),
    )
    id = Column(Integer, primary_key=True)
    vehicle_id = Column(Integer, ForeignKey("vehicle.vehicle_id"), nullable=False)
    usage_date = Column(Date, nullable=False)
    run_time_sec = Column(BigInteger, default=0)
    idle_time_sec = Column(BigInteger, default=0)
    stop_time_sec = Column(BigInteger, default=0)
    created_at = Column(DateTime, server_default=func.now())
    night_driving_hrs = Column(Numeric, default=0)

class ServiceReminder(Base):
    __tablename__ = "service_reminder"
    __table_args__ = (
        Index("idx_sr_status_based_due", "status", "based_on", "next_due_value"),
        Index("idx_sr_vehicle_status", "vehicle_id", "status"),
        Index("idx_sr_created_at", "created_at"),
    )
    id = Column(Integer, primary_key=True)
    vehicle_id = Column(Integer, ForeignKey("vehicle.vehicle_id"), nullable=False)
    service_name = Column(String(100))
    based_on = Column(String(10))
    last_service_value = Column(BigInteger)
    frequency = Column(Integer)
    next_due_value = Column(BigInteger)
    status = Column(String(20), default="ACTIVE")
    created_at = Column(DateTime, default=datetime.utcnow)