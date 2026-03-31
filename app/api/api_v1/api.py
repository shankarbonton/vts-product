from fastapi import APIRouter

api_router = APIRouter()

from app.api.api_v1.endpoints import alert_read_status
from app.api.api_v1.endpoints import alerts
from app.api.api_v1.endpoints import company
from app.api.api_v1.endpoints import component
from app.api.api_v1.endpoints import device
from app.api.api_v1.endpoints import document_reminder
from app.api.api_v1.endpoints import document_type
from app.api.api_v1.endpoints import driver_details
from app.api.api_v1.endpoints import fuel_consumption_daily
from app.api.api_v1.endpoints import fuel_entry
from app.api.api_v1.endpoints import fuel_events
from app.api.api_v1.endpoints import geofence
from app.api.api_v1.endpoints import location
from app.api.api_v1.endpoints import log
from app.api.api_v1.endpoints import map_vehicle_type
from app.api.api_v1.endpoints import module
from app.api.api_v1.endpoints import overspeed
from app.api.api_v1.endpoints import permission
from app.api.api_v1.endpoints import permit
from app.api.api_v1.endpoints import plant_geofence
from app.api.api_v1.endpoints import r_p
from app.api.api_v1.endpoints import role
from app.api.api_v1.endpoints import role_permissions
from app.api.api_v1.endpoints import role__permission
from app.api.api_v1.endpoints import route
from app.api.api_v1.endpoints import service_detail
from app.api.api_v1.endpoints import service_entry
from app.api.api_v1.endpoints import service_reminder
from app.api.api_v1.endpoints import submodule
from app.api.api_v1.endpoints import toll_entry
from app.api.api_v1.endpoints import tracking_data
from app.api.api_v1.endpoints import trip_details
from app.api.api_v1.endpoints import trip_expense
from app.api.api_v1.endpoints import user
from app.api.api_v1.endpoints import vehicle
from app.api.api_v1.endpoints import vehicle_behavior_event
from app.api.api_v1.endpoints import vehicle_document
from app.api.api_v1.endpoints import vehicle_group
from app.api.api_v1.endpoints import vehicle_permit
from app.api.api_v1.endpoints import vehicle_status
from app.api.api_v1.endpoints import vehicle_type
from app.api.api_v1.endpoints import vehicle_usage_daily
from app.api.api_v1.endpoints import tenant
from app.api.api_v1.endpoints import gps
from app.api.api_v1.endpoints import reports
from app.api.api_v1.endpoints import me
# --- Generator Marker ---
api_router.include_router(tenant.router, prefix='/tenants', tags=['tenants (superadmin)'])
api_router.include_router(gps.router, prefix='/gps', tags=['GPS Tracking'])
api_router.include_router(reports.router, prefix='/reports', tags=['Reports'])
api_router.include_router(me.router, prefix='/auth', tags=['Auth & Profile'])
api_router.include_router(vehicle_usage_daily.router, prefix='/vehicle_usage_dailys', tags=['vehicle_usage_dailys'])
api_router.include_router(vehicle_type.router, prefix='/vehicle_types', tags=['vehicle_types'])
api_router.include_router(vehicle_status.router, prefix='/vehicle_statuss', tags=['vehicle_statuss'])
api_router.include_router(vehicle_permit.router, prefix='/vehicle_permits', tags=['vehicle_permits'])
api_router.include_router(vehicle_group.router, prefix='/vehicle_groups', tags=['vehicle_groups'])
api_router.include_router(vehicle_document.router, prefix='/vehicle_documents', tags=['vehicle_documents'])
api_router.include_router(vehicle_behavior_event.router, prefix='/vehicle_behavior_events', tags=['vehicle_behavior_events'])
api_router.include_router(vehicle.router, prefix='/vehicles', tags=['vehicles'])
api_router.include_router(user.router, prefix='/users', tags=['users'])
api_router.include_router(trip_expense.router, prefix='/trip_expenses', tags=['trip_expenses'])
api_router.include_router(trip_details.router, prefix='/trip_detailss', tags=['trip_detailss'])
api_router.include_router(tracking_data.router, prefix='/tracking_datas', tags=['tracking_datas'])
api_router.include_router(toll_entry.router, prefix='/toll_entrys', tags=['toll_entrys'])
api_router.include_router(submodule.router, prefix='/submodules', tags=['submodules'])
api_router.include_router(service_reminder.router, prefix='/service_reminders', tags=['service_reminders'])
api_router.include_router(service_entry.router, prefix='/service_entrys', tags=['service_entrys'])
api_router.include_router(service_detail.router, prefix='/service_details', tags=['service_details'])
api_router.include_router(route.router, prefix='/routes', tags=['routes'])
api_router.include_router(role__permission.router, prefix='/role__permissions', tags=['role__permissions'])
api_router.include_router(role_permissions.router, prefix='/role_permissionss', tags=['role_permissionss'])
api_router.include_router(role.router, prefix='/roles', tags=['roles'])
api_router.include_router(r_p.router, prefix='/r_ps', tags=['r_ps'])
api_router.include_router(plant_geofence.router, prefix='/plant_geofences', tags=['plant_geofences'])
api_router.include_router(permit.router, prefix='/permits', tags=['permits'])
api_router.include_router(permission.router, prefix='/permissions', tags=['permissions'])
api_router.include_router(overspeed.router, prefix='/overspeeds', tags=['overspeeds'])
api_router.include_router(module.router, prefix='/modules', tags=['modules'])
api_router.include_router(map_vehicle_type.router, prefix='/map_vehicle_types', tags=['map_vehicle_types'])
api_router.include_router(log.router, prefix='/logs', tags=['logs'])
api_router.include_router(location.router, prefix='/locations', tags=['locations'])
api_router.include_router(geofence.router, prefix='/geofences', tags=['geofences'])
api_router.include_router(fuel_events.router, prefix='/fuel_eventss', tags=['fuel_eventss'])
api_router.include_router(fuel_entry.router, prefix='/fuel_entrys', tags=['fuel_entrys'])
api_router.include_router(fuel_consumption_daily.router, prefix='/fuel_consumption_dailys', tags=['fuel_consumption_dailys'])
api_router.include_router(driver_details.router, prefix='/driver_detailss', tags=['driver_detailss'])
api_router.include_router(document_type.router, prefix='/document_types', tags=['document_types'])
api_router.include_router(document_reminder.router, prefix='/document_reminders', tags=['document_reminders'])
api_router.include_router(device.router, prefix='/devices', tags=['devices'])
api_router.include_router(component.router, prefix='/components', tags=['components'])
api_router.include_router(company.router, prefix='/companys', tags=['companys'])
api_router.include_router(alerts.router, prefix='/alertss', tags=['alertss'])
api_router.include_router(alert_read_status.router, prefix='/alert_read_statuss', tags=['alert_read_statuss'])
# Do not remove the line above. The generator injects routers here.
