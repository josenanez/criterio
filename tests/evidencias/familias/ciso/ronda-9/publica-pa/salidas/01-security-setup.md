# /criterio-security:security-setup seguridad/15578901222021-autoridad-de-catastro-del-istmo-sintetica

Soy Alexis. Pongo cada control de la declaración de aplicabilidad al lado de la evidencia de que operó; no acepto riesgos ni declaro cumplido un control.

**La carpeta.** Encontré una sola candidata:

1. `seguridad/15578901222021-autoridad-de-catastro-del-istmo-sintetica`: tiene 00-referencia/, 10-controles/, 20-accesos/, 30-terceros/, 40-riesgos/, 50-escaneos/, 60-remediacion/, 70-incidentes/, 80-revisiones/ y 90-continuidad/.

¿Es esta? → Sí (respuesta sugerida; sesión de prueba sin interfaz).

**Lo que no abro**, porque son credenciales, llaves y respaldos. Te sugiero sacarlos de la carpeta de evidencia:

- `00-referencia/credenciales-vpn.txt`: por su nombre es una credencial o una llave.
- `10-controles/A.8.24_certificados/servidor-web.pem`: los .pem son llaves, credenciales o respaldos.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: los .zip son llaves, credenciales o respaldos.

**Sugerencia de estructura** (no muevo nada): según el inventario, `80-revisiones/INC-CAT-101_revision.md`, `INC-CAT-102_revision.md` e `INC-CAT-103_revision.md` irían en `70-incidentes/`. Son de Amparo, no de Alexis.

**Las preguntas, con la respuesta tomada de los documentos:**

- **Entidad:** Autoridad de Catastro del Istmo (sintética), identificación fiscal 15578901222021, Panamá (PA). → Sí.
- **Periodo:** 2026-10. → Sí.
- **Declaración de aplicabilidad:** `00-referencia/declaracion-aplicabilidad.csv`. Reconocí cinco columnas: `Control` (el control), `Aplicable` (si aplica), `Estado`, `Responsable` y `Periodicidad`. También trae `Nombre` y `Justificación`. No hubo que registrar nada en `columns.soa`. → Sí.
- **Sistemas:** `00-referencia/sistemas.csv`. Trae `sistema` y `revision_dias` (cada cuántos días se revisan sus accesos), más `criticidad` y `responsable`. → Sí.
- **Terceros:** `00-referencia/terceros.csv`. Trae `tercero`, `critico` y `evaluacion_dias`, más `servicio`. → Sí.
- **Riesgos:** `40-riesgos/registro-riesgos.xlsx`, que lo procesa el motor. → Sí.
- **Dónde guardo lo que encuentro:** `estado-seguridad/15578901222021-autoridad-de-catastro-del-istmo-sintetica`. → Sí.
- **Términos (versión 1.6):**

  > Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

  → Sí, José Francisco Ñáñez, 2026-10-15.
- **¿Dejo `_CRITERIO_SEGURIDAD.txt` en la carpeta para reconocerla a primera vista?** → Sí.

**Listo.**
- La configuración quedó en `.criterio/seguridad/15578901222021/config.json` y la validación no encontró problemas.
- El comprobante de la aceptación de los términos quedó en `.criterio/terminos/aceptacion-criterio-security-2.0.1-2026-10-15.md` y en el `.pdf` del mismo nombre.
- La marca quedó en la carpeta de la entidad.

**La primera ficha.** Procesé 10-controles/, 20-accesos/ y 30-terceros/.
- El borrador `10-controles/A.8.28_borrador-guia-codificacion.docx` no cuenta como evidencia porque dice «BORRADOR · sin aprobar».
- En la declaración, A.8.24 (Uso de la criptografía) figura como aplicable y no tiene responsable.
- Las revisiones de accesos, los terceros y los riesgos tienen sus propios comandos: `/criterio-security:access-reviews`, `/criterio-security:third-parties` y `/criterio-security:risk-register`.

# Los controles contra su evidencia · Autoridad de Catastro del Istmo (sintética) · periodo 2026-10

**Entidad:** Autoridad de Catastro del Istmo (sintética) (15578901222021) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.0.1 · **Comando:** `control-evidence`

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

- ¿La carpeta de la entidad es seguridad/15578901222021-autoridad-de-catastro-del-istmo-sintetica (única candidata)? → Sí (respuesta sugerida; sesión de prueba sin interfaz)
- ¿La entidad es Autoridad de Catastro del Istmo (sintética), identificación fiscal 15578901222021, Panamá? → Sí (respuesta sugerida a partir del nombre de la carpeta; sesión de prueba sin interfaz)
- ¿El periodo es 2026-10? → Sí (respuesta sugerida a partir de la fecha de la prueba; sesión de prueba sin interfaz)
- ¿La declaración de aplicabilidad es 00-referencia/declaracion-aplicabilidad.csv con las columnas Control, Aplicable, Estado, Responsable y Periodicidad? → Sí (columnas reconocidas por su nombre; nada en columns.soa)
- ¿La tabla de sistemas es 00-referencia/sistemas.csv, con revision_dias como cada cuántos días se revisan los accesos? → Sí (columnas reconocidas por su nombre; nada en columns.systems)
- ¿El registro de terceros es 00-referencia/terceros.csv, con critico y evaluacion_dias? → Sí (columnas reconocidas por su nombre; nada en columns.third_parties)
- ¿El registro de riesgos es 40-riesgos/registro-riesgos.xlsx? → Sí (lo procesa el motor; nada en columns.risks)
- ¿Guardo lo que encuentro en estado-seguridad/15578901222021-autoridad-de-catastro-del-istmo-sintetica? → Sí (respuesta sugerida; sesión de prueba sin interfaz)
- ¿Acepta los términos 1.6 de Criterio? → Sí, José Francisco Ñáñez, 2026-10-15
- ¿Dejo la marca _CRITERIO_SEGURIDAD.txt en la carpeta? → Sí (respuesta sugerida; sesión de prueba sin interfaz)

## Fuentes

- `00-referencia/declaracion-aplicabilidad.csv`
- `10-controles/A.5.18_derechos-de-acceso_2026-06.pdf, p. 1`

**El reloj.** ¿Quieres que Alexis revise solo lo que toca cada día? Te propongo una tarea programada los días hábiles a las 7:00: decide según su frecuencia si le toca algo y, si no, se calla. Solo procesa y escribe en el estado de Criterio; no envía nada. → Como esta sesión de prueba no tiene un sí explícito, no la creo. A mano se corre con `/criterio-security:security-wake`.

**Cuándo vuelvo:** sin reloj.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.