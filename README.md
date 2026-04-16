# Autor: Leonardo Ortega
# 🔵🔴 Monitor de Entradas – FC Barcelona

Detecta automáticamente cuando las entradas Basic vuelven a estar disponibles y te manda un email.

---

## ⚙️ Setup (una sola vez)

### 1. Instala dependencias
```bash
pip install -r requirements.txt
playwright install chromium
```

### 2. Configura tu email en `config.py`
Abre `config.py` y rellena:
```python
EMAIL_SENDER   = "tu_email@gmail.com"
EMAIL_PASSWORD = "xxxx xxxx xxxx xxxx"   # App Password (ver abajo)
EMAIL_RECEIVER = "destino@gmail.com"
```

> **¿Qué es el App Password de Gmail?**
> Gmail no permite usar tu contraseña normal en scripts.
> Debes crear una contraseña de aplicación:
> 1. Ve a → https://myaccount.google.com/apppasswords
> 2. Selecciona "Correo" y tu dispositivo
> 3. Copia los 16 caracteres que te da → pégalos en `EMAIL_PASSWORD`
>
> (Requiere tener activada la verificación en 2 pasos)

---

## ▶️ Correr el monitor

```bash
python monitor.py
```

Verás logs en consola y en el archivo `monitor.log`.
Cuando detecte el cambio, te llega el email y sigue monitoreando.

Para detenerlo: `Ctrl + C`

---

## 🔧 Ajustes opcionales en `config.py`

| Variable | Por defecto | Descripción |
|---|---|---|
| `CHECK_INTERVAL` | `300` | Segundos entre chequeos (mínimo recomendado: 60) |
| `UNAVAILABLE_TEXT` | `"TEMPORALMENTE NO DISPONIBLE"` | Texto que indica que no hay entradas |
| `TARGET_URL` | URL de entradas Barça | La página a monitorear |

---

## 📝 Notas

- El script usa **Playwright** (navegador headless) porque la página carga con JavaScript.
- Guarda un `monitor.log` con el historial de chequeos.
- Solo manda **un email por evento** (no te spamea si la página tarda en actualizarse).
