# /criterio-security:security-setup seguridad/901555123-banco-cordillera-sintetico

Alexis quedó instalada sobre Banco Cordillera Sintético (901555123, CO), periodo 2026-10, y la primera ficha ya está calculada.

**Qué dejé hecho**
- **Configuración:** `.criterio/seguridad/901555123/config.json`. El motor la validó sin problemas.
- **Términos:** la versión 1.6 quedó aceptada a nombre de José Francisco Ñáñez, con fecha 2026-10-15. Los comprobantes están en `.criterio/terminos/aceptacion-criterio-security-2.5.0-2026-10-15.md` y `.pdf`.
- **Columnas:** no registré nada en `columns`. Revisé las cabeceras de sistemas, terceros y riesgos. No pude abrir las de la declaración de aplicabilidad porque no hay `openpyxl`. El motor la procesó igual, con las columnas por omisión.
- **Ficha:** `estado-seguridad/…/seguridad/2026-10/ficha.json`. Lleva 12 evidencias de controles, 3 revisiones de accesos y 3 evaluaciones de terceros. Dejé en `reviewed` el borrador A.8.28 (sin aprobar) y `excepciones.csv`.
- **Corrida:** quedó registrada como `2026-10-15-security-setup-1`.

**Lo que no abrí**
Excluí tres archivos por su nombre o extensión: `00-referencia/credenciales-vpn.txt`, `10-controles/A.8.24_certificados/servidor-web.pem` y `90-continuidad/respaldo-correo-2026-06-20.zip`.

**Reporte de control-evidence**
Dos cosas que atender, según el reporte (`reporte-control-evidence.md`):
1. **A.8.15 · Registro de eventos:** figura «Implementado» y no tiene ninguna evidencia de que operó. El responsable es el Oficial de cumplimiento.
2. **A.5.18 · Derechos de acceso:** la evidencia más reciente es del 2026-06-30 y su periodicidad es de 92 días. Venció el 2026-09-30, hace 15 días.

En total el periodo trae 13 señales. Incluyen excepciones, accesos, terceros y riesgos, que muestran sus propios comandos. Ningún control se declara cumplido.

**Lo que contesté por omisión**
- **Marca `_CRITERIO_SEGURIDAD.txt`:** no la dejé, porque no tenía autorización para crear nada en la carpeta de documentos.
- **Tarea del reloj:** no la creé, porque no hubo un sí explícito. Para correrlo a mano: `/criterio-security:security-wake`.

Los archivos de `80-revisiones/` (3) quedaron marcados como fuera de lugar; irían en `70-incidentes/`. No moví nada.