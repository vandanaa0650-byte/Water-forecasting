from . import db
from datetime import datetime

class Reservoir(db.Model):
    __tablename__ = 'reservoirs'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    capacity_million_m3 = db.Column(db.Numeric(12,3), nullable=False)
    live_storage_million_m3 = db.Column(db.Numeric(12,3))
    dead_storage_million_m3 = db.Column(db.Numeric(12,3))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Inflow(db.Model):
    __tablename__ = 'inflows'
    id = db.Column(db.Integer, primary_key=True)
    reservoir_id = db.Column(db.Integer, db.ForeignKey('reservoirs.id', ondelete='CASCADE'))
    record_date = db.Column(db.Date, nullable=False)
    inflow_m3 = db.Column(db.Numeric(12,3), nullable=False)
    outflow_m3 = db.Column(db.Numeric(12,3), default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class DemandRecord(db.Model):
    __tablename__ = 'demand_records'
    id = db.Column(db.Integer, primary_key=True)
    area_name = db.Column(db.String(255))
    record_date = db.Column(db.Date, nullable=False)
    domestic_demand_m3 = db.Column(db.Numeric(14,3), default=0)
    agricultural_demand_m3 = db.Column(db.Numeric(14,3), default=0)
    industrial_demand_m3 = db.Column(db.Numeric(14,3), default=0)
    total_demand_m3 = db.Column(db.Numeric(14,3))

class Forecast(db.Model):
    __tablename__ = 'forecasts'
    id = db.Column(db.Integer, primary_key=True)
    area_name = db.Column(db.String(255))
    forecast_date = db.Column(db.Date, nullable=False)
    predicted_total_demand_m3 = db.Column(db.Numeric(14,3))
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
