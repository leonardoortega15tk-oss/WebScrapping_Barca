# ============================================================
#  config.py  –  Ajusta estos valores antes de correr el script
# ============================================================

# --- URL a monitorear ---
TARGET_URL = "https://www.fcbarcelona.es/es/entradas/futbol-masculino"

# --- Texto que indica que las entradas NO están disponibles ---
# El script busca este texto; si desaparece → manda alerta
UNAVAILABLE_TEXT = "TEMPORALMENTE NO DISPONIBLE"

# --- Intervalo entre chequeos (en segundos) ---
CHECK_INTERVAL = 300  # 5 minutos (no pongas menos de 60 para no sobrecargar el servidor)

# --- Configuración de Email (SMTP) ---
EMAIL_SENDER    = "tu_email@gmail.com"       # El email desde el que se envía
EMAIL_PASSWORD  = "tu_app_password_aqui"     # App Password de Gmail (no tu contraseña normal)
EMAIL_RECEIVER  = "destino@gmail.com"        # A quién le llega la alerta

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587

# --- Asunto y cuerpo del correo ---
EMAIL_SUBJECT = "🚨 ¡Entradas Barça disponibles!"
EMAIL_BODY    = (
    "Las entradas Basic del FC Barcelona ya están disponibles.\n\n"
    f"Entra rápido aquí: {TARGET_URL}\n\n"
    "— Tu monitor automático 🤖"
)
