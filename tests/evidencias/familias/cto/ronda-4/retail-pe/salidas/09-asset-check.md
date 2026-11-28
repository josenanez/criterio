# /criterio-assets:asset-check 

Hay 5 señales abiertas: tres activos en producción sin soporte del fabricante ni excepción vigente, y dos activos sin dueño. Renovar, retirar o exceptuar un activo lo decide el comité de arquitectura.

# Cada activo con su dueño y su soporte · Tiendas del Rímac Sintéticas · periodo 2026-11

**Entidad:** Tiendas del Rímac Sintéticas (20609876541) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Domingo, versión 0.4.0 · **Comando:** `asset-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Activo en producción sin soporte y sin excepción vigente (`asset_out_of_support`) | A-310 · Servidor de la base de datos de clientes: el fabricante terminó el soporte el 2025-12-31; no tiene excepción aprobada | — | — | 329 | `30-activos/inventario_de_activos.xlsx` fila 8 |
| 2 | Ídem (`asset_out_of_support`) | A-101 · Servidor de reportes: fin de soporte 2026-03-31; sin excepción | — | — | 239 | `30-activos/inventario_de_activos.xlsx` fila 3 |
| 3 | Ídem (`asset_out_of_support`) | A-320 · Sistema operativo del servidor de pagos: fin de soporte 2026-06-30; sin excepción | — | — | 148 | `30-activos/inventario_de_activos.xlsx` fila 9 |
| 4 | Activo sin dueño (`asset_without_owner`) | A-210 · Servidor de integración: el inventario no le asigna dueño | — | — | — | `30-activos/inventario_de_activos.xlsx` fila 6 |
| 5 | Activo sin dueño (`asset_without_owner`) | A-220 · Balanceador de carga: el inventario no le asigna dueño | — | — | — | `30-activos/inventario_de_activos.xlsx` fila 7 |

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

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-activos/inventario_de_activos.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cto/FUENTES.es.md)

---
La corrida quedó registrada como `2026-11-25-asset-check-1`. El reporte está en `estado-tecnologia/20609876541-tiendas-del-rimac-sinteticas/activos/2026-11/reporte-asset-check.md`.

Dos cosas sobre lo que mostré arriba:
- **Resumen:** acorté la tabla de señales (las señales 2 a 5 repiten el texto de la 1) y la resumí en vez de copiarla entera. Lo que quedó guardado como salida tiene el reporte completo, tal cual lo escribió el motor.
- **Términos:** el motor los dio por vigentes, versión 1.6. No tuve que registrar la aceptación de José Francisco Ñáñez en esta sesión.