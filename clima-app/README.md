# 🌤️ Clima App

Aplicación de escritorio para consultar el **clima en tiempo real** de cualquier ciudad del mundo, construida con Python puro y sin dependencias externas.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![License](https://img.shields.io/badge/Licencia-MIT-green)
![API](https://img.shields.io/badge/API-Open--Meteo-orange)

---

## ✨ Características

- 🔍 Búsqueda de cualquier ciudad del mundo
- 🌡️ Temperatura actual con sensación térmica
- 💧 Humedad relativa y velocidad del viento
- 🌈 Descripción del clima con emojis visuales
- 📅 Pronóstico detallado de **7 días**
- 🎨 Interfaz oscura moderna con tema personalizado
- ⚡ Peticiones asíncronas (no bloquea la UI)
- 🆓 Sin API key — 100% gratuito

---

## 📁 Estructura del proyecto

```
clima-app/
├── main.py              # Punto de entrada
├── requirements.txt     # Sin dependencias externas
├── README.md
├── CHANGELOG.md
├── .gitignore
├── docs/
│   └── arquitectura.md  # Diagrama y decisiones de diseño
└── src/
    ├── __init__.py
    ├── app.py           # Clase principal WeatherApp (UI)
    ├── api.py           # Capa de acceso a APIs externas
    └── constants.py     # Colores, fuentes y datos WMO
```

---

## 🚀 Instalación y uso

### Requisitos

- Python **3.10** o superior
- `tkinter` incluido en la mayoría de instalaciones de Python

> En sistemas Linux puede ser necesario instalarlo:
> ```bash
> sudo apt install python3-tk   # Debian / Ubuntu
> sudo dnf install python3-tkinter  # Fedora
> ```

### Clonar y ejecutar

```bash
git clone https://github.com/tu-usuario/clima-app.git
cd clima-app
python main.py
```

No necesitas `pip install` de nada. ✅

---

## 🌐 APIs utilizadas

| API | Uso | Límite gratuito |
|-----|-----|-----------------|
| [Open-Meteo Forecast](https://open-meteo.com/) | Clima actual y pronóstico 7 días | Sin límite |
| [Open-Meteo Geocoding](https://open-meteo.com/en/docs/geocoding-api) | Ciudad → coordenadas | Sin límite |

Ambas APIs son **abiertas, gratuitas y no requieren registro ni API key**.

---

## 🗺️ Cómo funciona

```
Usuario escribe ciudad
        │
        ▼
  geocode(city)  ──►  Geocoding API  ──►  {lat, lon, tz}
        │
        ▼
  get_weather()  ──►  Forecast API   ──►  {current, daily}
        │
        ▼
   WeatherApp._update_ui()  ──►  Actualiza widgets tkinter
```

Las peticiones HTTP se ejecutan en un **hilo secundario** (`threading.Thread`) para que la interfaz nunca se congele.

---

## 🎨 Capturas

> La aplicación inicia automáticamente con **Irapuato, México** como ciudad predeterminada. Puedes cambiarla en `src/constants.py`:
>
> ```python
> DEFAULT_CITY = "Ciudad de México"
> ```

---

## 🛠️ Personalización

| Archivo | Qué puedes cambiar |
|---|---|
| `src/constants.py` | Colores, fuente, ciudad por defecto |
| `src/app.py` | Layout de la interfaz |
| `src/api.py` | Parámetros de la API (unidades, días) |

Para cambiar temperatura a Fahrenheit, edita en `src/api.py`:

```python
"&temperature_unit=fahrenheit"
```

---

## 📄 Licencia

Este proyecto está bajo la licencia **MIT**. Consulta el archivo [LICENSE](LICENSE) para más detalles.

---

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Por favor abre un *issue* o *pull request*.

1. Haz fork del repositorio
2. Crea tu rama: `git checkout -b feature/nueva-funcion`
3. Haz commit: `git commit -m "feat: agrega nueva función"`
4. Push: `git push origin feature/nueva-funcion`
5. Abre un Pull Request
