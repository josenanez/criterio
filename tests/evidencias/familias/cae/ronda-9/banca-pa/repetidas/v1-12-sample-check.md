# /criterio-audit-work:sample-check 

Corrí el muestreo de Banco Interoceánico Sintético para 2026-11 y salió una señal: una muestra aleatoria no se reproduce.

Los términos (versión 1.6) ya estaban vigentes y aceptados, así que no registré ninguna aceptación nueva.

# El muestreo · Banco Interoceánico Sintético · periodo 2026-11

**Entidad:** Banco Interoceánico Sintético (155687654-2-2015) · **Fecha de corte:** 2026-11-24 · **Procesado:** 2026-11-24 · **Agente:** Justo, versión 1.6.0 · **Comando:** `sample-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una muestra aleatoria no es la que da su semilla sobre su población (`sample_not_reproducible`) | AT-2026-09 · Desembolsos: con la semilla 20261102 la muestra de 30 sobre 400 partidas no es la que se registró (27 seleccionadas que la semilla no da) | — | — | — | `20-trabajos/muestras.csv` fila 4 · `20-trabajos/poblacion-pagos-2026.csv` |

## El resultado

| Trabajo | Prueba | Método | Tamaño | Semilla | Población | Se reproduce |
|---|---|---|---|---|---|---|
| AT-2026-07 | Pagos a proveedores | aleatorio | 30 | 20261101 | 400 | sí |
| AT-2026-07 | Contratos de alto valor | juicio | 25 | — | — | — |
| AT-2026-09 | Desembolsos | aleatorio | 30 | 20261102 | 400 | no |
| AT-2026-10 | Conciliaciones | juicio | 12 | — | — | — |

La muestra aleatoria se reproduce así: los identificadores de la población ordenados y `random.Random(semilla).sample` con el tamaño registrado.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-trabajos/muestras.csv`
- `20-trabajos/poblacion-pagos-2026.csv`

La salida quedó en `estado-auditoria/155687654-2-2015-banco-interoceanico-sintetico/corridas/salida-sample-check.md`. La corrida quedó registrada como `2026-11-24-sample-check-1`.