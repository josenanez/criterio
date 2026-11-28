# /criterio-assets:cloud-check 

Solo hay factura de la nube de 2026-10. El periodo 2026-11 salió vacío, así que el reporte es de 2026-10. Los términos (versión 1.6) ya estaban vigentes y no hubo que registrar aceptación.

# La nube contra su presupuesto · Software del Guayas Sintético · periodo 2026-10

**Entidad:** Software del Guayas Sintético (1792468135001) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Domingo, versión 0.4.0 · **Comando:** `cloud-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La factura de la nube de una cuenta supera su presupuesto más la tolerancia de la política (`cloud_over_budget`) | Analítica: la nube facturó 18,000 en 2026-10 y el presupuesto es 15,000; la política tolera un 5 % más | 3,000.00 | — | — | `50-nube/factura_de_la_nube_2026-10.xlsx` fila 5 · `50-nube/presupuesto_de_la_nube_2026.xlsx` fila 4 |
| 2 | La factura de la nube de una cuenta supera su presupuesto más la tolerancia de la política (`cloud_over_budget`) | Canales digitales: la nube facturó 25,500 en 2026-10 y el presupuesto es 22,500; la política tolera un 5 % más | 3,000.00 | — | — | `50-nube/factura_de_la_nube_2026-10.xlsx` fila 6 · `50-nube/presupuesto_de_la_nube_2026.xlsx` fila 5 |

## El resultado

**Tolerancia de la política sobre el presupuesto de cada cuenta:** 5 %.

| Cuenta | Facturado | Presupuesto |
|---|---|---|
| Analítica | 18,000 | 15,000 |
| Canales digitales | 25,500 | 22,500 |
| Desarrollo | 4,500 | 5,000 |
| Producción | 41,000 | 40,000 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-nube/factura_de_la_nube_2026-10.xlsx`
- `50-nube/presupuesto_de_la_nube_2026.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cto/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-cloud-check-1`, con la salida en `estado-tecnologia/1792468135001-software-del-guayas-sintetico/corridas/salida-cloud-check.md`.