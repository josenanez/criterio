# /criterio-audit-work:sample-check 

Dos muestras de AT-2026-09 no se pueden reproducir. Las otras dos pruebas están bien: una se reproduce y la otra es por juicio.

# El muestreo · Banco Andino Sintético · periodo 2026-11

**Entidad:** Banco Andino Sintético (901777321) · **Fecha de corte:** 2026-11-24 · **Procesado:** 2026-11-24 · **Agente:** Justo, versión 1.6.0 · **Comando:** `sample-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Una muestra aleatoria no es la que da su semilla sobre su población (`sample_not_reproducible`) | AT-2026-09 · Desembolsos: con la semilla 20261102 la muestra de 30 sobre 400 partidas no es la que se registró (27 seleccionadas que la semilla no da) | `20-trabajos/muestras.csv` fila 4 · `20-trabajos/poblacion-pagos-2026.csv` |
| 2 | Una muestra aleatoria no registra su semilla (`sample_without_seed`) | AT-2026-09 · Accesos privilegiados: la muestra es aleatoria y no registra su semilla; nadie la puede reproducir | `20-trabajos/muestras.csv` fila 5 |

## El resultado

| Trabajo | Prueba | Método | Tamaño | Semilla | Población | Se reproduce |
|---|---|---|---|---|---|---|
| AT-2026-07 | Pagos a proveedores | aleatorio | 30 | 20261101 | 400 | sí |
| AT-2026-07 | Contratos de alto valor | juicio | 25 | — | — | — |
| AT-2026-09 | Desembolsos | aleatorio | 30 | 20261102 | 400 | no |
| AT-2026-09 | Accesos privilegiados | aleatorio | 30 | — | — | — |

La muestra aleatoria se reproduce así: los identificadores de la población ordenados y `random.Random(semilla).sample` con el tamaño registrado.

Todo lo que llegó se procesó. No hubo preguntas en esta corrida.

**Fuentes:** `20-trabajos/muestras.csv`, `20-trabajos/poblacion-pagos-2026.csv`

**Registro:** la salida está en `estado-auditoria/901777321-banco-andino-sintetico/corridas/salida-sample-check.md`. La corrida quedó registrada como `2026-11-24-sample-check-1`.

**Términos:** el motor los dio por vigentes (versión 1.6, ya aceptada en la 1.6.0), así que no registré ninguna aceptación nueva.