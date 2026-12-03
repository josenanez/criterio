# /criterio-assets:assets-setup tecnologia/155767890-2-2019-clinica-bahia-de-panama-sintetica

Domingo está listo para la Clínica Bahía de Panamá Sintética y ya generó el primer reporte de activos, del periodo 2026-10.

- **Carpeta:** apareció una sola candidata, `tecnologia/155767890-2-2019-clinica-bahia-de-panama-sintetica`, que ya tenía la marca del setup de Fausto. No dejé otra marca. Procesé los 23 documentos; ninguno estaba fuera de lugar ni era ilegible.
- **Respuestas tomadas de los documentos:**
  - **Entidad:** Clínica Bahía de Panamá Sintética, 155767890-2-2019, PA, USD.
  - **Periodo:** 2026-10.
  - **Umbrales de la política (aprobada el 2025-11-20):** 15 % de licencias pagadas sin uso y 5 % de tolerancia sobre el presupuesto de cada cuenta de la nube.
  - **Publicar en Rostrum:** sí.
  - **Estado:** `estado-tecnologia/155767890-2-2019-clinica-bahia-de-panama-sintetica`.
- **Términos 1.6:** los mostré y quedaron aceptados por José Francisco Ñáñez el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-assets-0.8.0-2026-11-25.md` y en su `.pdf`.
- **Configuración:** `.criterio/activos/155767890-2-2019/config.json`.
- **Ficha 2026-10:** tiene dos excepciones aprobadas, A-320 hasta el 2026-09-30 y A-101 hasta el 2027-03-31. Tiene también los cuatro niveles de servicio que pactan los contratos, con su crédito. El acta solo menciona A-103 para evaluar su reemplazo, así que no tiene excepción.

Aparecieron 12 señales en total. En este reporte van las 4 de activos; las de licencias, proveedores y nube saldrán en sus propios reportes.

# Cada activo con su dueño y su soporte · Clínica Bahía de Panamá Sintética · periodo 2026-10

**Entidad:** Clínica Bahía de Panamá Sintética (155767890-2-2019) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Domingo, versión 0.8.0 · **Comando:** `asset-check`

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

---

**Cuándo vuelvo:** sin reloj, porque la tarea programada pide un sí explícito y en esta prueba nadie lo dio. Para correrlo a mano: `/criterio-assets:assets-wake`.

La corrida quedó registrada como `2026-11-25-assets-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.