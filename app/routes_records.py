from flask import Blueprint, request, jsonify
from .models import db, FinancialRecord
from .auth import role_required
from datetime import datetime

records_bp = Blueprint("records", __name__)

@records_bp.route("/api/records", methods=["POST"])
@role_required(["admin"])
def create():
    d = request.json
    r = FinancialRecord(amount=d["amount"], type=d["type"],
                        category=d["category"],
                        date=datetime.strptime(d["date"], "%Y-%m-%d"))
    db.session.add(r)
    db.session.commit()
    return jsonify({"msg": "created"})

@records_bp.route("/api/records", methods=["GET"])
@role_required(["admin","analyst"])
def get():
    page = int(request.args.get("page",1))
    limit = int(request.args.get("limit",10))
    data = FinancialRecord.query.paginate(page=page, per_page=limit)
    return jsonify([{"id":r.id,"amount":r.amount} for r in data.items])
