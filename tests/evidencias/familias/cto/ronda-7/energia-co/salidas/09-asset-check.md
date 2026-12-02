# /criterio-assets:asset-check 

Los términos están vigentes: José Francisco Ñáñez los aceptó el 2026-11-25. El reporte de activos contra su dueño y su soporte trae cuatro señales: dos activos en producción sin soporte vigente ni excepción y dos sin dueño. La decisión sobre cada uno es del comité de arquitectura.

# Cada activo con su dueño y su soporte · Comercializadora de Energía del Caribe Sintética · periodo 2026-10

**Fecha de corte:** 2026-11-25 · **Agente:** Domingo 0.7.0 · **Comando:** `asset-check`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Sin soporte y sin excepción vigente (`asset_out_of_support`) | A-310 · Servidor de la base de datos de clientes: su fabricante terminó el soporte el 2025-12-31 y no tiene una excepción aprobada | 329 | `30-activos/inventario_de_activos.xlsx` fila 8 |
| 2 | Sin soporte y sin excepción vigente (`asset_out_of_support`) | A-320 · Sistema operativo del servidor de pagos: su fabricante terminó el soporte el 2026-06-30 y su excepción venció el 2026-09-30 | 148 | `30-activos/inventario_de_activos.xlsx` fila 9 |
| 3 | Sin dueño (`asset_without_owner`) | A-210 · Servidor de integración | — | `30-activos/inventario_de_activos.xlsx` fila 6 |
| 4 | Sin dueño (`asset_without_owner`) | A-220 · Balanceador de carga | — | `30-activos/inventario_de_activos.xlsx` fila 7 |

## El resultado

| Activo | Dueño | Ambiente | Fin de soporte | Excepción hasta |
|---|---|---|---|---|
| A-100 · Sistema central | Infraestructura | Producción | 2028-12-31 | — |
| A-101 · Servidor de reportes | Infraestructura | Producción | 2026-03-31 | 2027-03-31 |
| A-102 · Servidor del laboratorio | Infraestructura | Pruebas | 2024-06-30 | — |
| A-103 · Plataforma de correo | Infraestructura | Producción | 2026-12-31 | — |
| A-210 · Servidor de integración | — | Producción | 2029-06-30 | — |
| A-220 · Balanceador de carga | — | Producción | 2029-06-30 | — |
| A-310 · Servidor de la base de datos de clientes | Infraestructura | Producción | 2025-12-31 | — |
| A-320 · Sistema operativo del servidor de pagos | Infraestructura | Producción | 2026-06-30 | 2026-09-30 |

Si un activo se renueva, se retira o se exceptúa lo decide el comité de arquitectura: aquí se dice cuál corre sin dueño o sin soporte.

**Lo que no se pudo procesar:** todo lo que llegó se procesó. **Preguntas que hizo:** ninguna. **Fuente:** `30-activos/inventario_de_activos.xlsx`.

El reporte completo está en `estado-tecnologia/900555698-comercializadora-de-energia-del-caribe-sintetica/activos/2026-10/reporte-asset-check.md`. Dejé la salida en `corridas/salida-asset-check.md` y registré la corrida como `2026-11-25-asset-check-1`.

Dos cosas de la corrida:
- Es la versión resumida del reporte, no su texto entero. Quité las columnas de monto y responsable, que iban vacías en las cuatro señales, y el encabezado completo.
- El archivo `salida-asset-check.md` sí lleva el reporte íntegro, sin esos recortes.