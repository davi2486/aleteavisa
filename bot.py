import os
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent
IMAGE_PATH = ROOT / "assets" / "alerta.webp"
MESSAGE = """🚨 ¡ATENCIÓN! 🚨

El grupo solo estará abierto durante 48 HORAS. Después, se cierra el acceso.

🔥 Entrá ahora y no te quedes afuera:
https://t.me/+bsoUbI6yPFhlM2Fh

⏳ ¡El tiempo corre!"""


def main() -> None:
    token = os.environ.get("BOT_TOKEN")
    chat_id = os.environ.get("CHAT_ID")

    if not token or not chat_id:
        raise RuntimeError("Faltan las variables BOT_TOKEN y/o CHAT_ID.")
    if not IMAGE_PATH.is_file():
        raise FileNotFoundError(f"No se encontró la imagen: {IMAGE_PATH}")

    url = f"https://api.telegram.org/bot{token}/sendPhoto"
    with IMAGE_PATH.open("rb") as photo:
        response = requests.post(
            url,
            data={"chat_id": chat_id, "caption": MESSAGE},
            files={"photo": ("alerta.webp", photo, "image/webp")},
            timeout=30,
        )

    try:
        result = response.json()
    except ValueError as exc:
        response.raise_for_status()
        raise RuntimeError("Telegram devolvió una respuesta no válida.") from exc

    if not response.ok or not result.get("ok"):
        raise RuntimeError(f"Telegram no pudo enviar el mensaje: {result}")
    print("Publicación enviada correctamente.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
