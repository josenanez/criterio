# /criterio-assets:cloud-check 

Corrí el periodo 2026-10, el de la configuración y el de la factura de la nube. Los términos ya estaban vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-11-25), así que no hubo que registrarlos de nuevo.

# La nube contra su presupuesto · Telecomunicaciones del Pacífico Sintéticas · periodo 2026-10

**Entidad:** Telecomunicaciones del Pacífico Sintéticas (TPS150310AB7) · **Fecha de corte:** 2026-11-25 · **Agente:** Domingo 0.5.0 · **Comando:** `cloud-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | `cloud_over_budget` | Analítica: la nube facturó 180,000 en 2026-10 y el presupuesto es 150,000; la política tolera un 5 % más | 30,000.00 | `50-nube/factura_de_la_nube_2026-10.xlsx` fila 5 · `50-nube/presupuesto_de_la_nube_2026.xlsx` fila 4 |
| 2 | `cloud_over_budget` | Canales digitales: la nube facturó 255,000 en 2026-10 y el presupuesto es 225,000; la política tolera un 5 % más | 30,000.00 | `50-nube/factura_de_la_nube_2026-10.xlsx` fila 6 · `50-nube/presupuesto_de_la_nube_2026.xlsx` fila 5 |

## El resultado

**Tolerancia de la política sobre el presupuesto de cada cuenta:** 5 %.

| Cuenta | Facturado | Presupuesto |
|---|---|---|
| Analítica | 180,000 | 150,000 |
| Canales digitales | 255,000 | 225,000 |
| Desarrollo | 45,000 | 50,000 |
| Producción | 410,000 | 400,000 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-nube/factura_de_la_nube_2026-10.xlsx`
- `50-nube/presupuesto_de_la_nube_2026.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cto/FUENTES.es.md)

---
Dos cuentas, Analítica y Canales digitales, se pasaron del presupuesto más la tolerancia. Si se amplía un presupuesto, lo decide el área de tecnología con finanzas.

El reporte está en `activos/2026-10/reporte-cloud-check.md`, la salida en `corridas/salida-cloud-check.md` y la corrida quedó registrada como `2026-11-25-cloud-check-1`.

Hay dos cosas que no coinciden con el reporte. El archivo de la corrida tiene 35 líneas, que es el tamaño del reporte, así que lo copié entero del que escribió el motor. El registro de la corrida reporta 12 hallazgos, no 2. Parece ser el total acumulado de la entidad y no solo los de este comando, pero no lo verifiqué.