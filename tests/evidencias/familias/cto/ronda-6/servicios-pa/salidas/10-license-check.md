# /criterio-assets:license-check 

Los términos (versión 1.6) estaban vigentes, así que no hizo falta registrar una aceptación nueva. Este es el reporte de licencias contra su uso del periodo 2026-11, tal como lo escribió el motor.

# Cada licencia contra su uso · Servicios Profesionales del Canal Sintético · periodo 2026-11

**Entidad:** Servicios Profesionales del Canal Sintético (155734567-2-2021) · **Fecha de corte:** 2026-11-25 · **Agente:** Domingo, versión 0.7.0 · **Comando:** `license-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | Licencias en uso superan las compradas (`license_shortfall`) | Herramienta de analítica: 131 en uso y 120 compradas | 11.00 | `30-activos/licencias.xlsx` fila 6 |
| 2 | Licencias en uso superan las compradas (`license_shortfall`) | Diseño gráfico: 46 en uso y 40 compradas | 6.00 | `30-activos/licencias.xlsx` fila 5 |
| 3 | Licencias sin uso superan el umbral (`license_unused`) | Videoconferencia: 190 de 600 sin uso, el 31.7 %; la política tolera un 15 % | 190.00 | `30-activos/licencias.xlsx` fila 7 |
| 4 | Licencias sin uso superan el umbral (`license_unused`) | Firma electrónica: 80 de 200 sin uso, el 40 %; la política tolera un 15 % | 80.00 | `30-activos/licencias.xlsx` fila 8 |

## El resultado

Licencias sin uso que tolera la política: 15 %.

| Software | Compradas | En uso | Sin uso |
|---|---|---|---|
| Correo | 500 | 480 | 4 % |
| Ofimática | 300 | 300 | 0 % |
| Base de datos | 20 | 18 | 10 % |
| Diseño gráfico | 40 | 46 | -15 % |
| Herramienta de analítica | 120 | 131 | -9.2 % |
| Videoconferencia | 600 | 410 | 31.7 % |
| Firma electrónica | 200 | 120 | 40 % |

**No se pudo procesar:** nada, todo lo que llegó se procesó. **Preguntas que hizo:** ninguna. **Fuentes:** `30-activos/licencias.xlsx`.

Qué hacer con estas señales lo decide el área de tecnología. El reporte solo dice cuáles licencias faltan y cuáles sobran.

La corrida quedó registrada como `2026-11-25-license-check-1`. El reporte completo está en `activos/2026-11/reporte-license-check.md`, y lo que te mostré, en `corridas/salida-license-check.md`, dentro de la carpeta de estado de la entidad.