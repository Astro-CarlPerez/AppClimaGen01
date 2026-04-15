"""
Interfaz gráfica principal de la aplicación de clima.
"""

import tkinter as tk
import threading
from datetime import datetime

from src.api import geocode, get_weather
from src.constants import (
    BG, CARD, ACCENT, TEXT, MUTED, WARN, HOT, COLD,
    FONT_FAM, WMO, DIAS_ES, DEFAULT_CITY,
)


class WeatherApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🌤 Clima")
        self.resizable(False, False)
        self.configure(bg=BG)
        self._build_ui()
        self.after(100, lambda: self._search(DEFAULT_CITY))

    # ── Construcción de la UI ─────────────────────────────────────────────────

    def _build_ui(self):
        self._build_search_bar()
        self._build_main_card()
        self._build_forecast()
        self._build_status_bar()

    def _build_search_bar(self):
        bar = tk.Frame(self, bg=BG, pady=16, padx=20)
        bar.pack(fill="x")

        self.entry = tk.Entry(
            bar, font=(FONT_FAM, 14), bg=CARD, fg=TEXT,
            insertbackground=ACCENT, relief="flat",
            highlightthickness=2, highlightcolor=ACCENT,
            highlightbackground=CARD,
        )
        self.entry.pack(side="left", fill="x", expand=True, ipady=8, padx=(0, 10))
        self.entry.bind("<Return>", lambda _e: self._trigger_search())

        tk.Button(
            bar, text="Buscar", font=(FONT_FAM, 12, "bold"),
            bg=ACCENT, fg=BG, activebackground=MUTED, activeforeground=BG,
            relief="flat", cursor="hand2", padx=16, pady=6,
            command=self._trigger_search,
        ).pack(side="left")

    def _build_main_card(self):
        card = tk.Frame(self, bg=CARD, padx=30, pady=24)
        card.pack(fill="x", padx=20)

        self.lbl_city = tk.Label(card, text="—", font=(FONT_FAM, 22, "bold"), bg=CARD, fg=TEXT)
        self.lbl_city.pack(anchor="w")

        self.lbl_date = tk.Label(card, text="", font=(FONT_FAM, 10), bg=CARD, fg=MUTED)
        self.lbl_date.pack(anchor="w")

        mid = tk.Frame(card, bg=CARD)
        mid.pack(fill="x", pady=(16, 8))

        self.lbl_emoji = tk.Label(mid, text="", font=(FONT_FAM, 52), bg=CARD)
        self.lbl_emoji.pack(side="left", padx=(0, 20))

        right = tk.Frame(mid, bg=CARD)
        right.pack(side="left")

        self.lbl_temp = tk.Label(right, text="—°C", font=(FONT_FAM, 46, "bold"), bg=CARD, fg=TEXT)
        self.lbl_temp.pack(anchor="w")

        self.lbl_desc = tk.Label(right, text="", font=(FONT_FAM, 13), bg=CARD, fg=MUTED)
        self.lbl_desc.pack(anchor="w")

        details = tk.Frame(card, bg=CARD)
        details.pack(fill="x", pady=(8, 0))

        self.lbl_feels = self._detail_label(details, "Sensación", "—")
        self.lbl_humid = self._detail_label(details, "Humedad",   "—")
        self.lbl_wind  = self._detail_label(details, "Viento",    "—")

    def _build_forecast(self):
        tk.Frame(self, bg=BG, height=12).pack()

        tk.Label(
            self, text="Pronóstico 7 días", font=(FONT_FAM, 11, "bold"),
            bg=BG, fg=MUTED,
        ).pack(padx=20, anchor="w")

        row = tk.Frame(self, bg=BG)
        row.pack(fill="x", padx=20, pady=(6, 20))

        self.day_cards = [self._day_card(row) for _ in range(7)]

    def _build_status_bar(self):
        self.lbl_status = tk.Label(self, text="", font=(FONT_FAM, 10), bg=BG, fg=WARN)
        self.lbl_status.pack(pady=(0, 10))

    # ── Widgets auxiliares ────────────────────────────────────────────────────

    def _detail_label(self, parent, title: str, value: str) -> tk.Label:
        frame = tk.Frame(parent, bg=CARD, padx=12, pady=8)
        frame.pack(side="left", fill="x", expand=True)
        tk.Label(frame, text=title, font=(FONT_FAM, 9), bg=CARD, fg=MUTED).pack()
        lbl = tk.Label(frame, text=value, font=(FONT_FAM, 13, "bold"), bg=CARD, fg=TEXT)
        lbl.pack()
        return lbl

    def _day_card(self, parent) -> dict:
        f = tk.Frame(parent, bg=CARD, padx=6, pady=10)
        f.pack(side="left", fill="x", expand=True, padx=3)
        card = {
            "day":   tk.Label(f, text="—",  font=(FONT_FAM, 9, "bold"), bg=CARD, fg=MUTED),
            "emoji": tk.Label(f, text="",   font=(FONT_FAM, 20),        bg=CARD, fg=TEXT),
            "max":   tk.Label(f, text="—°", font=(FONT_FAM, 11, "bold"), bg=CARD, fg=HOT),
            "min":   tk.Label(f, text="—°", font=(FONT_FAM, 10),        bg=CARD, fg=COLD),
            "rain":  tk.Label(f, text="",   font=(FONT_FAM, 8),         bg=CARD, fg=MUTED),
        }
        for w in card.values():
            w.pack()
        return card

    # ── Lógica de búsqueda ────────────────────────────────────────────────────

    def _trigger_search(self):
        city = self.entry.get().strip()
        if city:
            self._search(city)

    def _search(self, city: str):
        self.lbl_status.config(text="⏳ Buscando…", fg=WARN)
        threading.Thread(target=self._fetch, args=(city,), daemon=True).start()

    def _fetch(self, city: str):
        try:
            loc = geocode(city)
            if not loc:
                self.after(0, lambda: self.lbl_status.config(
                    text="❌ Ciudad no encontrada", fg=HOT))
                return
            data = get_weather(loc["lat"], loc["lon"], loc["tz"])
            self.after(0, lambda: self._update_ui(loc, data))
        except Exception as ex:
            self.after(0, lambda: self.lbl_status.config(
                text=f"❌ Error de conexión: {ex}", fg=HOT))

    # ── Actualización de la UI ────────────────────────────────────────────────

    def _update_ui(self, loc: dict, data: dict):
        cur   = data["current"]
        daily = data["daily"]

        code        = cur.get("weathercode", 0)
        desc, emoji = WMO.get(code, ("Desconocido", "❓"))
        temp        = cur.get("temperature_2m", "?")
        feels       = cur.get("apparent_temperature", "?")
        hum         = cur.get("relative_humidity_2m", "?")
        wind        = cur.get("wind_speed_10m", "?")

        try:
            t = float(temp)
            fg_temp = HOT if t > 30 else (COLD if t < 10 else TEXT)
        except (ValueError, TypeError):
            fg_temp = TEXT

        fecha = datetime.now().strftime("%A %d de %B, %H:%M").capitalize()

        self.lbl_city.config(text=f"{loc['name']}, {loc['country']}")
        self.lbl_date.config(text=fecha)
        self.lbl_emoji.config(text=emoji)
        self.lbl_temp.config(text=f"{temp}°C", fg=fg_temp)
        self.lbl_desc.config(text=desc)
        self.lbl_feels.config(text=f"{feels}°C")
        self.lbl_humid.config(text=f"{hum}%")
        self.lbl_wind.config(text=f"{wind} km/h")

        for i, card in enumerate(self.day_cards):
            try:
                dt       = datetime.strptime(daily["time"][i], "%Y-%m-%d")
                day_name = "Hoy" if i == 0 else DIAS_ES[dt.weekday()]
                _, em    = WMO.get(daily["weathercode"][i], ("", "❓"))
                mx       = daily["temperature_2m_max"][i]
                mn       = daily["temperature_2m_min"][i]
                rain     = daily["precipitation_sum"][i]

                card["day"].config(text=day_name)
                card["emoji"].config(text=em)
                card["max"].config(text=f"{mx}°")
                card["min"].config(text=f"{mn}°")
                card["rain"].config(text=f"💧{rain}mm" if rain and rain > 0 else "")
            except Exception:
                pass

        self.lbl_status.config(text="✅ Datos actualizados", fg=MUTED)
        self.after(3000, lambda: self.lbl_status.config(text=""))
