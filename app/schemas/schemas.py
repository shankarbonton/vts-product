from datetime import datetime
from typing import Optional, Any
from pydantic import BaseModel, ConfigDict
from datetime import date
from datetime import time

class AlertReadStatusBase(BaseModel):
    alert_id: int
    read_status: Optional[str] = None
    user_id: Optional[int] = None

class AlertReadStatusCreate(AlertReadStatusBase):
    pass

class AlertReadStatusUpdate(BaseModel):
    alert_id: Optional[int] = None
    read_status: Optional[str] = None
    user_id: Optional[int] = None

class AlertReadStatusInDBBase(AlertReadStatusBase):
    id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class AlertReadStatus(AlertReadStatusInDBBase):
    pass


class AlertsBase(BaseModel):
    alert_type: str
    vehicle_id: int
    message: Optional[str] = None
    location: Optional[Any] = None
    trip_id: Optional[int] = None
    datetime: Optional[datetime] = None
    to_datetime: Optional[datetime] = None
    geofence_name: Optional[str] = None
    duration: Optional[time] = None

class AlertsCreate(AlertsBase):
    pass

class AlertsUpdate(BaseModel):
    alert_type: Optional[str] = None
    vehicle_id: Optional[int] = None
    message: Optional[str] = None
    location: Optional[Any] = None
    trip_id: Optional[int] = None
    datetime: Optional[datetime] = None
    to_datetime: Optional[datetime] = None
    geofence_name: Optional[str] = None
    duration: Optional[time] = None

class AlertsInDBBase(AlertsBase):
    alert_id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class Alerts(AlertsInDBBase):
    pass


class CompanyBase(BaseModel):
    name: Optional[str] = None

class CompanyCreate(CompanyBase):
    pass

class CompanyUpdate(BaseModel):
    name: Optional[str] = None

class CompanyInDBBase(CompanyBase):
    company_id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class Company(CompanyInDBBase):
    pass


class ComponentBase(BaseModel):
    name: Optional[str] = None

class ComponentCreate(ComponentBase):
    pass

class ComponentUpdate(BaseModel):
    name: Optional[str] = None

class ComponentInDBBase(ComponentBase):
    id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class Component(ComponentInDBBase):
    pass


class DeviceBase(BaseModel):
    name: Optional[str] = None

class DeviceCreate(DeviceBase):
    pass

class DeviceUpdate(BaseModel):
    name: Optional[str] = None

class DeviceInDBBase(DeviceBase):
    device_id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class Device(DeviceInDBBase):
    pass


class DocumentReminderBase(BaseModel):
    document_type_id: int
    vehicle_id: Optional[int] = None
    next_due_date: date
    notify_before_days: int
    interval_months: int
    issuing_company: Optional[str] = None
    amount: float
    photo_front: Optional[str] = None
    photo_back: Optional[str] = None
    note: Optional[str] = None
    status: Optional[str] = None

class DocumentReminderCreate(DocumentReminderBase):
    pass

class DocumentReminderUpdate(BaseModel):
    document_type_id: Optional[int] = None
    vehicle_id: Optional[int] = None
    next_due_date: Optional[date] = None
    notify_before_days: Optional[int] = None
    interval_months: Optional[int] = None
    issuing_company: Optional[str] = None
    amount: Optional[float] = None
    photo_front: Optional[str] = None
    photo_back: Optional[str] = None
    note: Optional[str] = None
    status: Optional[str] = None

class DocumentReminderInDBBase(DocumentReminderBase):
    id: Optional[int] = None
    created_at: Optional[datetime] = None
    model_config = ConfigDict(from_attributes=True)

class DocumentReminder(DocumentReminderInDBBase):
    pass


class DocumentTypeBase(BaseModel):
    name: str
    description: Optional[str] = None

class DocumentTypeCreate(DocumentTypeBase):
    pass

class DocumentTypeUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None

class DocumentTypeInDBBase(DocumentTypeBase):
    id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class DocumentType(DocumentTypeInDBBase):
    pass


class DriverDetailsBase(BaseModel):
    driver_name: Optional[str] = None
    address: Optional[str] = None
    employee_id: Optional[str] = None
    dob: Optional[date] = None
    license_number: Optional[str] = None
    license_exp_date: Optional[date] = None
    contact_number: Optional[str] = None

class DriverDetailsCreate(DriverDetailsBase):
    pass

class DriverDetailsUpdate(BaseModel):
    driver_name: Optional[str] = None
    address: Optional[str] = None
    employee_id: Optional[str] = None
    dob: Optional[date] = None
    license_number: Optional[str] = None
    license_exp_date: Optional[date] = None
    contact_number: Optional[str] = None

class DriverDetailsInDBBase(DriverDetailsBase):
    driver_id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class DriverDetails(DriverDetailsInDBBase):
    pass


class FuelConsumptionDailyBase(BaseModel):
    vehicle_id: Optional[int] = None
    consumption_date: date
    diesel_price: Optional[float] = None

class FuelConsumptionDailyCreate(FuelConsumptionDailyBase):
    pass

class FuelConsumptionDailyUpdate(BaseModel):
    vehicle_id: Optional[int] = None
    consumption_date: Optional[date] = None
    diesel_price: Optional[float] = None

class FuelConsumptionDailyInDBBase(FuelConsumptionDailyBase):
    id: Optional[int] = None
    total_consumption: Optional[float] = None
    total_refueled: Optional[float] = None
    suspected_theft: Optional[float] = None
    created_at: Optional[datetime] = None
    opening_fuel: Optional[float] = None
    closing_fuel: Optional[float] = None
    opening_odometer: Optional[float] = None
    closing_odometer: Optional[float] = None
    model_config = ConfigDict(from_attributes=True)

class FuelConsumptionDaily(FuelConsumptionDailyInDBBase):
    pass


class FuelEntryBase(BaseModel):
    vehicle_id: int
    trip_id: Optional[int] = None
    date: datetime
    liters: float
    amount: float
    price_per_liter: float
    odometer_reading: Optional[float] = None
    note: Optional[str] = None
    deleted_at: Optional[datetime] = None

class FuelEntryCreate(FuelEntryBase):
    pass

class FuelEntryUpdate(BaseModel):
    vehicle_id: Optional[int] = None
    trip_id: Optional[int] = None
    date: Optional[datetime] = None
    liters: Optional[float] = None
    amount: Optional[float] = None
    price_per_liter: Optional[float] = None
    odometer_reading: Optional[float] = None
    note: Optional[str] = None
    deleted_at: Optional[datetime] = None

class FuelEntryInDBBase(FuelEntryBase):
    fuel_id: Optional[int] = None
    is_deleted: Optional[bool] = None
    model_config = ConfigDict(from_attributes=True)

class FuelEntry(FuelEntryInDBBase):
    pass


class FuelEventsBase(BaseModel):
    vehicle_id: Optional[int] = None
    event_type: Optional[str] = None
    amount: Optional[float] = None
    timestamp: datetime

class FuelEventsCreate(FuelEventsBase):
    pass

class FuelEventsUpdate(BaseModel):
    vehicle_id: Optional[int] = None
    event_type: Optional[str] = None
    amount: Optional[float] = None
    timestamp: Optional[datetime] = None

class FuelEventsInDBBase(FuelEventsBase):
    id: Optional[int] = None
    odometer: Optional[float] = None
    model_config = ConfigDict(from_attributes=True)

class FuelEvents(FuelEventsInDBBase):
    pass


class GeofenceBase(BaseModel):
    geofence_name: Optional[str] = None
    lat: Optional[float] = None
    long: Optional[float] = None
    radius: Optional[float] = None
    coordinates: Optional[Any] = None
    created_by: Optional[str] = None
    modified_on: Optional[datetime] = None
    modified_by: Optional[str] = None
    geofence_geom: Optional[Any] = None

class GeofenceCreate(GeofenceBase):
    pass

class GeofenceUpdate(BaseModel):
    geofence_name: Optional[str] = None
    lat: Optional[float] = None
    long: Optional[float] = None
    radius: Optional[float] = None
    coordinates: Optional[Any] = None
    created_by: Optional[str] = None
    modified_on: Optional[datetime] = None
    modified_by: Optional[str] = None
    geofence_geom: Optional[Any] = None

class GeofenceInDBBase(GeofenceBase):
    geofence_id: Optional[int] = None
    created_on: Optional[datetime] = None
    model_config = ConfigDict(from_attributes=True)

class Geofence(GeofenceInDBBase):
    pass


class LocationBase(BaseModel):
    lat: float
    long: float
    address: Optional[str] = None
    custom_labels: Optional[str] = None
    created_on: Optional[datetime] = None
    location_code: Optional[int] = None
    created_by: Optional[str] = None
    modified_on: Optional[datetime] = None
    modified_by: Optional[str] = None
    name: str
    category: Optional[str] = None

class LocationCreate(LocationBase):
    pass

class LocationUpdate(BaseModel):
    lat: Optional[float] = None
    long: Optional[float] = None
    address: Optional[str] = None
    custom_labels: Optional[str] = None
    created_on: Optional[datetime] = None
    location_code: Optional[int] = None
    created_by: Optional[str] = None
    modified_on: Optional[datetime] = None
    modified_by: Optional[str] = None
    name: Optional[str] = None
    category: Optional[str] = None

class LocationInDBBase(LocationBase):
    location_id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class Location(LocationInDBBase):
    pass


class LogBase(BaseModel):
    timestamp: Optional[datetime] = None
    level: Optional[str] = None
    message: Optional[str] = None
    filename: Optional[str] = None
    func_name: Optional[str] = None
    line_no: Optional[int] = None

class LogCreate(LogBase):
    pass

class LogUpdate(BaseModel):
    timestamp: Optional[datetime] = None
    level: Optional[str] = None
    message: Optional[str] = None
    filename: Optional[str] = None
    func_name: Optional[str] = None
    line_no: Optional[int] = None

class LogInDBBase(LogBase):
    id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class Log(LogInDBBase):
    pass


class MapVehicleTypeBase(BaseModel):
    company_id: int
    vehicle_type_id: int
    speed_limit: str

class MapVehicleTypeCreate(MapVehicleTypeBase):
    pass

class MapVehicleTypeUpdate(BaseModel):
    company_id: Optional[int] = None
    vehicle_type_id: Optional[int] = None
    speed_limit: Optional[str] = None

class MapVehicleTypeInDBBase(MapVehicleTypeBase):
    id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class MapVehicleType(MapVehicleTypeInDBBase):
    pass


class ModuleBase(BaseModel):
    module_name: str
    module_key: Optional[str] = None

class ModuleCreate(ModuleBase):
    pass

class ModuleUpdate(BaseModel):
    module_name: Optional[str] = None
    module_key: Optional[str] = None

class ModuleInDBBase(ModuleBase):
    id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class Module(ModuleInDBBase):
    pass


class OverspeedBase(BaseModel):
    vehicle_number: str
    latitude: float
    longitude: float
    date: datetime
    speed: float

class OverspeedCreate(OverspeedBase):
    pass

class OverspeedUpdate(BaseModel):
    vehicle_number: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    date: Optional[datetime] = None
    speed: Optional[float] = None

class OverspeedInDBBase(OverspeedBase):
    id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class Overspeed(OverspeedInDBBase):
    pass


class PermissionBase(BaseModel):
    permission_name: str
    permission_type: str

class PermissionCreate(PermissionBase):
    pass

class PermissionUpdate(BaseModel):
    permission_name: Optional[str] = None
    permission_type: Optional[str] = None

class PermissionInDBBase(PermissionBase):
    permission_id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class Permission(PermissionInDBBase):
    pass


class PermitBase(BaseModel):
    permit_name: Optional[str] = None
    expiry_date: Optional[date] = None

class PermitCreate(PermitBase):
    pass

class PermitUpdate(BaseModel):
    permit_name: Optional[str] = None
    expiry_date: Optional[date] = None

class PermitInDBBase(PermitBase):
    permit_id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class Permit(PermitInDBBase):
    pass


class PlantGeofenceBase(BaseModel):
    geofence_name: Optional[str] = None
    lat: Optional[float] = None
    long: Optional[float] = None
    radius: Optional[float] = None
    coordinates: Optional[Any] = None
    created_by: Optional[str] = None
    modified_on: Optional[datetime] = None
    modified_by: Optional[str] = None
    geofence_geom: Optional[Any] = None

class PlantGeofenceCreate(PlantGeofenceBase):
    pass

class PlantGeofenceUpdate(BaseModel):
    geofence_name: Optional[str] = None
    lat: Optional[float] = None
    long: Optional[float] = None
    radius: Optional[float] = None
    coordinates: Optional[Any] = None
    created_by: Optional[str] = None
    modified_on: Optional[datetime] = None
    modified_by: Optional[str] = None
    geofence_geom: Optional[Any] = None

class PlantGeofenceInDBBase(PlantGeofenceBase):
    geofence_id: Optional[int] = None
    created_on: Optional[datetime] = None
    model_config = ConfigDict(from_attributes=True)

class PlantGeofence(PlantGeofenceInDBBase):
    pass


class RPBase(BaseModel):
    role_id: Optional[int] = None
    permissions: Any

class RPCreate(RPBase):
    pass

class RPUpdate(BaseModel):
    role_id: Optional[int] = None
    permissions: Optional[Any] = None

class RPInDBBase(RPBase):
    pid: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class RP(RPInDBBase):
    pass


class RoleBase(BaseModel):
    role_name: str

class RoleCreate(RoleBase):
    pass

class RoleUpdate(BaseModel):
    role_name: Optional[str] = None

class RoleInDBBase(RoleBase):
    role_id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class Role(RoleInDBBase):
    pass


class RolePermissionsBase(BaseModel):
    role_id: Optional[int] = None
    module_id: Optional[int] = None
    submodule_id: Optional[int] = None
    create_permission: Optional[bool] = None
    read_permission: Optional[bool] = None
    update_permission: Optional[bool] = None
    delete_permission: Optional[bool] = None
    approval_permission: Optional[bool] = None

class RolePermissionsCreate(RolePermissionsBase):
    pass

class RolePermissionsUpdate(BaseModel):
    role_id: Optional[int] = None
    module_id: Optional[int] = None
    submodule_id: Optional[int] = None
    create_permission: Optional[bool] = None
    read_permission: Optional[bool] = None
    update_permission: Optional[bool] = None
    delete_permission: Optional[bool] = None
    approval_permission: Optional[bool] = None

class RolePermissionsInDBBase(RolePermissionsBase):
    id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class RolePermissions(RolePermissionsInDBBase):
    pass


class Role_PermissionBase(BaseModel):
    role_id: Optional[int] = None
    permission_id: Optional[int] = None

class Role_PermissionCreate(Role_PermissionBase):
    pass

class Role_PermissionUpdate(BaseModel):
    role_id: Optional[int] = None
    permission_id: Optional[int] = None

class Role_PermissionInDBBase(Role_PermissionBase):
    role_permission_id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class Role_Permission(Role_PermissionInDBBase):
    pass


class RouteBase(BaseModel):
    route_name: str
    start_location: Optional[int] = None
    end_location: Optional[int] = None
    checkpoints: Optional[Any] = None
    route_path: Optional[Any] = None
    created_by: Optional[int] = None
    modified_on: Optional[datetime] = None
    modified_by: Optional[int] = None
    distance: Optional[str] = None
    estimatedTime: Optional[str] = None
    created_on: Optional[datetime] = None

class RouteCreate(RouteBase):
    pass

class RouteUpdate(BaseModel):
    route_name: Optional[str] = None
    start_location: Optional[int] = None
    end_location: Optional[int] = None
    checkpoints: Optional[Any] = None
    route_path: Optional[Any] = None
    created_by: Optional[int] = None
    modified_on: Optional[datetime] = None
    modified_by: Optional[int] = None
    distance: Optional[str] = None
    estimatedTime: Optional[str] = None
    created_on: Optional[datetime] = None

class RouteInDBBase(RouteBase):
    route_id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class Route(RouteInDBBase):
    pass


class ServiceDetailBase(BaseModel):
    service_name: str
    component_id: int

class ServiceDetailCreate(ServiceDetailBase):
    pass

class ServiceDetailUpdate(BaseModel):
    service_name: Optional[str] = None
    component_id: Optional[int] = None

class ServiceDetailInDBBase(ServiceDetailBase):
    id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class ServiceDetail(ServiceDetailInDBBase):
    pass


class ServiceEntryBase(BaseModel):
    in_time: Optional[datetime] = None
    out_time: Optional[datetime] = None
    odo_km: Optional[float] = None
    odo_hr: Optional[float] = None
    service_type: Optional[str] = None
    component_id: int
    service_id: int
    vehicle_id: Optional[int] = None
    amount: Optional[float] = None
    note: Optional[str] = None

class ServiceEntryCreate(ServiceEntryBase):
    pass

class ServiceEntryUpdate(BaseModel):
    in_time: Optional[datetime] = None
    out_time: Optional[datetime] = None
    odo_km: Optional[float] = None
    odo_hr: Optional[float] = None
    service_type: Optional[str] = None
    component_id: Optional[int] = None
    service_id: Optional[int] = None
    vehicle_id: Optional[int] = None
    amount: Optional[float] = None
    note: Optional[str] = None

class ServiceEntryInDBBase(ServiceEntryBase):
    id: Optional[int] = None
    date: Optional[datetime] = None
    model_config = ConfigDict(from_attributes=True)

class ServiceEntry(ServiceEntryInDBBase):
    pass


class ServiceReminderBase(BaseModel):
    vehicle_id: int
    service_name: Optional[str] = None
    based_on: Optional[str] = None
    last_service_value: Optional[int] = None
    frequency: Optional[int] = None
    next_due_value: Optional[int] = None

class ServiceReminderCreate(ServiceReminderBase):
    pass

class ServiceReminderUpdate(BaseModel):
    vehicle_id: Optional[int] = None
    service_name: Optional[str] = None
    based_on: Optional[str] = None
    last_service_value: Optional[int] = None
    frequency: Optional[int] = None
    next_due_value: Optional[int] = None

class ServiceReminderInDBBase(ServiceReminderBase):
    id: Optional[int] = None
    status: Optional[str] = None
    created_at: Optional[datetime] = None
    model_config = ConfigDict(from_attributes=True)

class ServiceReminder(ServiceReminderInDBBase):
    pass


class SubmoduleBase(BaseModel):
    module_id: Optional[int] = None
    submodule_name: str
    submodule_key: Optional[str] = None

class SubmoduleCreate(SubmoduleBase):
    pass

class SubmoduleUpdate(BaseModel):
    module_id: Optional[int] = None
    submodule_name: Optional[str] = None
    submodule_key: Optional[str] = None

class SubmoduleInDBBase(SubmoduleBase):
    id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class Submodule(SubmoduleInDBBase):
    pass


class TollEntryBase(BaseModel):
    vehicle_id: int
    trip_id: int
    date: datetime
    toll_name: str
    vendor: str
    amount: float
    deleted_at: Optional[datetime] = None

class TollEntryCreate(TollEntryBase):
    pass

class TollEntryUpdate(BaseModel):
    vehicle_id: Optional[int] = None
    trip_id: Optional[int] = None
    date: Optional[datetime] = None
    toll_name: Optional[str] = None
    vendor: Optional[str] = None
    amount: Optional[float] = None
    deleted_at: Optional[datetime] = None

class TollEntryInDBBase(TollEntryBase):
    toll_id: Optional[int] = None
    is_deleted: Optional[bool] = None
    model_config = ConfigDict(from_attributes=True)

class TollEntry(TollEntryInDBBase):
    pass


class TrackingDataBase(BaseModel):
    vendor_id: str
    packet_type: Optional[str] = None
    message_id: Optional[str] = None
    packet_status: Optional[str] = None
    imei: Optional[str] = None
    vehicle_reg_no: Optional[str] = None
    gps_fix: Optional[str] = None
    latitude: Optional[float] = None
    latitude_dir: Optional[str] = None
    longitude: Optional[float] = None
    longitude_dir: Optional[str] = None
    speed: Optional[float] = None
    heading: Optional[float] = None
    altitude: Optional[float] = None
    network_operator_name: Optional[str] = None
    ignition_status: Optional[str] = None
    main_power_status: Optional[str] = None
    main_input_voltage: Optional[float] = None
    internal_battery_voltage: Optional[float] = None
    emergency_status: Optional[str] = None
    tamper_alert: Optional[str] = None
    gsm_signal_strength_1: Optional[int] = None
    cell_id_1: Optional[str] = None
    gsm_signal_strength_2: Optional[int] = None
    cell_id_2: Optional[str] = None
    digital_input_status: Optional[str] = None
    vehicle_timestamp: Optional[datetime] = None
    created_on: Optional[datetime] = None
    status: Optional[str] = None
    fuel_level: Optional[float] = None
    odometer: Optional[float] = None

class TrackingDataCreate(TrackingDataBase):
    pass

class TrackingDataUpdate(BaseModel):
    vendor_id: Optional[str] = None
    packet_type: Optional[str] = None
    message_id: Optional[str] = None
    packet_status: Optional[str] = None
    imei: Optional[str] = None
    vehicle_reg_no: Optional[str] = None
    gps_fix: Optional[str] = None
    latitude: Optional[float] = None
    latitude_dir: Optional[str] = None
    longitude: Optional[float] = None
    longitude_dir: Optional[str] = None
    speed: Optional[float] = None
    heading: Optional[float] = None
    altitude: Optional[float] = None
    network_operator_name: Optional[str] = None
    ignition_status: Optional[str] = None
    main_power_status: Optional[str] = None
    main_input_voltage: Optional[float] = None
    internal_battery_voltage: Optional[float] = None
    emergency_status: Optional[str] = None
    tamper_alert: Optional[str] = None
    gsm_signal_strength_1: Optional[int] = None
    cell_id_1: Optional[str] = None
    gsm_signal_strength_2: Optional[int] = None
    cell_id_2: Optional[str] = None
    digital_input_status: Optional[str] = None
    vehicle_timestamp: Optional[datetime] = None
    created_on: Optional[datetime] = None
    status: Optional[str] = None
    fuel_level: Optional[float] = None
    odometer: Optional[float] = None

class TrackingDataInDBBase(TrackingDataBase):
    id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class TrackingData(TrackingDataInDBBase):
    pass


class TripDetailsBase(BaseModel):
    manufacturer_depo: str
    eso_name: str
    eso_number: int
    start_location: str
    end_date: Optional[date] = None
    end_location: str
    total_distance: Optional[str] = None
    driver_number: Optional[str] = None
    status: Optional[str] = None
    vehicle_id: int
    route_id: int
    driver_id: int
    trip_category: Optional[str] = None
    deleted_at: Optional[datetime] = None

class TripDetailsCreate(TripDetailsBase):
    pass

class TripDetailsUpdate(BaseModel):
    manufacturer_depo: Optional[str] = None
    eso_name: Optional[str] = None
    eso_number: Optional[int] = None
    start_location: Optional[str] = None
    end_date: Optional[date] = None
    end_location: Optional[str] = None
    total_distance: Optional[str] = None
    driver_number: Optional[str] = None
    status: Optional[str] = None
    vehicle_id: Optional[int] = None
    route_id: Optional[int] = None
    driver_id: Optional[int] = None
    trip_category: Optional[str] = None
    deleted_at: Optional[datetime] = None

class TripDetailsInDBBase(TripDetailsBase):
    trip_id: Optional[int] = None
    start_date: Optional[datetime] = None
    is_deleted: Optional[bool] = None
    model_config = ConfigDict(from_attributes=True)

class TripDetails(TripDetailsInDBBase):
    pass


class TripExpenseBase(BaseModel):
    trip_id: int
    vehicle_id: int
    remarks: Optional[str] = None
    updated_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None
    other_expense: Optional[Any] = None
    driver_id: Optional[int] = None

class TripExpenseCreate(TripExpenseBase):
    pass

class TripExpenseUpdate(BaseModel):
    trip_id: Optional[int] = None
    vehicle_id: Optional[int] = None
    remarks: Optional[str] = None
    updated_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None
    other_expense: Optional[Any] = None
    driver_id: Optional[int] = None

class TripExpenseInDBBase(TripExpenseBase):
    expense_id: Optional[int] = None
    total_toll_expense: Optional[float] = None
    total_fuel_expense: Optional[float] = None
    food_expense: Optional[float] = None
    stay_expense: Optional[float] = None
    maintenance_expense: Optional[float] = None
    total_expense: Optional[float] = None
    created_at: Optional[datetime] = None
    is_deleted: Optional[bool] = None
    model_config = ConfigDict(from_attributes=True)

class TripExpense(TripExpenseInDBBase):
    pass


class UserBase(BaseModel):
    username: str
    password: str
    company_id: int
    role_id: int
    last_active: Optional[datetime] = None
    modified_on: Optional[datetime] = None
    modified_by: Optional[int] = None
    contact_number: str

class UserCreate(UserBase):
    pass

class UserUpdate(BaseModel):
    username: Optional[str] = None
    password: Optional[str] = None
    company_id: Optional[int] = None
    role_id: Optional[int] = None
    last_active: Optional[datetime] = None
    modified_on: Optional[datetime] = None
    modified_by: Optional[int] = None
    contact_number: Optional[str] = None

class UserInDBBase(UserBase):
    user_id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class User(UserInDBBase):
    pass


class VehicleBase(BaseModel):
    vehicle_number: str
    engine_number: Optional[str] = None
    chassis_number: Optional[str] = None
    vehicle_status: Optional[str] = None
    company_id: int
    device_id: Optional[int] = None
    permits: Optional[Any] = None
    last_updated: Optional[datetime] = None
    vehicle_incharge: Optional[str] = None
    incharge_contact: Optional[str] = None
    last_data: Optional[Any] = None
    status: Optional[str] = None
    ownership_type: Optional[str] = None
    plant: Optional[str] = None
    run_time: Optional[str] = None
    idle_time: Optional[str] = None
    stop_time: Optional[str] = None
    offline_time: Optional[str] = None
    plant_owner: Optional[str] = None
    bearing: Optional[float] = None
    trip_data: Optional[Any] = None

class VehicleCreate(VehicleBase):
    pass

class VehicleUpdate(BaseModel):
    vehicle_number: Optional[str] = None
    engine_number: Optional[str] = None
    chassis_number: Optional[str] = None
    vehicle_status: Optional[str] = None
    company_id: Optional[int] = None
    device_id: Optional[int] = None
    permits: Optional[Any] = None
    last_updated: Optional[datetime] = None
    vehicle_incharge: Optional[str] = None
    incharge_contact: Optional[str] = None
    last_data: Optional[Any] = None
    status: Optional[str] = None
    ownership_type: Optional[str] = None
    plant: Optional[str] = None
    run_time: Optional[str] = None
    idle_time: Optional[str] = None
    stop_time: Optional[str] = None
    offline_time: Optional[str] = None
    plant_owner: Optional[str] = None
    bearing: Optional[float] = None
    trip_data: Optional[Any] = None

class VehicleInDBBase(VehicleBase):
    vehicle_id: Optional[int] = None
    vehicle_type_id: Optional[int] = None
    vehicle_group_id: Optional[int] = None
    prev_fuel: Optional[float] = None
    current_fuel: Optional[float] = None
    is_deleted: Optional[bool] = None
    run_time_sec: Optional[int] = None
    idle_time_sec: Optional[int] = None
    stop_time_sec: Optional[int] = None
    in_trip: Optional[bool] = None
    model_config = ConfigDict(from_attributes=True)

class Vehicle(VehicleInDBBase):
    pass


class VehicleBehaviorEventBase(BaseModel):
    vehicle_id: int
    event_type: str
    speed: Optional[float] = None
    bearing: Optional[float] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    severity: Optional[float] = None

class VehicleBehaviorEventCreate(VehicleBehaviorEventBase):
    pass

class VehicleBehaviorEventUpdate(BaseModel):
    vehicle_id: Optional[int] = None
    event_type: Optional[str] = None
    speed: Optional[float] = None
    bearing: Optional[float] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    severity: Optional[float] = None

class VehicleBehaviorEventInDBBase(VehicleBehaviorEventBase):
    id: Optional[int] = None
    event_time: Optional[datetime] = None
    created_at: Optional[datetime] = None
    model_config = ConfigDict(from_attributes=True)

class VehicleBehaviorEvent(VehicleBehaviorEventInDBBase):
    pass


class VehicleDocumentBase(BaseModel):
    vehicle_id: int
    document_type: str
    document_number: str
    issue_date: Optional[date] = None
    expiry_date: Optional[date] = None
    file_url: Optional[str] = None
    created_by: int
    updated_by: Optional[int] = None
    updated_at: Optional[datetime] = None
    file: Optional[bytes] = None

class VehicleDocumentCreate(VehicleDocumentBase):
    pass

class VehicleDocumentUpdate(BaseModel):
    vehicle_id: Optional[int] = None
    document_type: Optional[str] = None
    document_number: Optional[str] = None
    issue_date: Optional[date] = None
    expiry_date: Optional[date] = None
    file_url: Optional[str] = None
    created_by: Optional[int] = None
    updated_by: Optional[int] = None
    updated_at: Optional[datetime] = None
    file: Optional[bytes] = None

class VehicleDocumentInDBBase(VehicleDocumentBase):
    id: Optional[int] = None
    created_at: Optional[datetime] = None
    model_config = ConfigDict(from_attributes=True)

class VehicleDocument(VehicleDocumentInDBBase):
    pass


class VehicleGroupBase(BaseModel):
    name: str
    description: Optional[str] = None
    created_by: str
    modified_on: Optional[datetime] = None
    modified_by: Optional[str] = None
    company_id: int

class VehicleGroupCreate(VehicleGroupBase):
    pass

class VehicleGroupUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    created_by: Optional[str] = None
    modified_on: Optional[datetime] = None
    modified_by: Optional[str] = None
    company_id: Optional[int] = None

class VehicleGroupInDBBase(VehicleGroupBase):
    id: Optional[int] = None
    created_on: Optional[datetime] = None
    model_config = ConfigDict(from_attributes=True)

class VehicleGroup(VehicleGroupInDBBase):
    pass


class VehiclePermitBase(BaseModel):
    vehicle_id: Optional[int] = None
    permit_id: Optional[int] = None

class VehiclePermitCreate(VehiclePermitBase):
    pass

class VehiclePermitUpdate(BaseModel):
    vehicle_id: Optional[int] = None
    permit_id: Optional[int] = None

class VehiclePermitInDBBase(VehiclePermitBase):
    vehicle_permit_id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class VehiclePermit(VehiclePermitInDBBase):
    pass


class VehicleStatusBase(BaseModel):
    vehicle_id: int
    geofence_id: Optional[int] = None
    status: Optional[str] = None
    last_updated: Optional[datetime] = None

class VehicleStatusCreate(VehicleStatusBase):
    pass

class VehicleStatusUpdate(BaseModel):
    vehicle_id: Optional[int] = None
    geofence_id: Optional[int] = None
    status: Optional[str] = None
    last_updated: Optional[datetime] = None

class VehicleStatusInDBBase(VehicleStatusBase):
    vehicle_status_id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class VehicleStatus(VehicleStatusInDBBase):
    pass


class VehicleTypeBase(BaseModel):
    name: str
    speed_limit: Optional[int] = None
    company_id: Optional[int] = None

class VehicleTypeCreate(VehicleTypeBase):
    pass

class VehicleTypeUpdate(BaseModel):
    name: Optional[str] = None
    speed_limit: Optional[int] = None
    company_id: Optional[int] = None

class VehicleTypeInDBBase(VehicleTypeBase):
    id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class VehicleType(VehicleTypeInDBBase):
    pass


class VehicleUsageDailyBase(BaseModel):
    vehicle_id: int
    usage_date: date

class VehicleUsageDailyCreate(VehicleUsageDailyBase):
    pass

class VehicleUsageDailyUpdate(BaseModel):
    vehicle_id: Optional[int] = None
    usage_date: Optional[date] = None

class VehicleUsageDailyInDBBase(VehicleUsageDailyBase):
    id: Optional[int] = None
    run_time_sec: Optional[int] = None
    idle_time_sec: Optional[int] = None
    stop_time_sec: Optional[int] = None
    created_at: Optional[datetime] = None
    night_driving_hrs: Optional[float] = None
    model_config = ConfigDict(from_attributes=True)

class VehicleUsageDaily(VehicleUsageDailyInDBBase):
    pass

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenPayload(BaseModel):
    sub: Optional[str] = None
