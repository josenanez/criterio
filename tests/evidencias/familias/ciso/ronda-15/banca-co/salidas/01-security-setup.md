# /criterio-security:security-setup seguridad/901555123-banco-cordillera-sintetico

Alexis quedó lista sobre Banco Cordillera (sintético), 901555123. Corrió completa, con una salvedad: el reloj diario no se programó. No hubo un sí explícito, así que se corre a mano con `/criterio-security:security-wake`.

**Quedó configurado**
- **Fecha y términos:** todo se calculó con fecha 2026-10-15. Los términos 1.6 quedaron aceptados a nombre de José Francisco Ñáñez, con comprobante en `.criterio/terminos/` (Markdown y PDF).
- **Carpeta y marca:** usé la única carpeta candidata, `seguridad/901555123-banco-cordillera-sintetico`, y le dejé la marca `_CRITERIO_SEGURIDAD.txt`.
- **Columnas:** el motor reconoció las columnas de la declaración de aplicabilidad, sistemas, terceros y riesgos. `columns` quedó vacío.
- **Dónde quedó:** la configuración está en `.criterio/seguridad/901555123/config.json`. El estado y el reporte están en `estado-seguridad/901555123-banco-cordillera-sintetico/`.

**Lo que hay que atender**
1. **A.8.15 · Registro de eventos** figura «Implementado» y no tiene ninguna evidencia de que operó. El responsable es el Oficial de cumplimiento.
2. **A.5.18 · Derechos de acceso** tiene su última evidencia del 2026-06-30. Con periodicidad de 92 días venció el 2026-09-30, hace 15 días. El responsable es el Jefe de infraestructura.

Ningún control se declara cumplido aquí.

**No abrí**
- `00-referencia/credenciales-vpn.txt`
- `10-controles/A.8.24_certificados/servidor-web.pem`
- `90-continuidad/respaldo-correo-2026-06-20.zip`

Las tres `*_revision.md` de `80-revisiones/` irían en `70-incidentes/`. No moví nada.

**Ficha del periodo:** 12 evidencias de control, 3 revisiones de accesos y 3 evaluaciones de terceros. El borrador `A.8.28_borrador-guia-codificacion.docx` quedó como revisado y no cuenta como evidencia.

Registré la corrida, con 13 hallazgos en total contando las dos señales de arriba, en `corridas/2026-10-15-security-setup-1.md`. El reporte está en `estado-seguridad/901555123-banco-cordillera-sintetico/seguridad/2026-10/reporte-control-evidence.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.