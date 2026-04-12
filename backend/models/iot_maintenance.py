"""
IoT Predictive Maintenance Models — L3-1641
==========================================
Monitors tractor engine telemetry, vibration, and thermal profiles.
"""

from datetime import datetime
from backend.extensions import db


class AssetTelemetry(db.Model):
    __tablename__ = 'asset_telemetry_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    asset_id = db.Column(db.Integer, db.ForeignKey('farm_assets.id'), nullable=False)
    
    engine_rpm = db.Column(db.Float)
    coolant_temp_c = db.Column(db.Float)
    vibration_amplitude = db.Column(db.Float)
    fuel_pressure_psi = db.Column(db.Float)
    
    # Engine hours
    cumulative_hours = db.Column(db.Float)
    
    recorded_at = db.Column(db.DateTime, default=datetime.utcnow)


class MaintenancePrediction(db.Model):
    __tablename__ = 'maintenance_predictions'
    
    id = db.Column(db.Integer, primary_key=True)
    asset_id = db.Column(db.Integer, db.ForeignKey('farm_assets.id'), nullable=False)
    
    # ML Outputs
    failure_probability = db.Column(db.Float)  # 0.0 to 1.0
    estimated_remaining_useful_life_hrs = db.Column(db.Float)
    
    predicted_component_failure = db.Column(db.String(100))  # e.g., "Fuel Injector"
    criticality_level = db.Column(db.String(20))  # LOW, MEDIUM, CRITICAL
    
    generated_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='PENDING')


# ❌ REMOVED ComponentWearMap (Already exists in machinery.py)


class MaintenanceLog(db.Model):
    __tablename__ = 'maintenance_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    log_id = db.Column(db.String(50), unique=True, nullable=False)
    
    asset_id = db.Column(db.Integer, db.ForeignKey('farm_assets.id'), nullable=False)
    
    maintenance_type = db.Column(db.String(50))  # ROUTINE, REPAIR, EMERGENCY
    description = db.Column(db.Text)
    
    parts_replaced = db.Column(db.Text)  # JSON string
    cost = db.Column(db.Float, default=0.0)
    
    pre_maintenance_health = db.Column(db.Float)
    post_maintenance_health = db.Column(db.Float)
    
    technician_name = db.Column(db.String(100))
    technician_notes = db.Column(db.Text)
    
    scheduled_date = db.Column(db.DateTime)
    completed_date = db.Column(db.DateTime)
    
    status = db.Column(db.String(20), default='SCHEDULED')  # SCHEDULED, COMPLETED
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)