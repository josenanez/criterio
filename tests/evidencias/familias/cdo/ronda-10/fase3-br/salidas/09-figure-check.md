# /criterio-data-quality:figure-check 

Corrida de prueba sin interfaz: periodo 2026-09, términos vigentes (versión 1.6) y fecha 2026-10-15.

# Cada cifra contra su fuente · Banco do Brasil Sul (sintetizado) · periodo 2026-09

**Entidad:** Banco do Brasil Sul (sintetizado) (00000000000272) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Ariadna, versión 1.6.0 · **Comando:** `figure-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La cifra del informe no coincide con la de su fuente al mismo corte, más allá de la tolerancia que fija la organización (`figure_differs_from_source`) | «C-02» del informe 20-informes/balancete_2026-09-30.xlsx: el informe trae 3,890,000,000 y la fuente 3,820,000,000 al mismo corte, 2026-09-30: una diferencia de 70,000,000, más allá de la tolerancia del 0.5 % | 70.000.000,00 | — | — | `20-informes/balancete_2026-09-30.xlsx` · `30-linhagem/cifras-fonte_2026-09-30.xlsx` fila 3 |

## El resultado

**Tolerancia de la política de datos:** 0.5 %.

| Informe | Indicador | Corte | En el informe | En la fuente | Estado |
|---|---|---|---|---|---|
| `20-informes/balancete_2026-09-30.xlsx` | C-01 | 2026-09-30 | 1,450,000 | 1,450,000 | coincide |
| `20-informes/balancete_2026-09-30.xlsx` | C-02 | 2026-09-30 | 3,890,000,000 | 3,820,000,000 | distinta |
| `20-informes/balancete_2026-09-30.xlsx` | C-03 | 2026-09-30 | 215,000,000 | 214,500,000 | coincide |

Cuál cifra es la correcta lo decide quien firma el informe: aquí se dice cuál no coincide con su fuente.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-informes/balancete_2026-09-30.xlsx`
- `30-linhagem/cifras-fonte_2026-09-30.xlsx`
- Fuentes técnicas: F-01, F-02 (families/criterio-cdo/FUENTES.es.md)

---

La corrida quedó registrada como `2026-10-15-figure-check-1`. El registro del motor anota 4 hallazgos y este reporte muestra 1 señal. No sé a qué se debe la diferencia y no la revisé.