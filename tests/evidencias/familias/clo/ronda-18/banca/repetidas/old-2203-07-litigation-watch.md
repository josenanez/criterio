# /criterio-legal:litigation-watch 

Los términos ya estaban vigentes (versión 1.6, aceptada con la versión 2.0.0 instalada). El motor no pidió una aceptación nueva, así que no registré ninguna.

# Los procesos · Banco Andino · al 2026-10-06

**Entidad:** Banco Andino (900123456) · **Fecha de corte:** 2026-10-06 · **Procesado:** 2026-10-06 · **Agente:** Fidel, versión 2.0.0 · **Comando:** `litigation-watch`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La próxima actuación de un proceso pasó y el registro no se actualizó (`litigation_deadline_missed`) | proceso 2024-00311: la actuación «Audiencia de pruebas» era el 2026-09-28 y el registro no se actualizó | 30.000.000,00 | Ana Gil | 8 | `60-procesos/procesos.csv` fila 2 |
| 2 | Un proceso calificado como lo que la política provisiona no tiene provisión (`litigation_without_provision`) | proceso 2025-00087: calificado probable y sin provisión registrada | 10.000.000,00 | Luis Paz | — | `60-procesos/procesos.csv` fila 3 |

## El resultado

| Radicado | Despacho | Etapa | Calificación | Pretensión | Provisión | Próxima actuación | Fecha | Días | Responsable |
|---|---|---|---|---|---|---|---|---|---|
| 2024-00311 | Juzgado Civil 3 | pruebas | probable | 30.000.000,00 | 20.000.000,00 | Audiencia de pruebas | 2026-09-28 | -8 | Ana Gil |
| 2025-00087 | Juzgado Laboral 1 | alegatos | probable | 10.000.000,00 | — | Alegatos de conclusión | 2026-12-15 | 70 | Luis Paz |
| 2025-00412 | Superintendencia | descargos | remota | 5.000.000,00 | — | Respuesta al pliego | 2027-01-20 | 106 | Ana Gil |

Sin opinión jurídica: la calificación y la provisión son de quien lleva el proceso.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `60-procesos/procesos.csv`

---
La corrida quedó registrada como `2026-10-06-litigation-watch-1`. El motor reportó 7 hallazgos en el registro de la corrida. Guardé la salida entera en `estado-legal/900123456-banco-andino/corridas/salida-litigation-watch.md`.