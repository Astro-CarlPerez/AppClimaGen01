# Changelog

Todos los cambios notables de este proyecto serán documentados en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es/1.0.0/),
y este proyecto sigue [Semantic Versioning](https://semver.org/lang/es/).

---

## [Unreleased]

### Planeado
- Selector de unidades (°C / °F)
- Historial de ciudades buscadas
- Modo de auto-actualización cada N minutos
- Soporte para múltiples idiomas (i18n)
- Versión empaquetada como ejecutable (PyInstaller)

---

## [1.0.0] — 2026-04-15

### Añadido
- 🎉 Lanzamiento inicial de la aplicación
- Interfaz gráfica con `tkinter` y tema oscuro personalizado
- Búsqueda de ciudades por nombre usando Open-Meteo Geocoding API
- Visualización del clima actual: temperatura, sensación térmica, humedad y viento
- Pronóstico de 7 días con máximas, mínimas y precipitación
- Indicadores de estado del cielo con emojis basados en códigos WMO
- Color dinámico de temperatura: azul (frío), blanco (templado), rojo (caliente)
- Peticiones HTTP asíncronas con `threading` para evitar congelamiento de UI
- Ciudad inicial configurable vía `constants.py` (por defecto: Irapuato)
- Soporte para cualquier ciudad del mundo con nombre en español
- Cero dependencias externas — solo biblioteca estándar de Python

### Estructura
- Separación de responsabilidades en módulos:
  - `src/app.py` — Interfaz gráfica (WeatherApp)
  - `src/api.py` — Capa de acceso a APIs (geocode, get_weather)
  - `src/constants.py` — Colores, fuentes y datos WMO
  - `main.py` — Punto de entrada

---

## Convenciones de commits

Este proyecto usa [Conventional Commits](https://www.conventionalcommits.org/es/):

| Prefijo | Descripción |
|---------|-------------|
| `feat:` | Nueva característica |
| `fix:` | Corrección de error |
| `docs:` | Cambios en documentación |
| `style:` | Formato, sin cambios de lógica |
| `refactor:` | Refactorización sin nuevas features |
| `chore:` | Tareas de mantenimiento |

[Unreleased]: https://github.com/tu-usuario/clima-app/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/tu-usuario/clima-app/releases/tag/v1.0.0
