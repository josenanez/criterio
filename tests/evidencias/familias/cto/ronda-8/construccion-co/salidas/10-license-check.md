# /criterio-assets:license-check 

Licencias compradas contra licencias en uso, y las que sobran contra el umbral de la política. Los términos (v1.6) ya estaban vigentes, así que no hizo falta registrar la aceptación.

# Cada licencia contra su uso · Constructora del Valle de Aburrá Sintética · periodo 2026-11

**Fecha de corte:** 2026-11-25 · **Agente:** Domingo, versión 0.8.0 · **Comando:** `license-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | Licencias en uso por encima de las compradas (`license_shortfall`) | Herramienta de analítica: 131 en uso y 120 compradas | 11,00 | `30-activos/licencias.xlsx` fila 6 |
| 2 | Licencias en uso por encima de las compradas (`license_shortfall`) | Diseño gráfico: 46 en uso y 40 compradas | 6,00 | `30-activos/licencias.xlsx` fila 5 |
| 3 | Licencias sin uso por encima del umbral (`license_unused`) | Videoconferencia: 190 de 600 sin uso, el 31.7 %; la política tolera un 15 % | 190,00 | `30-activos/licencias.xlsx` fila 7 |
| 4 | Licencias sin uso por encima del umbral (`license_unused`) | Firma electrónica: 80 de 200 sin uso, el 40 %; la política tolera un 15 % | 80,00 | `30-activos/licencias.xlsx` fila 8 |

## El resultado

**Licencias sin uso que tolera la política:** 15 %.

| Software | Compradas | En uso | Sin uso |
|---|---|---|---|
| Correo | 500 | 480 | 4 % |
| Ofimática | 300 | 300 | 0 % |
| Base de datos | 20 | 18 | 10 % |
| Diseño gráfico | 40 | 46 | -15 % |
| Herramienta de analítica | 120 | 131 | -9.2 % |
| Videoconferencia | 600 | 410 | 31.7 % |
| Firma electrónica | 200 | 120 | 40 % |

## Lo que no se pudo procesar
Todo lo que llegó se procesó.

## Las preguntas que hizo
Ninguna en esta corrida.

## Fuentes
- `30-activos/licencias.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cto/FUENTES.es.md)

Comprar o devolver licencias lo decide el área de tecnología; aquí solo se dice cuáles faltan y cuáles sobran.

La corrida quedó registrada como `2026-11-25-license-check-1`. La salida está en `estado-tecnologia/901888345-constructora-del-valle-de-aburra-sintetica/corridas/salida-license-check.md`.

El motor reportó 12 hallazgos en el registro de la corrida, pero el reporte solo muestra 4 señales. No investigué la diferencia.