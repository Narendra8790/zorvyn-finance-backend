from flask import Blueprint, jsonify
from .models import db, FinancialRecord
from .auth import role_required
from sqlalchemy import func, extract

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/api/dashboard/summary")
@role_required(["admin","analyst","viewer"])
def summary():
    inc = db.session.query(func.sum(FinancialRecord.amount)).filter(FinancialRecord.type=='income').scalar() or 0
    exp = db.session.query(func.sum(FinancialRecord.amount)).filter(FinancialRecord.type=='expense').scalar() or 0
    return jsonify({"income":inc,"expense":exp,"net":inc-exp})

@dashboard_bp.route("/api/dashboard/trends")
@role_required(["admin","analyst"])
def trends():
    data = db.session.query(extract('month', FinancialRecord.date),
                            func.sum(FinancialRecord.amount)).group_by(extract('month', FinancialRecord.date)).all()
    return jsonify([{"month":int(m),"total":float(t)} for m,t in data])
