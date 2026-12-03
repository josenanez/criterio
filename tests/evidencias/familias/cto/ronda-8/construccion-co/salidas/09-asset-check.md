# /criterio-assets:asset-check 

Términos vigentes. Corrí el chequeo de activos contra su dueño y su soporte. Hay activos en producción sin soporte del fabricante ni excepción aprobada, y activos sin dueño. Decide el comité de arquitectura.

# Cada activo con su dueño y su soporte · Constructora del Valle de Aburrá Sintética · periodo 2026-11

**Entidad:** Constructora del Valle de Aburrá Sintética (901888345) · **Fecha de corte:** 2026-11-25 · **Agente:** Domingo, versión 0.8.0 · **Comando:** `asset-check`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Activo en producción sin soporte y sin excepción vigente (`asset_out_of_support`) | A-310 · Servidor de la base de datos de clientes: el fabricante terminó el soporte el 2025-12-31 | 329 | `30-activos/inventario_de_activos.xlsx` fila 8 |
| 2 | Ídem | A-101 · Servidor de reportes: soporte terminado el 2026-03-31 | 239 | fila 3 |
| 3 | Ídem | A-320 · Sistema operativo del servidor de pagos: soporte terminado el 2026-06-30 | 148 | fila 9 |
| 4 | Activo sin dueño (`asset_without_owner`) | A-210 · Servidor de integración | — | fila 6 |
| 5 | Activo sin dueño (`asset_without_owner`) | A-220 · Balanceador de carga | — | fila 7 |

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

Si un activo se renueva, se retira o se exceptúa lo decide el comité de arquitectura: aquí se dice cuál corre sin dueño o sin soporte.

**Lo que no se pudo procesar:** todo lo que llegó se procesó. **Preguntas que hizo:** ninguna. **Fuentes:** `30-activos/inventario_de_activos.xlsx`; F-02 (families/criterio-cto/FUENTES.es.md).

Dejé la salida en `corridas/salida-asset-check.md` y registré la corrida como `2026-11-25-asset-check-1`. El reporte completo del motor está en `activos/2026-11/reporte-asset-check.md`.

La aceptación de términos con el nombre de José Francisco Ñáñez no la registré en esta corrida. Los términos ya estaban vigentes y aceptados, y este comando no tiene un paso para registrarla; eso lo hace `/criterio-assets:assets-setup`.