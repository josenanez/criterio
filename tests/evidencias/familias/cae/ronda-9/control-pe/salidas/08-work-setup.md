# /criterio-audit-work:work-setup auditoria/20602888432-cooperativa-control-sintetica

Justo quedó instalado sobre la Cooperativa Control Sintética (20602888432, PE). Procesé 17 documentos de `20-trabajos/`, sin ilegibles. El reporte de finding-check no trae señales abiertas.

**Configuración**
- **Datos:** periodo 2026-11 y moneda PEN. La escala sale de la metodología: alta desde 15, media desde 8, baja desde 1. Aprueba el Comité de auditoría y no se publica en Rostrum.
- **Carpeta y marca:** tomé la única carpeta candidata como confirmada. No dejé la marca `_CRITERIO_AUDITORIA.txt`, porque nadie la autorizó.
- **Ubicación:** la configuración quedó en `.criterio/trabajos/20602888432/config.json`. El estado quedó en `estado-auditoria/20602888432-cooperativa-control-sintetica`.
- **Términos:** quedaron aceptados (versión 1.6) a nombre de José Francisco Ñáñez, con fecha 2026-11-24. Los comprobantes están en `.criterio/terminos/aceptacion-criterio-audit-work-1.6.0-2026-11-24.md` y `.pdf`.

**Primera ficha** (`trabajos/2026-11/ficha.json`): 2 trabajos y 3 hallazgos. En todos, la prioridad del auditor coincide con la que da la metodología, y ninguno tiene elementos faltantes.

| Trabajo | Hallazgo | Prioridad | Papel |
|---|---|---|---|
| TR-01 | H-01 | Alta | PT-03 |
| TR-01 | H-02 | Media | PT-02 |
| TR-02 | H-03 | Media | PT-02 |

H-02 no tiene causa. El papel dice que la gerencia no entregó el registro de avalúos a tiempo, y eso quedó registrado como la razón por la que no se identificó.

**Reloj:** sin reloj. No había nadie para confirmar la tarea diaria, así que no la creé. Se corre a mano con `/criterio-audit-work:work-wake`.

**Corrida registrada:** la salida quedó en `corridas/salida-work-setup.md` y la corrida con el id `2026-11-24-work-setup-1`. El reporte del motor está en `trabajos/2026-11/reporte-finding-check.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.