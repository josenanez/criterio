# /criterio-assets:assets-setup tecnologia/20609876541-tiendas-del-rimac-sinteticas

Domingo está instalado para Tiendas del Rímac Sintéticas (RUC 20609876541) y el primer reporte de activos de 2026-10 está listo. Muestra 4 activos que hay que atender.

**Cómo quedó la instalación**
- Usé la única carpeta encontrada, `tecnologia/20609876541-tiendas-del-rimac-sinteticas`, que ya estaba marcada.
- Tomé los mismos datos de la entidad que en la instalación de Fausto: Perú, en soles, periodo 2026-10.
- Los dos umbrales salen de la política: se toleran hasta 15 % de licencias pagadas sin uso y hasta 5 % sobre el presupuesto de cada cuenta de la nube.
- Lo que encuentre se publica en Rostrum, y el estado se guarda en `estado-tecnologia/20609876541-tiendas-del-rimac-sinteticas`.
- La configuración está en `.criterio/activos/20609876541/config.json`.
- Registré los términos v1.6 a nombre de José Francisco Ñáñez, con fecha 2026-11-25. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-assets-0.4.0-2026-11-25.md` y su `.pdf`.

**Lo que llevé a la ficha**
- Dos excepciones del comité de arquitectura:
  - A-320, vigente hasta el 2026-09-30, según el acta de 2026-03.
  - A-101, vigente hasta el 2027-03-31, según el acta de 2026-10.
- A-103 no tiene excepción: el acta solo dice «se evaluará su reemplazo».
- El nivel de servicio y el crédito pactado de cada uno de los cuatro contratos de proveedores.

**Lo que hay que atender en los activos**
| # | Activo | Qué pasa | Días |
|---|---|---|---|
| 1 | A-310 · Servidor de la base de datos de clientes | Está en producción, su soporte terminó el 2025-12-31 y no tiene excepción | 329 |
| 2 | A-320 · Sistema operativo del servidor de pagos | Está en producción, su soporte terminó el 2026-06-30 y su excepción venció el 2026-09-30 | 148 |
| 3 | A-210 · Servidor de integración | No tiene dueño en el inventario | — |
| 4 | A-220 · Balanceador de carga | No tiene dueño en el inventario | — |

Procesé todos los documentos y no quedó ninguna pregunta abierta. Qué hacer con cada activo lo decide el comité de arquitectura.

El cálculo del periodo dejó en total 12 señales en `estado-tecnologia/20609876541-tiendas-del-rimac-sinteticas/activos/2026-10/resultados.json`. Además de las 4 de arriba hay 2 de licencias en uso sin comprar, 2 de licencias pagadas sin uso, 2 de proveedores que no cumplieron su nivel sin el crédito en la factura y 2 de cuentas de la nube que se pasaron de su presupuesto. Esas se ven con `/criterio-assets:license-check`, `/criterio-assets:vendor-check` y `/criterio-assets:cloud-check`.

**Revisión diaria:** no la programé, porque en esta prueba nadie dijo que sí. Para correrla a mano: `/criterio-assets:assets-wake`.

Lo que mostré quedó guardado en `estado-tecnologia/20609876541-tiendas-del-rimac-sinteticas/corridas/salida-assets-setup.md`, y la corrida quedó registrada como `2026-11-25-assets-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.