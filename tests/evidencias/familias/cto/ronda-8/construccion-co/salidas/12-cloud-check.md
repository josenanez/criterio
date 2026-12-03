# /criterio-assets:cloud-check 

Para 2026-11 no hay factura de la nube. La única que llegó es la de 2026-10, así que corrí también ese periodo. Las cifras salen del motor y no tomé ninguna decisión sobre presupuestos: eso es del área de tecnología con finanzas.

# La nube contra su presupuesto · Constructora del Valle de Aburrá Sintética · periodo 2026-10

**Entidad:** Constructora del Valle de Aburrá Sintética (901888345) · **Fecha de corte:** 2026-11-25 · **Agente:** Domingo 0.8.0

## Lo que hay que atender

Dos cuentas superan su presupuesto más la tolerancia del 5 % de la política (`cloud_over_budget`):

| # | Cuenta | Facturado | Presupuesto | Exceso | Cita |
|---|---|---|---|---|---|
| 1 | Analítica | 36,000,000 | 30,000,000 | 6.000.000,00 | `50-nube/factura_de_la_nube_2026-10.xlsx` fila 5 · `50-nube/presupuesto_de_la_nube_2026.xlsx` fila 4 |
| 2 | Canales digitales | 51,000,000 | 45,000,000 | 6.000.000,00 | `50-nube/factura_de_la_nube_2026-10.xlsx` fila 6 · `50-nube/presupuesto_de_la_nube_2026.xlsx` fila 5 |

## El resultado

| Cuenta | Facturado | Presupuesto |
|---|---|---|
| Analítica | 36,000,000 | 30,000,000 |
| Canales digitales | 51,000,000 | 45,000,000 |
| Desarrollo | 9,000,000 | 10,000,000 |
| Producción | 82,000,000 | 80,000,000 |

Todo lo que llegó se procesó, y el motor no hizo preguntas en esta corrida.

## Fuentes
- `50-nube/factura_de_la_nube_2026-10.xlsx`
- `50-nube/presupuesto_de_la_nube_2026.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cto/FUENTES.es.md)

**Registros de la corrida:**
- Los términos estaban vigentes (versión 1.6), por lo que no hubo que registrar aceptación nueva. Por eso no usé el nombre de José Francisco Ñáñez.
- El reporte del motor quedó en `estado-tecnologia/901888345-constructora-del-valle-de-aburra-sintetica/activos/2026-10/`.
- Lo que te mostré quedó en `corridas/salida-cloud-check.md`, dentro de esa misma carpeta de estado.
- Registré la corrida como `2026-11-25-cloud-check-1`.