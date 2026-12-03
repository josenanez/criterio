# /criterio-assets:assets-setup tecnologia/901888345-constructora-del-valle-de-aburra-sintetica

Domingo quedó instalado sobre la Constructora del Valle de Aburrá Sintética (NIT 901888345) con fecha de corte 2026-11-25. El primer reporte, de octubre de 2026, encontró dos activos en producción sin soporte y sin excepción vigente, y dos activos sin dueño.

- **Configuración:** quedó en `.criterio/activos/901888345/config.json`. Las respuestas vienen de la configuración que ya tenía Fausto y de la política: periodo 2026-10, hasta 15 % de licencias pagadas sin uso, hasta 5 % sobre el presupuesto de cada cuenta de la nube, publicar en Rostrum. No dejé ninguna pregunta abierta.
- **Términos:** quedaron aceptados por José Francisco Ñáñez el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-assets-0.8.0-2026-11-25.md` y `.pdf`.
- **Marca de la carpeta:** ya existía, así que no se tocó.
- **Ficha de 2026-10:** tiene 2 excepciones del comité de arquitectura (A-320 y A-101) y 4 niveles de servicio de los contratos. A-103 solo se menciona en un acta, así que no tiene excepción.
- **Señales:** el cálculo encontró 12. Este reporte trae las 4 de activos; las de licencias, proveedores y nube salen en sus propios comandos.
- **Corrida:** quedó registrada como `2026-11-25-assets-setup-1`.

# Cada activo con su dueño y su soporte · Constructora del Valle de Aburrá Sintética · periodo 2026-10

**Entidad:** Constructora del Valle de Aburrá Sintética (901888345) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Domingo, versión 0.8.0 · **Comando:** `asset-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un activo en producción pasó la fecha de fin de soporte de su fabricante sin una excepción aprobada vigente (`asset_out_of_support`) | A-310 · Servidor de la base de datos de clientes: corre en producción y su fabricante terminó el soporte el 2025-12-31; no tiene una excepción aprobada | — | — | 329 | `30-activos/inventario_de_activos.xlsx` fila 8 |
| 2 | Un activo en producción pasó la fecha de fin de soporte de su fabricante sin una excepción aprobada vigente (`asset_out_of_support`) | A-320 · Sistema operativo del servidor de pagos: corre en producción y su fabricante terminó el soporte el 2026-06-30; su excepción venció el 2026-09-30 | — | — | 148 | `30-activos/inventario_de_activos.xlsx` fila 9 |
| 3 | Un activo del inventario no tiene dueño (`asset_without_owner`) | A-210 · Servidor de integración: el inventario no le asigna un dueño | — | — | — | `30-activos/inventario_de_activos.xlsx` fila 6 |
| 4 | Un activo del inventario no tiene dueño (`asset_without_owner`) | A-220 · Balanceador de carga: el inventario no le asigna un dueño | — | — | — | `30-activos/inventario_de_activos.xlsx` fila 7 |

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

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-activos/inventario_de_activos.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cto/FUENTES.es.md)

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta sesión de prueba nadie lo dio. Para correrlo a mano: `/criterio-assets:assets-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.