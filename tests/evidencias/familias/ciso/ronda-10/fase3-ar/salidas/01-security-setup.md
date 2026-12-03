# /criterio-security:security-setup seguridad/9100000001-banco-de-argentina-sintetizado

Soy Alexis. Pongo cada control de la declaración de aplicabilidad al lado de la evidencia de que operó; no acepto riesgos ni declaro cumplido un control.

**Carpeta.** Encontré una sola: `seguridad/9100000001-banco-de-argentina-sintetizado`, que tiene de `00-referencia/` a `90-continuidad/`. Trabajé sobre esa.

**Lo que no abro.** En esta carpeta el motor no excluyó nada. No hay credenciales, llaves ni respaldos.

**Inventario.** Hay 31 documentos y todos son nuevos. No moví nada, pero tres archivos parecen estar en otra carpeta de la que les corresponde:
- `50-escaneos/activos-escaneados_2026-08-15.csv` y `50-escaneos/activos-escaneados_2026-09-30.csv` irían en `00-referencia/`.
- `80-revisiones/INC-2026-11_revision_2026-08-28.pdf` iría en `70-incidentes/`.

**Respuestas que tomé:**
- **Entidad:** Banco de Argentina (sintetizado), identificación fiscal 9100000001 (sintética), GT, en ARS.
- **Periodo:** 2026-09, con fecha de corte 2026-10-15.
- **Declaración de aplicabilidad:** el motor reconoció sin ayuda el control, el nombre, si aplica, el estado, el responsable y la periodicidad. Por eso `columns.soa` quedó vacío.
- **Tablas:** la de sistemas, el registro de terceros y el de riesgos también se reconocieron sin ayuda. Todo se pudo procesar.
- **Estado:** queda en `estado-seguridad/9100000001-banco-de-argentina-sintetizado`.
- **Rostrum:** pediste publicar, pero la configuración de Alexis no tiene esa opción. En el motor solo existe `vulnerability.publish`, que es de Guillermo, así que no la agregué.
- **Marca de la carpeta:** tomé el sí sugerido y quedó `_CRITERIO_SEGURIDAD.txt`.

**Términos (versión 1.6):**
> Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal

Quedaron aceptados por José Francisco Ñáñez. El comprobante está en `.criterio/terminos/aceptacion-criterio-security-2.2.0-2026-10-15.md` y en el `.pdf` del mismo nombre.

**Configuración:** quedó en `.criterio/seguridad/9100000001/config.json`. El motor la validó y no encontró problemas.

**Primera ficha (2026-09).** Procesé:
- 2 evidencias de `10-controles/`: A.5.15 y A.8.13.
- 2 revisiones de `20-accesos/`: SYS-ARG-01 y SYS-ARG-02.
- 2 evaluaciones de `30-terceros/`: PRV-ARG-01 y PRV-ARG-02.

El motor encontró 8 señales. Este reporte trae solo las 3 de controles sin evidencia. Las otras 5 salen con sus propios comandos: 1 revisión de accesos vencida, 1 cambio de acceso sin ejecutar, 2 terceros con la evaluación vencida y 1 aceptación de riesgo vencida.

---

# Los controles contra su evidencia · Banco de Argentina (sintetizado) · periodo 2026-09

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.2.0 · **Comando:** `control-evidence`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un control aplicable de la declaración figura implementado y no tiene ninguna evidencia de que operó (`control_without_evidence`) | A.5.19 · Seguridad de la información en relaciones con proveedores: figura «Implementado» y la ficha no tiene ninguna evidencia de que operó | — | Riesgo Terceros | — | `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx` fila 3 |
| 2 | Un control aplicable de la declaración figura implementado y no tiene ninguna evidencia de que operó (`control_without_evidence`) | A.5.24 · Planificación y preparación de gestión de incidentes: figura «Implementado» y la ficha no tiene ninguna evidencia de que operó | — | CSIRT Interno | — | `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx` fila 6 |
| 3 | Un control aplicable de la declaración figura implementado y no tiene ninguna evidencia de que operó (`control_without_evidence`) | A.8.8 · Gestión de vulnerabilidades técnicas: figura «Implementado» y la ficha no tiene ninguna evidencia de que operó | — | Infraestructura TI | — | `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx` fila 4 |

## El resultado

| Control | Estado | Evidencias | La más reciente | Vence |
|---|---|---|---|---|
| 5.15 · Control de acceso | Implementado | 1 | 2026-09-30 | 2026-12-31 |
| 5.19 · Seguridad de la información en relaciones con proveedores | Implementado | 0 | — | — |
| 8.8 · Gestión de vulnerabilidades técnicas | Implementado | 0 | — | — |
| 8.13 · Respaldo de la información | Implementado | 1 | 2026-09-30 | 2026-10-31 |
| 5.24 · Planificación y preparación de gestión de incidentes | Implementado | 0 | — | — |

Ningún control se declara cumplido aquí: se dice cuál no tiene evidencia de que operó.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la entidad, su identificación fiscal, país y moneda? → Banco de Argentina (sintetizado), 9100000001 (sintética: la exportación no la trae), GT, ARS
- ¿Qué periodo se revisa? → 2026-09 (el trimestre cerrado)
- ¿Dónde se guarda el estado? → estado-seguridad/9100000001-banco-de-argentina-sintetizado
- ¿Se marca la carpeta con _CRITERIO_SEGURIDAD.txt? → Sí (respuesta sugerida, sesión de prueba)

## Fuentes

- `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx`

---

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta prueba no lo hubo. Para correrlo a mano: `/criterio-security:security-wake`.

La corrida quedó registrada como `2026-10-15-security-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.