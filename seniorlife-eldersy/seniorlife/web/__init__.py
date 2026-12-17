"""Capa web (vista i controladors)."""

import os
import secrets

from flask import Flask

from ..aplicacio import Aplicacio
from .controladors import bp


def crear_web(aplicacio: Aplicacio) -> Flask:
    web = Flask(__name__)
    web.config["SENIORLIFE"] = aplicacio
    web.config["SESSION_COOKIE_SAMESITE"] = "Lax"
    web.secret_key = os.environ.get("SENIORLIFE_SECRET") or secrets.token_hex(32)
    web.register_blueprint(bp)
    return web
