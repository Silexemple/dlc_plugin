from flask import Blueprint, jsonify, request
from lnbits.core.models import Wallet
from lnbits.decorators import check_wallet_key
from .models import create_contract, get_contract

dlc_api = Blueprint("dlc_api", __name__, url_prefix="/api/v1")

@dlc_api.route("/create", methods=["POST"])
@check_wallet_key
def api_create(wallet: Wallet):
    data = request.json
    cid = create_contract(wallet.id, data["counterparty"], data["amount_sat"], data["oracle_url"])
    # TODO: Génère contrat DLC réel
    return jsonify({"id": cid, "status": "created"}), 201

@dlc_api.route("/<cid>", methods=["GET"])
def api_get(cid: str):
    contract = get_contract(cid)
    return jsonify(contract) if contract else (jsonify({"error": "Not found"}), 404)