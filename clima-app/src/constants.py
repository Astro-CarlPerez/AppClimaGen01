"""
Constantes globales: colores, fuentes y datos meteorológicos.
"""

# ─── Paleta de colores ────────────────────────────────────────────────────────
BG       = "#0d1b2a"
CARD     = "#1b2d42"
ACCENT   = "#4cc9f0"
TEXT     = "#e0fbfc"
MUTED    = "#8ecae6"
WARN     = "#f4a261"
HOT      = "#e63946"
COLD     = "#90e0ef"
FONT_FAM = "Helvetica"

# ─── Ciudad por defecto ───────────────────────────────────────────────────────
DEFAULT_CITY = "Irapuato"

# ─── Días de la semana en español ─────────────────────────────────────────────
DIAS_ES = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]

# ─── Códigos WMO → (descripción, emoji) ──────────────────────────────────────
WMO = {
    0:  ("Despejado",               "☀️"),
    1:  ("Principalmente despejado", "🌤️"),
    2:  ("Parcialmente nublado",    "⛅"),
    3:  ("Nublado",                 "☁️"),
    45: ("Niebla",                  "🌫️"),
    48: ("Niebla con escarcha",     "🌫️"),
    51: ("Llovizna ligera",         "🌦️"),
    53: ("Llovizna moderada",       "🌦️"),
    55: ("Llovizna densa",          "🌧️"),
    61: ("Lluvia ligera",           "🌧️"),
    63: ("Lluvia moderada",         "🌧️"),
    65: ("Lluvia fuerte",           "🌧️"),
    71: ("Nieve ligera",            "🌨️"),
    73: ("Nieve moderada",          "❄️"),
    75: ("Nevada intensa",          "❄️"),
    77: ("Granizo",                 "🌨️"),
    80: ("Chubascos ligeros",       "🌦️"),
    81: ("Chubascos moderados",     "🌧️"),
    82: ("Chubascos fuertes",       "⛈️"),
    85: ("Nieve ligera",            "🌨️"),
    86: ("Nieve fuerte",            "❄️"),
    95: ("Tormenta",                "⛈️"),
    96: ("Tormenta con granizo",    "⛈️"),
    99: ("Tormenta severa",         "🌩️"),
}
