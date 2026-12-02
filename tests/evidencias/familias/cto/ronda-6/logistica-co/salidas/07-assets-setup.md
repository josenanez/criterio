# /criterio-assets:assets-setup tecnologia/901444777-transportes-y-bodegas-del-magdalena-sinteticos

Domingo quedó configurado para Transportes y Bodegas del Magdalena Sintéticos (NIT 901444777), periodo 2026-10. La primera revisión de activos encontró 4 señales.

- **Configuración:** está en `.criterio/activos/901444777/config.json`. Repetí la entidad, el periodo y la carpeta de estado de la configuración del otro agente de la familia (Fausto). Tomé los dos umbrales de la política: 15 % de licencias pagadas sin uso y 5 % sobre el presupuesto de cada cuenta de la nube. Lo que encuentre se publica en Rostrum.
- **Términos v1.6:** quedan aceptados a nombre de José Francisco Ñáñez con fecha 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-assets-0.7.0-2026-11-25.md` y su `.pdf`.
- **Marca:** la carpeta ya tenía `_CRITERIO_TECNOLOGIA.txt`, así que no la volví a marcar.
- **Ficha 2026-10:** registré 2 excepciones de las actas del comité de arquitectura (A-320 y A-101) y el nivel de servicio de los 4 contratos. A-103 no tiene excepción: el acta solo dice que se evaluará su reemplazo.

Hay dos activos en producción sin soporte del fabricante y sin una excepción vigente: A-310 y A-320 (su excepción venció). Otros dos, A-210 y A-220, no tienen dueño en el inventario.

# Cada activo con su dueño y su soporte · Transportes y Bodegas del Magdalena Sintéticos · periodo 2026-10

**Entidad:** Transportes y Bodegas del Magdalena Sintéticos (901444777) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Domingo, versión 0.7.0 · **Comando:** `asset-check`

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

**Reloj:** quedó sin tarea programada, porque solo se crea con un sí explícito y en esta sesión de prueba nadie lo dio. A mano se corre con `/criterio-assets:assets-wake`.

**Cuándo vuelvo:** sin reloj.

**Lo demás del periodo:** el cálculo dejó otras 8 señales: 2 de licencias en uso sin licencia, 2 de licencias pagadas sin uso, 2 de proveedores que incumplieron su nivel sin crédito en la factura y 2 de cuentas de la nube por encima de su presupuesto. Se ven con `/criterio-assets:license-check`, `/criterio-assets:vendor-check` y `/criterio-assets:cloud-check`.

La corrida quedó registrada como `2026-11-25-assets-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.