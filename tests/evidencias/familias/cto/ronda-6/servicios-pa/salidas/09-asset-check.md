# /criterio-assets:asset-check 

Los términos (v1.6) ya estaban vigentes y aceptados, así que no registré ninguna aceptación nueva. En esta corrida de prueba con fecha 2026-11-25 hay 5 activos por atender: 3 en producción sin soporte del fabricante y sin excepción aprobada, y 2 sin dueño.

El reporte completo está abajo, tal como lo escribió el motor.

# Cada activo con su dueño y su soporte · Servicios Profesionales del Canal Sintético · periodo 2026-11

**Entidad:** Servicios Profesionales del Canal Sintético (155734567-2-2021) · **Fecha de corte:** 2026-11-25 · **Agente:** Domingo, versión 0.7.0 · **Comando:** `asset-check`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | `asset_out_of_support` | A-310 · Servidor de la base de datos de clientes: en producción, fin de soporte 2025-12-31, sin excepción aprobada | 329 | `30-activos/inventario_de_activos.xlsx` fila 8 |
| 2 | `asset_out_of_support` | A-101 · Servidor de reportes: en producción, fin de soporte 2026-03-31, sin excepción aprobada | 239 | fila 3 |
| 3 | `asset_out_of_support` | A-320 · Sistema operativo del servidor de pagos: en producción, fin de soporte 2026-06-30, sin excepción aprobada | 148 | fila 9 |
| 4 | `asset_without_owner` | A-210 · Servidor de integración: el inventario no le asigna dueño | — | fila 6 |
| 5 | `asset_without_owner` | A-220 · Balanceador de carga: el inventario no le asigna dueño | — | fila 7 |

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

La corrida quedó registrada con el id `2026-11-25-asset-check-1`. El motor anotó 12 hallazgos en el registro, y el reporte muestra 5 filas en "Lo que hay que atender". No revisé a qué corresponde esa diferencia.

El reporte está en `estado-tecnologia/155734567-2-2021-servicios-profesionales-del-canal-sinteticos/activos/2026-11/reporte-asset-check.md`. La salida que te mostré está en `corridas/salida-asset-check.md` de esa misma carpeta, y es una copia del reporte, no esta respuesta con mi resumen. El motor la verificó al registrar la corrida.