# /criterio-treasury:debt-watch 

Los dos covenants del crédito de tesorería cumplen en el periodo 2026-09 y no hay nada abierto que atender. Los términos (v1.6) ya estaban vigentes, así que no registré ninguna aceptación nueva. El reporte lo generó el motor con `--today 2026-10-06`.

# La deuda y sus covenants · Aseguradora del Pacífico Central (sintética) · periodo 2026-09

**Entidad:** Aseguradora del Pacífico Central (sintética) (3101516239) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 2.4.2 · **Aprueba:** Gerencia financiera · **Comando:** `debt-watch`

## Lo que hay que atender
Nada abierto en lo que procesa este comando.

## El resultado
| Obligación | Indicador | Valor | Límite | Estado |
|---|---|---|---|---|
| Crédito de tesorería | Razón corriente | 2.92 | >= 1.46 | cumple |
| Crédito de tesorería | Endeudamiento | 0.34 | <= 0.68 | cumple |

| Obligación | Tipo | Contraparte | Saldo | Vence | Días |
|---|---|---|---|---|---|
| Crédito de tesorería | deuda | Banco del Norte | 440.000.000,00 | 2027-01-04 | 90 |
| Inversión a término | inversion | Banco del Sur | 165.000.000,00 | 2027-04-24 | 200 |

Áurea no recomienda una inversión, un financiamiento ni una cobertura: la decisión es de una persona.

## Lo que no se pudo procesar
Todo lo que llegó se procesó.

## Las preguntas que hizo
Ninguna en esta corrida.

## Fuentes
- Sin documentos citados.

Dejé la salida en `estado-finanzas/3101516239-aseguradora-del-pacifico-central-sintetica/corridas/salida-debt-watch.md` y registré la corrida como `2026-10-06-debt-watch-1`, con 0 hallazgos.

El reporte no apareció en la ruta `<estado>/tesoreria/2026-09/` que menciona el comando. Solo copié a `corridas/` lo que el motor imprimió.