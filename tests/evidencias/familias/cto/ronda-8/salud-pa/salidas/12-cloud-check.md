# /criterio-assets:cloud-check 

Corrí el periodo 2026-10, el de la factura de la nube que hay en la carpeta. El primer intento con 2026-11 salió vacío porque no hay factura de ese mes.

# La nube contra su presupuesto · Clínica Bahía de Panamá Sintética · periodo 2026-10

**Entidad:** Clínica Bahía de Panamá Sintética (155767890-2-2019) · **Fecha de corte:** 2026-11-25 · **Agente:** Domingo, versión 0.8.0

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | Factura de la nube sobre el presupuesto más la tolerancia (`cloud_over_budget`) | Analítica: facturó 18,000 y el presupuesto es 15,000; la política tolera un 5 % más | 3,000.00 | `50-nube/factura_de_la_nube_2026-10.xlsx` fila 5 · `50-nube/presupuesto_de_la_nube_2026.xlsx` fila 4 |
| 2 | Ídem (`cloud_over_budget`) | Canales digitales: facturó 25,500 y el presupuesto es 22,500; la política tolera un 5 % más | 3,000.00 | `50-nube/factura_de_la_nube_2026-10.xlsx` fila 6 · `50-nube/presupuesto_de_la_nube_2026.xlsx` fila 5 |

## El resultado

Tolerancia de la política: 5 %.

| Cuenta | Facturado | Presupuesto |
|---|---|---|
| Analítica | 18,000 | 15,000 |
| Canales digitales | 25,500 | 22,500 |
| Desarrollo | 4,500 | 5,000 |
| Producción | 41,000 | 40,000 |

Todo lo que llegó se procesó, y el agente no hizo preguntas en esta corrida. Las fuentes son las dos hojas de `50-nube/` y F-02 (`families/criterio-cto/FUENTES.es.md`).

El motor reportó los términos como vigentes (versión 1.6, aceptada con la versión 0.8.0 del plugin), así que no registré ninguna aceptación nueva a nombre de José Francisco Ñáñez. Si se amplía un presupuesto, lo decide el área de tecnología con finanzas.

La salida quedó en `estado-tecnologia/155767890-2-2019-clinica-bahia-de-panama-sintetica/corridas/salida-cloud-check.md`. La corrida quedó registrada como `2026-11-25-cloud-check-1`.