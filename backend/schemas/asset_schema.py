"""
Asset Schema for Validation (Marshmallow v3+ compatible)
"""

from marshmallow import Schema, fields, validate


class AssetUpdateSchema(Schema):
    asset_name = fields.String(load_default=None)
    manufacturer = fields.String(load_default=None)
    model = fields.String(load_default=None)
    serial_number = fields.String(load_default=None)
    
    purchase_date = fields.DateTime(load_default=None)
    purchase_price = fields.Float(load_default=None)
    
    alert_threshold_days = fields.Int(
        validate=validate.Range(min=1, max=90),
        load_default=None
    )


class AssetTelemetrySchema(Schema):
    runtime_hours = fields.Float(load_default=0.0)
    temperature_c = fields.Float(load_default=None)
    vibration_level = fields.Float(load_default=None)
    fuel_efficiency = fields.Float(load_default=None)
    
    error_codes = fields.List(fields.String(), load_default=[])


class MaintenanceLogSchema(Schema):
    maintenance_type = fields.String(
        validate=validate.OneOf(["ROUTINE", "REPAIR", "EMERGENCY"]),
        load_default="ROUTINE"
    )
    
    description = fields.String(load_default="")
    
    parts_replaced = fields.List(fields.String(), load_default=[])
    
    cost = fields.Float(load_default=0.0)
    
    technician_name = fields.String(load_default=None)
    technician_notes = fields.String(load_default=None)
    
    scheduled_date = fields.DateTime(load_default=None)
    
    status = fields.String(
        validate=validate.OneOf(["SCHEDULED", "COMPLETED"]),
        load_default="SCHEDULED"
    )
    
    health_improvement = fields.Float(load_default=15.0)


class AssetFilterSchema(Schema):
    status = fields.String(load_default=None)
    asset_type = fields.String(load_default=None)
    
    health_min = fields.Float(load_default=None)
    health_max = fields.Float(load_default=None)