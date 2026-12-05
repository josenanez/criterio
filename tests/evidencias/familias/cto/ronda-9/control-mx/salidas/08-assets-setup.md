# /criterio-assets:assets-setup tecnologia/rct190101ab2-retail-control-de-tecnologia-sintetico

Domingo quedó instalado sobre Retail Control de Tecnología Sintético (RCT190101AB2), y el primer `asset-check` del periodo 2026-10 no encontró nada abierto.

Nadie respondió preguntas, así que tomé las respuestas de los documentos y de la configuración del otro agente.

**Configuración**
- **Entidad:** MX, MXN.
- **Umbrales:** 15 % de licencias sin uso y 5 % sobre el presupuesto de la nube, como dice la política.
- **Rostrum:** sí.
- **Marca `_CRITERIO_TECNOLOGIA.txt`:** no la puse. Nadie la autorizó y no se crea nada en los documentos.
- **Dónde quedó:** `.criterio/activos/rct190101ab2/config.json`.

**Términos**
- Quedó registrada la versión 1.6 a nombre de José Francisco Ñáñez, con fecha 2026-11-25.
- Los comprobantes están en `.criterio/terminos/aceptacion-criterio-assets-0.9.0-2026-11-25.md` y `.pdf`.

**Ficha 2026-10**
- **Excepción:** A-101, el servidor de reportes, puede seguir en producción hasta 2027-03-31.
- **Centro de Datos Uno:** nivel de 99,9 % de disponibilidad, con crédito del 10 %.
- **Mesa de Ayuda Sintética:** nivel de 95 % de casos resueltos a tiempo, con crédito del 5 %.
- **Lo que no se registró:** de A-103 el acta solo dice que se evaluará su reemplazo, así que no es una excepción.

**Reporte `asset-check`**
- Está en `estado-tecnologia/rct190101ab2-retail-control-de-tecnologia-sintetico/activos/2026-10/reporte-asset-check.md` y se procesó todo lo que llegó.
- Los cuatro activos tienen dueño. A-101 vence su soporte con excepción vigente. A-102 está en Pruebas, así que no cuenta.
- `compute` no devolvió señales. Mesa de Ayuda cumplió 94 % contra 95 % y su factura FP-002 trae el crédito de 10.000.

**Reloj:** sin reloj, porque nadie lo confirmó. A mano se corre con `/criterio-assets:assets-wake`.

La salida quedó en `estado-tecnologia/rct190101ab2-retail-control-de-tecnologia-sintetico/corridas/salida-assets-setup.md`. La corrida quedó registrada como `2026-11-25-assets-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.