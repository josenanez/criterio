# /criterio-assets:asset-check 

Los términos vigentes (versión 1.6) ya estaban aceptados. Hay cinco señales: tres activos en producción sin soporte ni excepción, y dos sin dueño. Renovar, retirar o exceptuar un activo lo decide el comité de arquitectura.

# Cada activo con su dueño y su soporte · Agencia Distrital de Trámites Sintética · periodo 2026-11

**Entidad:** Agencia Distrital de Trámites Sintética (899999561) · **Fecha de corte:** 2026-11-25 · **Agente:** Domingo, versión 0.7.0 · **Comando:** `asset-check`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Activo en producción sin soporte del fabricante y sin excepción aprobada vigente (`asset_out_of_support`) | A-310 · Servidor de la base de datos de clientes: su fabricante terminó el soporte el 2025-12-31 | 329 | `30-activos/inventario_de_activos.xlsx` fila 8 |
| 2 | Ídem (`asset_out_of_support`) | A-101 · Servidor de reportes: soporte terminado el 2026-03-31 | 239 | `30-activos/inventario_de_activos.xlsx` fila 3 |
| 3 | Ídem (`asset_out_of_support`) | A-320 · Sistema operativo del servidor de pagos: soporte terminado el 2026-06-30 | 148 | `30-activos/inventario_de_activos.xlsx` fila 9 |
| 4 | Activo sin dueño (`asset_without_owner`) | A-210 · Servidor de integración | — | `30-activos/inventario_de_activos.xlsx` fila 6 |
| 5 | Activo sin dueño (`asset_without_owner`) | A-220 · Balanceador de carga | — | `30-activos/inventario_de_activos.xlsx` fila 7 |

## El resultado

| Activo | Dueño | Ambiente | Fin de soporte | Excepción hasta |
|---|---|---|---|---|
| A-100 · Sistema central | Infraestructura | Producción | 2028-12-31 | — |
| A-101 · Servidor de reportes | Infraestructura | Producción | 2026-03-31 | — |
| A-102 · Servidor del laboratorio | Infraestructura | Pruebas | 2024-06-30 | — |
| A-103 · Plataforma de correo | Infraestructura | Producción | 2026-12-31 | — |
| A-210 · Servidor de integración | — | Producción | 2029-06-30 | — |
| A-220 · Balanceador de carga | — | Producción | 2029-06-30 | — |
| A-310 · Servidor de la base de datos de clientes | Infraestructura | Producción | 2025-12-31 | — |
| A-320 · Sistema operativo del servidor de pagos | Infraestructura | Producción | 2026-06-30 | — |

Todo lo que llegó se procesó. El comando no hizo preguntas en esta corrida. La fuente es `30-activos/inventario_de_activos.xlsx`.

La corrida quedó registrada como `2026-11-25-asset-check-1`. La salida completa está en `estado-tecnologia/899999561-agencia-distrital-de-tramites-sintetica/corridas/salida-asset-check.md`.