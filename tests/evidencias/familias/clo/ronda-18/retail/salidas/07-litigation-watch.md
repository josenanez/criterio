# /criterio-legal:litigation-watch 

Los términos ya estaban vigentes (versión 1.6), así que no hizo falta registrar la aceptación.

# Los procesos · Almacenes Caribe · al 2026-10-06

**Entidad:** Almacenes Caribe (900765432) · **Fecha de corte:** 2026-10-06 · **Procesado:** 2026-10-06 · **Agente:** Fidel, versión 2.0.0 · **Comando:** `litigation-watch`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La próxima actuación de un proceso vence dentro de los días configurados (`litigation_deadline_near`) | proceso 2025-00087: «Alegatos de conclusión» el 2026-10-14, en 8 días | 8.000.000,00 | Luis Paz | 8 | `60-procesos/procesos.csv` fila 3 |
| 2 | Un proceso no tiene abogado responsable (`litigation_without_owner`) | proceso 2025-00412: no tiene abogado responsable en el registro | — | — | — | `60-procesos/procesos.csv` fila 4 |

## El resultado

| Radicado | Despacho | Etapa | Calificación | Pretensión | Provisión | Próxima actuación | Fecha | Días | Responsable |
|---|---|---|---|---|---|---|---|---|---|
| 2025-00087 | Juzgado Laboral 1 | alegatos | posible | 8.000.000,00 | — | Alegatos de conclusión | 2026-10-14 | 8 | Luis Paz |
| 2024-00311 | Juzgado Civil 3 | pruebas | probable | 24.000.000,00 | 16.000.000,00 | Audiencia de pruebas | 2026-11-25 | 50 | Ana Gil |
| 2025-00412 | Superintendencia | descargos | remota | 4.000.000,00 | — | Respuesta al pliego | 2027-01-20 | 106 | — |

Sin opinión jurídica: la calificación y la provisión son de quien lleva el proceso.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `60-procesos/procesos.csv`

La corrida quedó registrada con el id `2026-10-06-litigation-watch-1`. La salida completa está en `estado-legal/900765432-almacenes-caribe/corridas/salida-litigation-watch.md`.