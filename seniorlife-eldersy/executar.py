"""Arrenca la demostració web a http://127.0.0.1:5000"""

from seniorlife.aplicacio import carregar_demo, crear_aplicacio
from seniorlife.web import crear_web

if __name__ == "__main__":
    aplicacio = crear_aplicacio("seniorlife.db")
    carregar_demo(aplicacio)
    crear_web(aplicacio).run(host="127.0.0.1", port=5000)
