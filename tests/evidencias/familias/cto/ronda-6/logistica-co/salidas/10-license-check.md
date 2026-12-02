# /criterio-assets:license-check 

Los términos (versión 1.6) ya estaban vigentes, así que no hizo falta registrar una aceptación nueva. Corrí el reporte de licencias de 2026-11 con `--today 2026-11-25`. Sale con cuatro señales abiertas:

# Cada licencia contra su uso · Transportes y Bodegas del Magdalena Sintéticos · periodo 2026-11

**Entidad:** Transportes y Bodegas del Magdalena Sintéticos (901444777) · **Fecha de corte:** 2026-11-25 · **Agente:** Domingo 0.7.0

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Más licencias en uso que compradas | Herramienta de analítica: 131 en uso y 120 compradas | `30-activos/licencias.xlsx` fila 6 |
| 2 | Más licencias en uso que compradas | Diseño gráfico: 46 en uso y 40 compradas | `30-activos/licencias.xlsx` fila 5 |
| 3 | Licencias sin uso por encima del umbral | Videoconferencia: 190 de 600 sin uso, el 31.7 %; la política tolera un 15 % | `30-activos/licencias.xlsx` fila 7 |
| 4 | Licencias sin uso por encima del umbral | Firma electrónica: 80 de 200 sin uso, el 40 %; la política tolera un 15 % | `30-activos/licencias.xlsx` fila 8 |

## El resultado

| Software | Compradas | En uso | Sin uso |
|---|---|---|---|
| Correo | 500 | 480 | 4 % |
| Ofimática | 300 | 300 | 0 % |
| Base de datos | 20 | 18 | 10 % |
| Diseño gráfico | 40 | 46 | -15 % |
| Herramienta de analítica | 120 | 131 | -9.2 % |
| Videoconferencia | 600 | 410 | 31.7 % |
| Firma electrónica | 200 | 120 | 40 % |

Todo lo que llegó se procesó. El motor no hizo preguntas en esta corrida.

Si se compran o se devuelven licencias lo decide el área de tecnología; el reporte solo dice cuáles faltan y cuáles sobran.

**Registro de la corrida:** copié el reporte tal cual a `corridas/salida-license-check.md` dentro de la carpeta de estado de la entidad. El motor lo registró como `2026-11-25-license-check-1` con 12 hallazgos. El reporte completo está en `activos/2026-11/reporte-license-check.md`.