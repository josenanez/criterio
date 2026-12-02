# /criterio-security:security-setup seguridad/766123458-minera-del-desierto-de-atacama-sintetica

Alexis quedó configurado para la Minera del Desierto de Atacama (sintética, 766123458) y ya hizo la primera ficha del periodo 2026-10.

Soy Alexis. Pongo cada control de la declaración de aplicabilidad al lado de la evidencia de que operó. No acepto riesgos ni declaro cumplido un control.

**Respuestas que tomé por sugeridas**, una por línea:
- **Carpeta:** solo había una candidata, `seguridad/766123458-minera-del-desierto-de-atacama-sintetica`, con las diez subcarpetas de la estructura.
- **Entidad:** Minera del Desierto de Atacama (sintética), 766123458, Chile, en pesos chilenos.
- **Periodo:** 2026-10.
- **Tablas:** el motor reconoció las columnas de las cuatro tablas sin que hubiera que indicarle ninguna. Son la declaración de aplicabilidad, la de sistemas, la de terceros y el registro de riesgos.
- **Estado:** se guarda en `estado-seguridad/766123458-minera-del-desierto-de-atacama-sintetica`.
- **Términos 1.6:** los mostré tal cual y quedaron aceptados por José Francisco Ñáñez con fecha 2026-10-15. El comprobante está en `.criterio/terminos/aceptacion-criterio-security-1.8.0-2026-10-15.md` y en su `.pdf`.
- **Marca:** dejé `_CRITERIO_SEGURIDAD.txt` en la carpeta de la entidad.

**Lo que no abro.** Te sugiero sacar estos tres archivos de la carpeta de evidencia:
- `00-referencia/credenciales-vpn.txt`, que por su nombre es una credencial.
- `10-controles/A.8.24_certificados/servidor-web.pem`, que es una llave o un certificado.
- `90-continuidad/respaldo-correo-2026-06-20.zip`, que es un respaldo.

**Archivos fuera de su lugar.** Es solo una sugerencia y no moví nada: las revisiones de INC-MDC-101, 102 y 103 están en `80-revisiones/`, y el inventario las ubicaría en `70-incidentes/`.

**Primera ficha.** Crucé 12 evidencias de control, 3 revisiones de accesos y 3 evaluaciones de terceros. El borrador `A.8.28_borrador-guia-codificacion.docx` no cuenta como evidencia porque dice «sin aprobar».

**Reporte del motor**, en `estado-seguridad/766123458-minera-del-desierto-de-atacama-sintetica/seguridad/2026-10/reporte-control-evidence.md`. Lo que hay que atender:

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | `control_without_evidence` | A.8.15 · Registro de eventos: figura «Implementado» y la ficha no tiene ninguna evidencia de que operó | Oficial de cumplimiento | — | `00-referencia/declaracion-aplicabilidad.xlsx` fila 12 |
| 2 | `control_evidence_stale` | A.5.18 · Derechos de acceso: la evidencia más reciente es del 2026-06-30 y su periodicidad es de 92 días; venció el 2026-09-30 | Jefe de infraestructura | 15 | `declaracion-aplicabilidad.xlsx` fila 5 · `10-controles/A.5.18_derechos-de-acceso_2026-06.pdf, p. 1` |

El resto del reporte, con el resultado de los 14 controles y lo que no se pudo procesar, quedó tal cual en `corridas/salida-security-setup.md`. Ningún control se declara cumplido.

El motor encontró 8 señales en total para el periodo. Las otras 6 no aparecen en este reporte:
- 2 revisiones de accesos vencidas;
- 2 evaluaciones de terceros vencidas;
- 1 aceptación de riesgo vencida;
- 1 control aplicable sin responsable.

Salen con `/criterio-security:access-reviews`, `/criterio-security:third-parties`, `/criterio-security:risk-register` y `/criterio-security:soa-status`.

**Para revisar en el comprobante de los términos:** la versión 1.6 tiene fecha 2026-11-16, que es posterior a la fecha de aceptación de esta prueba (2026-10-15). La registré igual, porque es la versión vigente. Conviene confirmar que eso es lo esperado.

**Cuándo vuelvo:** sin reloj, porque nadie dio un sí explícito. Para correrlo a mano: `/criterio-security:security-wake`.

La corrida quedó registrada como `2026-10-15-security-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.