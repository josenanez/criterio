# /criterio-assets:assets-setup tecnologia/oct160421ab5-operadora-de-campos-del-tabasco-sintetica

Domingo ya está configurado para la Operadora de Campos del Tabasco Sintética, periodo 2026-10. Los términos quedaron aceptados a nombre de José Francisco Ñáñez el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-assets-0.7.0-2026-11-25.md` y `.pdf`. La configuración quedó en `.criterio/activos/oct160421ab5/config.json`. Las dos tolerancias salen de la política de 2025-11-20: 15 % de licencias pagadas sin uso y 5 % sobre el presupuesto de cada cuenta de la nube. La carpeta ya tenía la marca, así que no la volví a pedir.

Procesé las dos actas del comité de arquitectura y los cuatro contratos. A la ficha de 2026-10 pasaron las excepciones de A-320 y A-101 y el nivel de servicio de cada proveedor. A-103 no lleva excepción: el acta solo dice que «se evaluará su reemplazo». El cálculo dio 12 señales; este primer reporte muestra las 4 de los activos. Las de licencias, proveedores y nube (2 de cada una de las 6 clases) las muestran sus propios comandos.

# Cada activo con su dueño y su soporte · Operadora de Campos del Tabasco Sintética · periodo 2026-10

**Entidad:** Operadora de Campos del Tabasco Sintética (oct160421ab5) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Domingo, versión 0.7.0 · **Comando:** `asset-check`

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

**El reloj:** la tarea programada de los días hábiles a las 7:00 necesita un sí explícito, y en esta sesión nadie puede darlo, así que no la creé. A mano se corre con `/criterio-assets:assets-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-11-25-assets-setup-1`. Lo que se mostró está en `estado-tecnologia/oct160421ab5-operadora-de-campos-del-tabasco-sintetica/corridas/salida-assets-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.