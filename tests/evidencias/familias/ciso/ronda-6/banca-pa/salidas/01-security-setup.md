# /criterio-security:security-setup seguridad/15566543222013-banco-del-canal-sintetico

Soy Alexis. Pongo cada control de la declaración de aplicabilidad al lado de la evidencia de que operó. No acepto riesgos ni declaro cumplido un control.

Alexis quedó listo sobre el Banco del Canal Sintético (15566543222013, Panamá), periodo 2026-10, con fecha de corte 2026-10-15. La configuración pasó la validación sin problemas.

**Carpeta:** hubo una sola candidata, `seguridad/15566543222013-banco-del-canal-sintetico`, con las diez subcarpetas de la estructura. La tomé.

**Lo que no abro:** te sugiero sacar estos tres archivos de la carpeta de evidencia.
- `00-referencia/credenciales-vpn.txt`: su nombre dice que es una credencial.
- `10-controles/A.8.24_certificados/servidor-web.pem`: es una llave o un certificado.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: es un respaldo.

**Estructura:** las tres revisiones de `80-revisiones/` (`INC-BCN-101`, `102` y `103`) irían en `70-incidentes/`. Es solo una sugerencia del inventario; no moví nada.

**Respuestas que tomé como sugeridas:**
- Entidad: Banco del Canal Sintético, Panamá, en dólares (USD); periodo 2026-10.
- Declaración de aplicabilidad, tabla de sistemas y registro de terceros: el motor reconoció todas sus columnas sin mapeo.
- Registro de riesgos: el motor lo procesó sin pedir mapeo.
- El estado se guarda en `estado-seguridad/15566543222013-banco-del-canal-sintetico`.
- Marca `_CRITERIO_SEGURIDAD.txt`: sí, quedó en la carpeta.

**Términos 1.6:** los mostré tal cual (texto completo en la salida registrada). Quedaron aceptados por José Francisco Ñáñez el 2026-10-15. El comprobante está en `.criterio/terminos/aceptacion-criterio-security-1.6.0-2026-10-15.md` y en `.pdf`. Un detalle: el motor fecha el texto de los términos el 2026-11-16, después de la fecha de esta prueba.

**Primera ficha:** registré 12 evidencias de controles, 3 revisiones de accesos y 3 evaluaciones de terceros. El archivo `A.8.28_borrador-guia-codificacion.docx` es un borrador sin aprobar, así que no cuenta como evidencia. El cálculo del periodo encontró 8 señales; el reporte de evidencia trae 2 de ellas. Las otras 6 no se muestran en este reporte: revisiones de accesos vencidas, evaluaciones de terceros vencidas, una aceptación de riesgo vencida y un control sin responsable. Las muestran sus propios comandos.

# Los controles contra su evidencia · Banco del Canal Sintético · periodo 2026-10

**Entidad:** Banco del Canal Sintético (15566543222013) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 1.6.0 · **Comando:** `control-evidence`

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

- ¿La entidad es Banco del Canal Sintético, RUC 15566543222013, Panamá, periodo 2026-10? → Sí, tomada de la carpeta y de la fecha de la prueba (sesión sin interfaz)
- ¿Las columnas de la declaración, la tabla de sistemas y el registro de terceros son las reconocidas por el motor? → Sí, se reconocieron sin mapeo (sesión sin interfaz)
- ¿Dejo la marca _CRITERIO_SEGURIDAD.txt en la carpeta? → Sí (respuesta sugerida, sesión sin interfaz)

## Fuentes

- `00-referencia/declaracion-aplicabilidad.csv`
- `10-controles/A.5.18_derechos-de-acceso_2026-06.pdf, p. 1`

---

**Cuándo vuelvo:** sin reloj. La tarea programada solo se crea con un sí explícito, y en esta sesión no había nadie para darlo. A mano se corre con `/criterio-security:security-wake`.

La salida quedó registrada como corrida `2026-10-15-security-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.