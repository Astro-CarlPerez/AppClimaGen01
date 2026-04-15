# Arquitectura del proyecto

## Diagrama de módulos

```
main.py
  └── src/app.py          (WeatherApp — UI con tkinter)
        ├── src/api.py    (geocode, get_weather — HTTP)
        └── src/constants.py (colores, WMO, configuración)
```

## Flujo de datos

```
[Usuario escribe ciudad]
        │
        ▼
WeatherApp._trigger_search()
        │
        ▼  (hilo secundario)
WeatherApp._fetch()
        │
        ├── geocode(city)     → Open-Meteo Geocoding API
        │       └── {name, country, lat, lon, tz}
        │
        └── get_weather(lat, lon, tz)  → Open-Meteo Forecast API
                └── {current: {...}, daily: {...}}
                        │
                        ▼  (hilo principal, vía after())
               WeatherApp._update_ui()
                        └── Actualiza widgets tkinter
```

## Decisiones de diseño

### ¿Por qué tkinter?
- Incluido en Python estándar → cero instalaciones
- Suficiente para una app de escritorio simple
- Multiplataforma: Windows, macOS, Linux

### ¿Por qué Open-Meteo?
- API REST sin autenticación
- Datos precisos del modelo meteorológico ECMWF
- Sin límites de uso para proyectos personales
- Respuesta en JSON estándar

### ¿Por qué threading?
- Las peticiones HTTP pueden tardar 1-3 segundos
- Sin threading, la ventana se congela durante la espera
- `self.after()` permite actualizar la UI de forma segura desde el hilo principal

## APIs externas

### Geocoding
```
GET https://geocoding-api.open-meteo.com/v1/search
    ?name=Irapuato&count=1&language=es&format=json
```

### Forecast
```
GET https://api.open-meteo.com/v1/forecast
    ?latitude=20.67&longitude=-101.35
    &current=temperature_2m,...
    &daily=weathercode,...
    &timezone=America/Mexico_City
    &forecast_days=7
```
