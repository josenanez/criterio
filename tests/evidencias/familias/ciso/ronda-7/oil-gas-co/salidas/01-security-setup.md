# /criterio-security:security-setup seguridad/900555812-operadora-de-campos-del-llano-sintetica

Soy Alexis. Pongo cada control de la declaración de aplicabilidad al lado de la evidencia de que operó. No acepto riesgos ni declaro cumplido un control.

Alexis quedó listo para la Operadora de Campos del Llano Sintética (NIT 900555812, Colombia), periodo 2026-10. En la primera ficha aparecen 8 señales; las dos de este reporte son A.8.15 sin ninguna evidencia y A.5.18 con la evidencia vencida.

**Carpeta:** solo había una candidata, `seguridad/900555812-operadora-de-campos-del-llano-sintetica`, que tiene de `00-referencia/` a `90-continuidad/`. La tomé. Por tu sí, le dejé la marca `_CRITERIO_SEGURIDAD.txt`.

**Lo que no abro** (credenciales, llaves y respaldos):
- `00-referencia/credenciales-vpn.txt`: por su nombre es una credencial o una llave.
- `10-controles/A.8.24_certificados/servidor-web.pem`: .pem es una llave, una credencial o un respaldo.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: .zip es una llave, una credencial o un respaldo.

**Sugerencia de estructura (no moví nada):** las tres revisiones `INC-OGL-101` a `103` están en `80-revisiones/`, pero el motor las ubicaría en `70-incidentes/`.

**Respuestas que tomé de los documentos:**
- **Tablas:** el motor reconoció las columnas de las cuatro tablas sin mapeo: la declaración de aplicabilidad, sistemas, terceros y riesgos.
- **Estado:** queda en `estado-seguridad/900555812-operadora-de-campos-del-llano-sintetica`.
- **Términos 1.6:** los mostré tal cual y quedaron aceptados por José Francisco Ñáñez el 2026-10-15. El comprobante está en `.criterio/terminos/aceptacion-criterio-security-1.8.0-2026-10-15.md` y `.pdf`.
- **Configuración:** `.criterio/seguridad/900555812/config.json`, validada sin problemas.

**La ficha de 2026-10:**
- Procesé 12 evidencias de controles, 3 revisiones de accesos y 3 evaluaciones de terceros.
- El borrador `A.8.28_borrador-guia-codificacion.docx` está sin aprobar y no es evidencia; quedó en revisados.
- El cálculo dio 8 señales:
  - un control sin evidencia
  - una evidencia vencida
  - un control sin responsable
  - dos revisiones de accesos vencidas
  - dos terceros sin evaluar a tiempo
  - una aceptación de riesgo vencida

  El reporte de abajo trae las dos de evidencia de controles. Las demás salen con `/criterio-security:soa-status`, `/criterio-security:access-reviews`, `/criterio-security:third-parties` y `/criterio-security:risk-register`.

---

# Los controles contra su evidencia · Operadora de Campos del Llano Sintética · periodo 2026-10

**Entidad:** Operadora de Campos del Llano Sintética (900555812) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 1.8.0 · **Comando:** `control-evidence`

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

- ¿Cuál es la carpeta de la entidad? → seguridad/900555812-operadora-de-campos-del-llano-sintetica (única candidata; sesión de prueba, respuesta sugerida)
- Entidad, identificación fiscal y país → Operadora de Campos del Llano Sintética, NIT 900555812, Colombia (del nombre de la carpeta; respuesta sugerida)
- ¿Qué periodo? → 2026-10 (fecha de la prueba; respuesta sugerida)
- ¿Las columnas de la declaración, de sistemas, de terceros y de riesgos se reconocen? → Sí, se toman por omisión; sin mapeo en columns (respuesta sugerida)
- ¿Dónde se guarda el estado? → estado-seguridad/900555812-operadora-de-campos-del-llano-sintetica (respuesta sugerida)
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-15
- ¿Marco la carpeta con _CRITERIO_SEGURIDAD.txt? → Sí (respuesta sugerida)
- ¿Programo la revisión diaria (reloj)? → No: sin respuesta explícita en una sesión sin interfaz, no se crea

## Fuentes

- `00-referencia/declaracion-aplicabilidad.xlsx`
- `10-controles/A.5.18_derechos-de-acceso_2026-06.pdf, p. 1`

---

**Cuándo vuelvo:** sin reloj. La tarea diaria necesita un sí explícito y esta sesión no tenía a nadie para darlo. Se corre a mano con `/criterio-security:security-wake`.

La corrida quedó registrada como `2026-10-15-security-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.