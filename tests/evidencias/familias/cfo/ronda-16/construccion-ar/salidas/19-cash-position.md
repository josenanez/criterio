# /criterio-treasury:cash-position 

Posición de caja del periodo 2026-09, con los términos vigentes (versión 1.6) ya aceptados. Una cuenta se aparta de su proyección más del umbral.

# La posición de caja · Constructora del Paraná (sintética) · periodo 2026-09

**Entidad:** Constructora del Paraná (sintética) (30715660438) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `cash-position`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | El saldo real de una cuenta se aparta de su proyección más del umbral (`cash_vs_forecast`) | pacifico-15702: saldo 75.000.000,00 contra 97.500.000,00 proyectado (-23,1) | 22.500.000,00 | — | — | `2026-09/20-bancos/pacifico-15702/extracto.xlsx` fila 3 · `2026-09/60-tesoreria/flujo-proyectado.xlsx` fila 3 |

## El resultado

**Caja consolidada:** 92.578.750,00

| Cuenta | Moneda | Saldo | Según | Mínimo | Proyectado | Desviación % |
|---|---|---|---|---|---|---|
| andino-15701 | ARS | 17.578.750,00 | extracto | 6.289.375,00 | 17.578.750,00 | 0,00 |
| pacifico-15702 | ARS | 75.000.000,00 | extracto | 35.000.000,00 | 97.500.000,00 | -23,08 |

Áurea no mueve dinero ni entra a un portal bancario: procesa las exportaciones.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `2026-09/20-bancos/pacifico-15702/extracto.xlsx`
- `2026-09/60-tesoreria/flujo-proyectado.xlsx`

La corrida quedó registrada como `2026-10-06-cash-position-1`. El reporte está en `estado-finanzas/30715660438-constructora-del-parana-sintetica/tesoreria/2026-09/reporte-cash-position.md`. La salida está en `corridas/salida-cash-position.md`, en la misma carpeta de estado.