"""
monitor.py  –  Monitor de entradas FC Barcelona
Corre en loop, chequea la página y manda email cuando detecta cambio.
"""

import time
import smtplib
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from playwright.sync_api import sync_playwright, TimeoutError as PWTimeout

from config import (
    TARGET_URL, UNAVAILABLE_TEXT, CHECK_INTERVAL,
    EMAIL_SENDER, EMAIL_PASSWORD, EMAIL_RECEIVER,
    SMTP_HOST, SMTP_PORT, EMAIL_SUBJECT, EMAIL_BODY,
)

# ── Logging ──────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)s  %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("monitor.log", encoding="utf-8"),
    ],
)
log = logging.getLogger(__name__)


# ── Email ─────────────────────────────────────────────────────
def send_alert():
    msg = MIMEMultipart()
    msg["From"]    = EMAIL_SENDER
    msg["To"]      = EMAIL_RECEIVER
    msg["Subject"] = EMAIL_SUBJECT
    msg.attach(MIMEText(EMAIL_BODY, "plain"))

    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.ehlo()
            server.starttls()
            server.login(EMAIL_SENDER, EMAIL_PASSWORD)
            server.sendmail(EMAIL_SENDER, EMAIL_RECEIVER, msg.as_string())
        log.info("✅ Email de alerta enviado a %s", EMAIL_RECEIVER)
    except Exception as e:
        log.error("❌ Error enviando email: %s", e)


# ── Scraping ──────────────────────────────────────────────────
def check_availability(page) -> bool:
    """
    Devuelve True si las entradas Basic YA están disponibles
    (es decir, el texto UNAVAILABLE_TEXT ya NO aparece en la página).
    """
    try:
        page.goto(TARGET_URL, wait_until="networkidle", timeout=30_000)

        # Espera a que cargue algún botón de entrada
        page.wait_for_selector("button, a", timeout=15_000)

        content = page.content().upper()
        unavailable = UNAVAILABLE_TEXT.upper() in content

        if unavailable:
            log.info("⏳ Aún no disponible – siguiente chequeo en %ds", CHECK_INTERVAL)
        else:
            log.warning("🎉 ¡CAMBIO DETECTADO! Ya no aparece '%s'", UNAVAILABLE_TEXT)

        return not unavailable

    except PWTimeout:
        log.warning("⚠️  Timeout cargando la página, se reintentará.")
        return False
    except Exception as e:
        log.error("⚠️  Error inesperado: %s", e)
        return False


# ── Main loop ─────────────────────────────────────────────────
def main():
    log.info("=" * 55)
    log.info("  Monitor Entradas Barça arrancando")
    log.info("  URL      : %s", TARGET_URL)
    log.info("  Intervalo: %ds", CHECK_INTERVAL)
    log.info("=" * 55)

    alert_sent = False  # Evita spam: sólo manda 1 email hasta que vuelva a estar no-disponible

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0.0.0 Safari/537.36"
            )
        )
        page = context.new_page()

        try:
            while True:
                available = check_availability(page)

                if available and not alert_sent:
                    send_alert()
                    alert_sent = True
                elif not available:
                    alert_sent = False  # Reset: si vuelven a cerrarlas, alertar de nuevo

                time.sleep(CHECK_INTERVAL)

        except KeyboardInterrupt:
            log.info("🛑 Monitor detenido por el usuario.")
        finally:
            browser.close()


if __name__ == "__main__":
    main()
