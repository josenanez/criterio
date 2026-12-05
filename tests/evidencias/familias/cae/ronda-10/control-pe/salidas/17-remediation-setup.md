# /criterio-remediation:remediation-setup auditoria/20602888432-cooperativa-control-sintetica

Remedios quedó instalada sobre la Cooperativa Control Sintética (RUC 20602888432), y la primera ficha y el reporte ya están generados. Registré la corrida y no dejé nada pendiente. Nadie respondió preguntas en esta sesión, así que tomé cada respuesta de los documentos.

- **Carpeta:** había una sola candidata, `auditoria/20602888432-cooperativa-control-sintetica`, y la usé.
- **Configuración:** quedó en `.criterio/seguimiento/20602888432/config.json` y el motor la validó sin problemas. Los valores salen de la metodología, salvo el país (PE, por el RUC de 11 dígitos) y la moneda (PEN), que deduje.
- **Valores fijados:**
  - Periodo 2026-11.
  - Máximo de 2 reprogramaciones.
  - Sin publicar en Rostrum.
  - Estado en `estado-auditoria/20602888432-cooperativa-control-sintetica`.
- **Términos:** versión 1.6, aceptados a nombre de José Francisco Ñáñez con fecha 2026-11-24. Los comprobantes en Markdown y PDF están en `.criterio/terminos/`.
- **Marca:** no dejé `_CRITERIO_AUDITORIA.txt` en la carpeta de auditoría. Es la opción que no crea archivos en los documentos de la entidad.
- **Ficha 2026-11:** procesé los 7 documentos de `30-seguimiento/` y ninguno quedó ilegible. Llevé a la ficha las evidencias de H-20 y H-21, la explicación del atraso de H-03 y el hallazgo externo RF-01 del revisor fiscal.
- **Reporte:** el motor no dejó nada abierto. Lista cuatro planes: H-01, H-02, H-03 y RF-01.
- **H-03:** su fecha compromiso es 2026-09-30, ya pasada al 2026-11-24, y tiene 2 reprogramaciones, el tope de la metodología. El reporte no la marca y no sé por qué. Esa observación es mía, no del motor, y decidir qué hacer con ella le toca al responsable de auditoría. Ya consta en la salida guardada.
- **Reloj:** no ofrecí la tarea programada, porque nadie podía confirmarla. Queda sin reloj; se corre a mano con `/criterio-remediation:remediation-wake`.

La salida completa está en `estado-auditoria/20602888432-cooperativa-control-sintetica/corridas/salida-remediation-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.