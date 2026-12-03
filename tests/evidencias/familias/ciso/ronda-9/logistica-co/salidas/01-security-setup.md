# /criterio-security:security-setup seguridad/901999456-operador-logistico-del-caribe-sintetico

Soy Alexis. Pongo cada control de la declaración de aplicabilidad al lado de la evidencia de que operó; no acepto riesgos ni declaro cumplido un control.

Alexis quedó configurado para el Operador Logístico del Caribe Sintético (NIT 901999456, Colombia), periodo 2026-10, con fecha de corte 2026-10-15. Como nadie podía responder, tomé en cada pregunta la respuesta sugerida a partir de los documentos.

**La carpeta.** Había una sola candidata: `seguridad/901999456-operador-logistico-del-caribe-sintetico`, con las diez carpetas de la estructura.

**Lo que no abro.** Te sugiero sacar estos tres archivos de la carpeta de evidencia:
- `00-referencia/credenciales-vpn.txt`: por su nombre es una credencial.
- `10-controles/A.8.24_certificados/servidor-web.pem`: es una llave o certificado.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: es un respaldo.

**Una sugerencia de orden.** Las revisiones posteriores de INC-OLC-101, 102 y 103 están en `80-revisiones/`, y el motor dice que irían en `70-incidentes/`. No moví nada.

**Respuestas tomadas:**
- **Tablas:** la declaración de aplicabilidad, la tabla de sistemas, el registro de terceros y el de riesgos tienen columnas que el motor reconoce por su nombre. No hizo falta mapear ninguna.
- **Estado:** queda en `estado-seguridad/901999456-operador-logistico-del-caribe-sintetico`.
- **Marca:** dejé `_CRITERIO_SEGURIDAD.txt` en la carpeta de la entidad.
- **Términos (versión 1.6):** los aceptó José Francisco Ñáñez el 2026-10-15. Dicen, tal cual:

  > Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

**Dónde quedó:**
- **Configuración:** `.criterio/seguridad/901999456/config.json`
- **Comprobante de los términos:** `.criterio/terminos/aceptacion-criterio-security-2.0.1-2026-10-15.md` y `.pdf`

**La primera ficha.** Procesé `10-controles/`, `20-accesos/` y `30-terceros/` y los llevé a la ficha del periodo. El borrador `A.8.28_borrador-guia-codificacion.docx` no cuenta como evidencia porque no está aprobado. El motor encontró además señales de revisiones de accesos, evaluaciones de terceros, aceptaciones de riesgo y responsables de la declaración. Las muestran `/criterio-security:access-reviews`, `/criterio-security:third-parties`, `/criterio-security:risk-register` y `/criterio-security:soa-status`.

# Los controles contra su evidencia · Operador Logístico del Caribe Sintético · periodo 2026-10

**Entidad:** Operador Logístico del Caribe Sintético (901999456) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.0.1 · **Comando:** `control-evidence`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un control aplicable de la declaración figura implementado y no tiene ninguna evidencia de que operó (`control_without_evidence`) | A.8.15 · Registro de eventos: figura «Implementado» y la ficha no tiene ninguna evidencia de que operó | — | Oficial de cumplimiento | — | `00-referencia/declaracion-aplicabilidad.xlsx` fila 12 |
| 2 | La evidencia más reciente de un control periódico es anterior a su periodicidad (`control_evidence_stale`) | A.5.18 · Derechos de acceso: la evidencia más reciente es del 2026-06-30 y su periodicidad es de 92 días; venció el 2026-09-30 | — | Jefe de infraestructura | 15 | `00-referencia/declaracion-aplicabilidad.xlsx` fila 5 · `10-controles/A.5.18_derechos-de-acceso_2026-06.pdf, p. 1` |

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

- ¿Es esta la carpeta de seguridad de la entidad? → Sí: seguridad/901999456-operador-logistico-del-caribe-sintetico (única candidata, respuesta sugerida en sesión de prueba sin interfaz)
- ¿Entidad, identificación fiscal y país? → Operador Logístico del Caribe Sintético, NIT 901999456, Colombia (tomado del nombre de la carpeta; respuesta sugerida)
- ¿Periodo? → 2026-10 (respuesta sugerida a partir de la fecha de la prueba)
- ¿Columnas de la tabla de sistemas, del registro de terceros y del registro de riesgos? → Las reconocidas por su nombre: sistema, revision_dias; tercero, critico, evaluacion_dias; riesgo, decision, aceptado_por, revision. Sin mapeo en columns (respuesta sugerida)
- ¿Dónde se guarda lo que se encuentra? → estado-seguridad/901999456-operador-logistico-del-caribe-sintetico (respuesta sugerida)
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-15
- ¿Dejo la marca _CRITERIO_SEGURIDAD.txt en la carpeta? → Sí (respuesta sugerida)

## Fuentes

- `00-referencia/declaracion-aplicabilidad.xlsx`
- `10-controles/A.5.18_derechos-de-acceso_2026-06.pdf, p. 1`

---

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta sesión no había nadie para darlo. Se corre a mano con `/criterio-security:security-wake`.

La corrida quedó registrada como `2026-10-15-security-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.