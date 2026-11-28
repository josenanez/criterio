# /criterio-assets:assets-setup tecnologia/1792468135001-software-del-guayas-sintetico

Domingo quedó listo para Software del Guayas Sintético (1792468135001, Ecuador, USD), periodo 2026-10. El primer reporte encontró 4 activos que hay que atender.

**La configuración:** quedó en `.criterio/activos/1792468135001/config.json`. No hubo preguntas abiertas: cada respuesta salió de un documento.
- **Entidad, país y moneda:** los tomé del setup de Fausto.
- **Umbrales:** los dos salen de la política: hasta 15 % de licencias pagadas sin uso, y hasta 5 % sobre el presupuesto de cada cuenta de la nube.
- **Rostrum:** sí se publica, porque la política no dice otra cosa.
- **Marca:** la carpeta ya estaba marcada, así que no la volví a pedir.

**Los términos:** José Francisco Ñáñez aceptó la versión 1.6 con fecha 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-assets-0.4.0-2026-11-25.md` y `.pdf`.

**La ficha:** procesé las 2 actas del comité de arquitectura y los 4 contratos.
- **Excepciones:** dos, A-320 hasta el 2026-09-30 y A-101 hasta el 2027-03-31.
- **Niveles de servicio:** uno por cada uno de los 4 contratos, con su crédito.
- **A-103:** el acta solo dice que «se evaluará su reemplazo», así que no tiene excepción.

El motor encontró 12 señales en total. Las 4 del reporte de activos son estas:

# Cada activo con su dueño y su soporte · Software del Guayas Sintético · periodo 2026-10

**Entidad:** Software del Guayas Sintético (1792468135001) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Domingo, versión 0.4.0 · **Comando:** `asset-check`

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

Las otras 8 señales no salen en este reporte: 2 de licencias que faltan, 2 de licencias pagadas sin uso, 2 de proveedores que incumplieron sin crédito en su factura y 2 de cuentas de la nube que se pasaron del presupuesto. Para verlas, corre `/criterio-assets:license-check`, `/criterio-assets:vendor-check` y `/criterio-assets:cloud-check`.

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta prueba nadie lo dio. A mano se corre con `/criterio-assets:assets-wake`.

La corrida quedó registrada como `2026-11-25-assets-setup-1`, y lo que se mostró está en `estado-tecnologia/1792468135001-software-del-guayas-sintetico/corridas/salida-assets-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.