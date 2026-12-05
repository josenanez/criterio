# /criterio-resilience:backup-check 

Un sistema pasó su RPO sin respaldo exitoso: Core, con 72.0 horas entre el 2026-10-10 01:00 y el 2026-10-13 01:00. Su RPO es de 24 horas. Correo tuvo una brecha de 48.0 horas y su RPO es de 48 horas, así que el reporte no lo marca como señal.

Los términos ya estaban vigentes (versión 1.6, aceptada con la 2.2.1), así que no pedí aceptarlos de nuevo. No hubo preguntas en la corrida.

# Los respaldos · Banco Cordillera Sintético · periodo 2026-10

**Entidad:** Banco Cordillera Sintético (901555123) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.2.1 · **Comando:** `backup-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un sistema pasó más horas que su RPO sin un respaldo exitoso (`backup_gap_over_rpo`) | Core: pasaron 72.0 horas sin respaldo exitoso (del 2026-10-10 01:00 al 2026-10-13 01:00) y su RPO es de 24 horas | — | — | — | `90-continuidad/bia.csv` fila 2 · `90-continuidad/respaldos.csv` fila 10 |

## El resultado

| Sistema | RPO (horas) | Respaldos exitosos | Mayor brecha (horas) |
|---|---|---|---|
| Core | 24 | 5 | 72.0 |
| Correo | 48 | 4 | 48.0 |

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `90-continuidad/bia.csv`
- `90-continuidad/respaldos.csv`

La corrida quedó registrada como `2026-10-15-backup-check-1`. Guardé la salida completa en `estado-seguridad/901555123-banco-cordillera-sintetico/corridas/salida-backup-check.md`.