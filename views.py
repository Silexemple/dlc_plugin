from flask import Blueprint, render_template, request, redirect, url_for
from lnbits.core.models import Wallet
from lnbits.decorators import check_wallet_key
from .models import get_contract, create_contract, update_outcome
from lnbits.db import get_db_wrapper as db

dlc_ext = Blueprint("dlc_plugin", __name__, template_folder="templates/dlc_plugin")

@dlc_ext.route("/", methods=["GET"])
@check_wallet_key
def index(wallet: Wallet):
    contracts = db().fetchall("SELECT * FROM dlc_plugin_contracts WHERE wallet_id = ? ORDER BY created_at DESC", (wallet.id,))
    return render_template("index.html", wallet=wallet, contracts=contracts)

@dlc_ext.route("/create", methods=["POST"])
@check_wallet_key
def create_dlc(wallet: Wallet):
    data = request.form
    cid = create_contract(wallet.id, data["counterparty"], int(data["amount_sat"]), data["oracle_url"])
    return redirect(url_for("dlc_plugin.index"))

@dlc_ext.route("/<cid>/settle", methods=["POST"])
@check_wallet_key
def settle_dlc(wallet: Wallet, cid: str):
    # TODO: Logique DLC : query oracle, execute, settle via LN
    outcome = "win"  # Placeholder
    update_outcome(cid, outcome)
    return redirect(url_for("dlc_plugin.index"))