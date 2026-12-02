# /criterio-security:security-setup seguridad/45678912000155-petroleira-da-bacia-de-santos-sintetica

Soy Alexis. Pongo cada control de la declaración de aplicabilidad al lado de la evidencia de que operó; no acepto riesgos ni declaro cumplido un control.

**Carpeta:** había una sola candidata, `seguridad/45678912000155-petroleira-da-bacia-de-santos-sintetica`, que tiene de `00-referencia/` a `90-continuidad/`. Como es una prueba, la tomé sin preguntar.

**Lo que no abro.** Son credenciales, llaves y respaldos; te sugiero sacarlos de la carpeta de evidencia:
- `00-referencia/credenciales-vpn.txt`: por su nombre es una credencial o una llave.
- `10-controles/A.8.24_certificados/servidor-web.pem`: un .pem es una llave, una credencial o un respaldo.
- `90-continuidad/respaldo-correo-2026-06-20.zip`: un .zip es una llave, una credencial o un respaldo.

**Estructura:** el inventario marca como fuera de lugar `INC-PBS-101_revision.md`, `INC-PBS-102_revision.md` e `INC-PBS-103_revision.md`, de `80-revisiones/`, y sugiere `70-incidentes/`. Esa sugerencia contradice la estructura recomendada, que pone las revisiones posteriores en `80-revisiones/`. No moví nada.

**Respuestas que tomé** (sesión de prueba, respuesta sugerida):
- **Entidad:** Petroleira da Bacia de Santos (sintética), CNPJ 45678912000155, Brasil, en reales (BRL).
- **Periodo:** 2026-10.
- **Declaración de aplicabilidad:** reconocí las columnas `Control`, `Aplicable`, `Estado`, `Responsable` y `Periodicidad`. No hizo falta registrar ninguna otra.
- **Sistemas:** reconocí `sistema` y `revision_dias`.
- **Terceros:** reconocí `tercero`, `critico` y `evaluacion_dias`.
- **Registro de riesgos:** la validación de la configuración no encontró problemas de columnas.
- **Dónde guardo lo que encuentro:** `estado-seguridad/45678912000155-petroleira-da-bacia-de-santos-sintetica`.
- **Términos 1.6:** los mostré tal cual en la salida registrada. Los aceptó José Francisco Ñáñez el 2026-10-15.
- **Marca:** `_CRITERIO_SEGURIDAD.txt` quedó en la carpeta.

**Quedó listo:**
- La configuración está en `.criterio/seguridad/45678912000155/config.json` y se validó sin problemas.
- El comprobante de aceptación está en `.criterio/terminos/aceptacion-criterio-security-1.8.0-2026-10-15.md` y en su `.pdf`.

**La primera ficha:**
- Procesé `10-controles/`, `20-accesos/` y `30-terceros/`.
- No conté como evidencia `A.8.28_borrador-guia-codificacion.docx`, porque es un borrador sin aprobar.
- El cálculo también encontró señales en las revisiones de acceso, las evaluaciones de terceros, una aceptación de riesgo y un control sin responsable. Las muestran `/criterio-security:access-reviews`, `/criterio-security:third-parties`, `/criterio-security:risk-register` y `/criterio-security:soa-status`.

# Los controles contra su evidencia · Petroleira da Bacia de Santos (sintética) · periodo 2026-10

**Entidad:** Petroleira da Bacia de Santos (sintética) (45678912000155) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 1.8.0 · **Comando:** `control-evidence`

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

- ¿Es esta la carpeta de seguridad de la entidad? (única candidata) → Sí — respuesta sugerida, sesión de prueba sin interfaz
- Entidad, identificación fiscal y país → Petroleira da Bacia de Santos (sintética), CNPJ 45678912000155, BR — tomado del nombre de la carpeta; sugerida
- Periodo → 2026-10 — sugerida a partir de la fecha de la prueba
- Columnas de la declaración de aplicabilidad, sistemas, terceros y riesgos → Las reconocidas por el motor; sin mapeo en columns — sugerida
- Dónde guardar el estado → estado-seguridad/45678912000155-petroleira-da-bacia-de-santos-sintetica — sugerida
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-15
- ¿Dejo la marca _CRITERIO_SEGURIDAD.txt en la carpeta? → Sí — sugerida
- ¿Programo la revisión diaria (security-wake) los días hábiles a las 7:00? → No — sesión de prueba sin interfaz; sin reloj

## Fuentes

- `00-referencia/declaracion-aplicabilidad.csv`
- `10-controles/A.5.18_derechos-de-acceso_2026-06.pdf, p. 1`

**Cuándo vuelvo:** sin reloj; como es una prueba sin interfaz, no programé la tarea diaria. A mano se corre con `/criterio-security:security-wake`.

La corrida quedó registrada como `2026-10-15-security-setup-1`, con la salida en `estado-seguridad/45678912000155-petroleira-da-bacia-de-santos-sintetica/corridas/salida-security-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.