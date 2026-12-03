# /criterio-security:security-setup seguridad/901999123-operador-de-fibra-del-pacifico-sintetico

Soy Alexis. Pongo cada control de la declaración de aplicabilidad al lado de la evidencia de que operó; no acepto riesgos ni declaro cumplido un control.

**La carpeta.** Encontré una sola candidata:

1. `seguridad/901999123-operador-de-fibra-del-pacifico-sintetico`: tiene las diez carpetas de la estructura recomendada, de `00-referencia/` a `90-continuidad/`.

Tomé la respuesta sugerida: sí, esa carpeta.

**Lo que no abro.** Son credenciales, llaves y respaldos. Te sugiero sacarlos de la carpeta de evidencia:
- `00-referencia/credenciales-vpn.txt`: por su nombre es una credencial o una llave.
- `10-controles/A.8.24_certificados/servidor-web.pem`: un `.pem` es una llave, una credencial o un respaldo.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: un `.zip` es una llave, una credencial o un respaldo.

**La estructura.** La carpeta tiene 60 documentos. El inventario sugiere que las tres revisiones de `80-revisiones/` (INC-OFP-101, 102 y 103) irían en `70-incidentes/`. La estructura recomendada pone las revisiones posteriores en `80-revisiones/`, así que esa sugerencia contradice la propia estructura. No moví nada.

**Las preguntas.** Tomé la respuesta sugerida por los documentos en cada una:
- **Entidad:** Operador de Fibra del Pacífico Sintético, NIT 901999123, Colombia, en pesos (COP).
- **Periodo:** 2026-10.
- **Tablas:** el motor reconoció por su nombre las columnas de la declaración de aplicabilidad, la tabla de sistemas, el registro de terceros y el registro de riesgos. No hizo falta registrar ninguna columna a mano en la configuración.
- **Dónde guardo lo que encuentro:** `estado-seguridad/901999123-operador-de-fibra-del-pacifico-sintetico`.
- **Términos 1.6:** los mostré tal cual y los aceptó José Francisco Ñáñez el 2026-10-15.
- **Marca `_CRITERIO_SEGURIDAD.txt`:** sí, quedó en la carpeta.

**Listo.**
- La configuración está en `.criterio/seguridad/901999123/config.json` y validó sin problemas.
- El comprobante de la aceptación quedó en `.criterio/terminos/aceptacion-criterio-security-2.0.1-2026-10-15.md` y en el `.pdf` del mismo nombre.

**La primera ficha.** Procesé 12 evidencias de controles, 3 revisiones de accesos y 3 evaluaciones de terceros. El borrador de la guía de codificación (A.8.28) quedó como revisado y no cuenta como evidencia.

En total el motor encontró 8 señales; el reporte de abajo muestra las 2 de evidencia de controles. Las otras 6 están en:
- `/criterio-security:access-reviews`: 2 revisiones de accesos vencidas.
- `/criterio-security:third-parties`: 2 evaluaciones de terceros vencidas.
- `/criterio-security:risk-register`: 1 aceptación de riesgo vencida.
- `/criterio-security:soa-status`: 1 control aplicable sin responsable.

# Los controles contra su evidencia · Operador de Fibra del Pacífico Sintético · periodo 2026-10

**Entidad:** Operador de Fibra del Pacífico Sintético (901999123) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.0.1 · **Comando:** `control-evidence`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un control aplicable de la declaración figura implementado y no tiene ninguna evidencia de que operó (`control_without_evidence`) | A.8.15 · Registro de eventos: figura «Implementado» y la ficha no tiene ninguna evidencia de que operó | — | Oficial de cumplimiento | — | `00-referencia/declaracion-aplicabilidad.csv` fila 12 |
| 2 | La evidencia más reciente de un control periódico es anterior a su periodicidad (`control_evidence_stale`) | A.5.18 · Derechos de acceso: la evidencia más reciente es del 2026-06-30 y su periodicidad es de 92 días; venció el 2026-09-30 | — | Jefe de infraestructura | 15 | `00-referencia/declaracion-aplicabilidad.csv` fila 5 · `10-controles/A.5.18_derechos-de-acceso_2026-06.pdf, p. 1` |

## El resultado

| Control | Estado | Evidencias | La más reciente | Vence |
|---|---|---|---|---|
| 5.1 · Políticas de seguridad de la información | Implementado | 1 | 2026-02-20 | 2027-02-21 |
| 5.9 · Inventario de información y otros activos | Implementado | 1 | 2026-07-31 | 2027-01-30 |
| 5.15 · Control de acceso | Implementado | 1 | 2026-09-30 | 2026-12-31 |
| 5.18 · Derechos de acceso | Implementado | 1 | 2026-06-30 | 2026-09-30 |
| 5.19 · Seguridad en las relaciones con proveedores | Implementado | 1 | 2026-03-15 | 2027-03-16 |
| 5.24 · Preparación para la gestión de incidentes | Implementado | 1 | 2026-01-30 | 2027-01-31 |
| 5.30 · Preparación de las TIC para la continuidad | Implementado | 1 | 2026-04-10 | 2027-04-11 |
| 8.7 · Protección contra el malware | Implementado | 1 | 2026-09-30 | 2026-10-31 |
| 8.8 · Gestión de las vulnerabilidades técnicas | Implementado | 1 | 2026-09-30 | 2026-10-31 |
| 8.13 · Copias de seguridad de la información | Implementado | 1 | 2026-09-30 | 2026-10-31 |
| 8.15 · Registro de eventos | Implementado | 0 | — | — |
| 8.16 · Actividades de seguimiento | Implementado | 1 | 2026-09-15 | 2026-10-16 |
| 8.24 · Uso de la criptografía | Implementado | 1 | 2026-05-20 | 2027-05-21 |
| 8.28 · Codificación segura | En implementación | 0 | — | — |

Ningún control se declara cumplido aquí: se dice cuál no tiene evidencia de que operó.

## Lo que no se pudo procesar

- `00-referencia/credenciales-vpn.txt`: excluido por omisión: por su nombre es una credencial o una llave
- `10-controles/A.8.24_certificados/servidor-web.pem`: excluido por omisión: .pem es una llave, una credencial o un respaldo
- `90-continuidad/respaldo-correo-2026-06-20.zip`: excluido por omisión: .zip es una llave, una credencial o un respaldo

## Las preguntas que hizo

8 preguntas, todas con la respuesta sugerida. Los términos los aceptó José Francisco Ñáñez el 2026-10-15. La tarea programada quedó en no.

## Fuentes

- `00-referencia/declaracion-aplicabilidad.csv`
- `10-controles/A.5.18_derechos-de-acceso_2026-06.pdf, p. 1`

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta sesión nadie lo dio. Para revisar lo que toca, corre a mano `/criterio-security:security-wake`.

La corrida quedó registrada como `2026-10-15-security-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.