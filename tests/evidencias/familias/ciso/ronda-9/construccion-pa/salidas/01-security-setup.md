# /criterio-security:security-setup seguridad/15577890122017-constructora-del-istmo-sintetica

Soy Alexis. Pongo cada control de la declaración de aplicabilidad al lado de la evidencia de que operó; no acepto riesgos ni declaro cumplido un control.

Alexis quedó configurado para Constructora del Istmo Sintética (15577890122017), y el primer reporte encontró 8 señales. Como nadie iba a contestar, tomé de los documentos la respuesta sugerida a cada pregunta.

**Lo que respondí y dejé hecho**
- **Carpeta:** había una sola candidata, `seguridad/15577890122017-constructora-del-istmo-sintetica`. La usé.
- **Entidad:** Constructora del Istmo Sintética, identificación 15577890122017, Panamá, en USD. Periodo 2026-10.
- **Tablas:** el motor reconoció las columnas de la declaración de aplicabilidad, de los sistemas, de los terceros y del registro de riesgos. No tuve que agregar nada a `columns`.
- **Dónde guardo lo que encuentro:** en `estado-seguridad/15577890122017-constructora-del-istmo-sintetica`.
- **Configuración:** quedó en `.criterio/seguridad/15577890122017/config.json` y la validación no trajo problemas.
- **Términos:** quedaron aceptados por José Francisco Ñáñez el 2026-10-15. El comprobante está en `.criterio/terminos/aceptacion-criterio-security-2.0.1-2026-10-15.md` y `.pdf`.
  - Hay algo raro en las fechas: los términos vigentes son la versión 1.6 con fecha 2026-11-16, posterior a la fecha de la prueba.
- **Marca:** dejé `_CRITERIO_SEGURIDAD.txt` en la carpeta de la entidad.
- **Reloj:** no creé ninguna tarea programada, porque eso pide un sí explícito. Se corre a mano con `/criterio-security:security-wake`.

**Lo que no abrí:** `00-referencia/credenciales-vpn.txt`, `10-controles/A.8.24_certificados/servidor-web.pem` y `90-continuidad/respaldo-correo-2026-06-20.zip`.

**Sugerencia de estructura (no moví nada):** las tres revisiones `80-revisiones/INC-CIS-10{1,2,3}_revision.md` irían en `70-incidentes/`.

**Primera ficha (2026-10):** procesé 12 evidencias de controles, 3 revisiones de accesos y 3 evaluaciones de terceros. `A.8.28_borrador-guia-codificacion.docx` no cuenta como evidencia porque es un borrador sin aprobar.

Las 8 señales son estas:

| Tipo de señal | Cuántas |
|---|---|
| Control sin ninguna evidencia | 1 |
| Control con la evidencia vencida | 1 |
| Revisiones de accesos vencidas | 2 |
| Evaluaciones de terceros vencidas | 2 |
| Aceptación de riesgo vencida | 1 |
| Control aplicable sin responsable | 1 |

Este reporte muestra solo las dos de controles. Las demás se ven con `/criterio-security:access-reviews`, `/criterio-security:third-parties`, `/criterio-security:risk-register` y `/criterio-security:soa-status`.

---

# Los controles contra su evidencia · Constructora del Istmo Sintética · periodo 2026-10

**Entidad:** Constructora del Istmo Sintética (15577890122017) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.0.1 · **Comando:** `control-evidence`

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

- ¿La carpeta es seguridad/15577890122017-constructora-del-istmo-sintetica? → Sí (respuesta sugerida, sesión de prueba)
- ¿La entidad es Constructora del Istmo Sintética, identificación 15577890122017, Panamá, periodo 2026-10? → Sí (respuesta sugerida, sesión de prueba)
- ¿Se toman las columnas de la declaración de aplicabilidad, sistemas, terceros y riesgos como las reconoce el motor? → Sí (respuesta sugerida, sesión de prueba)
- ¿Guardo el estado en estado-seguridad/15577890122017-constructora-del-istmo-sintetica? → Sí (respuesta sugerida, sesión de prueba)
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez
- ¿Dejo la marca _CRITERIO_SEGURIDAD.txt en la carpeta? → Sí (respuesta sugerida, sesión de prueba)

## Fuentes

- `00-referencia/declaracion-aplicabilidad.xlsx`
- `10-controles/A.5.18_derechos-de-acceso_2026-06.pdf, p. 1`

---

**Cuándo vuelvo:** sin reloj. La corrida quedó registrada como `2026-10-15-security-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.