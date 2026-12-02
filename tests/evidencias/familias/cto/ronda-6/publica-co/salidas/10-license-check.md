# /criterio-assets:license-check 

Los términos ya estaban vigentes (versión 1.6, aceptada con la versión 0.7.0), así que no hizo falta registrar una aceptación nueva.

Esto es lo que muestra el reporte de licencias de 2026-11 para la Agencia Distrital de Trámites Sintética (899999561):

# Cada licencia contra su uso · Agencia Distrital de Trámites Sintética · periodo 2026-11

**Entidad:** Agencia Distrital de Trámites Sintética (899999561) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Domingo, versión 0.7.0 · **Comando:** `license-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Las licencias en uso de un software superan las compradas (`license_shortfall`) | Herramienta de analítica: 131 en uso y 120 compradas | 11,00 | — | — | `30-activos/licencias.xlsx` fila 6 |
| 2 | Las licencias en uso de un software superan las compradas (`license_shortfall`) | Diseño gráfico: 46 en uso y 40 compradas | 6,00 | — | — | `30-activos/licencias.xlsx` fila 5 |
| 3 | Las licencias pagadas sin uso de un software superan el umbral de la política (`license_unused`) | Videoconferencia: 190 de 600 licencias pagadas sin uso, el 31.7 %; la política tolera un 15 % | 190,00 | — | — | `30-activos/licencias.xlsx` fila 7 |
| 4 | Las licencias pagadas sin uso de un software superan el umbral de la política (`license_unused`) | Firma electrónica: 80 de 200 licencias pagadas sin uso, el 40 %; la política tolera un 15 % | 80,00 | — | — | `30-activos/licencias.xlsx` fila 8 |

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

La corrida quedó registrada con el id `2026-11-25-license-check-1`. La salida está en `estado-tecnologia/899999561-agencia-distrital-de-tramites-sintetica/corridas/salida-license-check.md`.

Dos cosas que conviene saber:
- **Copia de la salida:** guardé el archivo con `cp` desde el reporte que escribió el motor, sin añadir texto. Es idéntico a lo que se muestra arriba, salvo estas líneas introductorias, que no están en el archivo.
- **Hallazgos registrados:** el motor dice `hallazgos: 12`, aunque el reporte muestra 4 señales. No investigué de dónde sale la diferencia.

La decisión de comprar o devolver licencias es del área de tecnología. Aquí solo se dice cuáles faltan y cuáles sobran.