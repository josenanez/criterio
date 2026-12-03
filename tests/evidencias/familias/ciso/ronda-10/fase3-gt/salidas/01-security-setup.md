# /criterio-security:security-setup seguridad/9200000002-banco-de-guatemala-sintetizado

Soy Alexis. Pongo cada control de la declaración de aplicabilidad al lado de la evidencia de que operó; no acepto riesgos ni declaro cumplido un control.

Alexis quedó instalado para Banco de Guatemala (sintetizado), periodo 2026-09. Tres controles que figuran como implementados no tienen ninguna evidencia de que operaron: A.5.19, A.5.24 y A.8.8.

**Carpeta:** 1. `seguridad/9200000002-banco-de-guatemala-sintetizado`, que tiene las diez subcarpetas, de `00-referencia/` a `90-continuidad/`. Era la única candidata, así que tomé el sí.

**Lo que encontré:** 31 documentos. No hay credenciales, llaves ni respaldos que excluir. No moví nada, pero tres archivos estarían mejor en otra carpeta:
- `50-escaneos/activos-escaneados_2026-08-15.csv` → `00-referencia/`
- `50-escaneos/activos-escaneados_2026-09-30.csv` → `00-referencia/`
- `80-revisiones/INC-2026-21_revision_2026-08-28.pdf` → `70-incidentes/`

**Respuestas tomadas, una por línea:**
- **Entidad:** Banco de Guatemala (sintetizado), 9200000002 (sintética), GT, GTQ.
- **Periodo:** 2026-09.
- **Declaración de aplicabilidad:** reconocí `control_id` como el control, `aplica` como si aplica, y `estado`, `responsable` y `periodicidad`. No hizo falta registrar columnas.
- **Tabla de sistemas:** `sistema_id` es el sistema y `frecuencia_revision_accesos` dice cada cuánto se revisan sus accesos. No hizo falta registrar columnas.
- **Registro de terceros:** `tercero_id` es el tercero, en `criticidad` cuentan como críticos los de nivel «Crítica» y «Alta», y `frecuencia_evaluacion` dice cada cuánto se evalúan. No hizo falta registrar columnas.
- **Registro de riesgos:** `40-riesgos/registro-riesgos_2026-09-30.xlsx`.
- **Estado:** `estado-seguridad/9200000002-banco-de-guatemala-sintetizado`.
- **Términos 1.6:** mostré el texto corto tal cual y quedan aceptados por José Francisco Ñáñez el 2026-10-15. Esta versión tiene fecha 2026-11-16, posterior a la fecha de la prueba.
- **Marca:** dejé `_CRITERIO_SEGURIDAD.txt` en la carpeta.

**Configuración y comprobante:**
- La configuración está en `.criterio/seguridad/9200000002-banco-de-guatemala-sintetizado/config.json` y se validó sin problemas.
- El comprobante de los términos está en `.criterio/terminos/aceptacion-criterio-security-2.1.0-2026-10-15.md` y en `.pdf`.

**Ficha 2026-09:** registré 2 evidencias de control (A.5.15 y A.8.13), 2 revisiones de accesos (SYS-GUA-01 y SYS-GUA-02) y 2 evaluaciones de terceros (PRV-GUA-01 y PRV-GUA-02), cada una con su cita.

**Otras señales del periodo:** el reporte de abajo cubre solo los controles. El cálculo del periodo dejó 8 señales en total; las otras 5 se ven con sus propios comandos:
- 1 cambio de acceso sin ejecutar y 1 revisión de accesos vencida: `/criterio-security:access-reviews`
- 2 evaluaciones de terceros vencidas: `/criterio-security:third-parties`
- 1 aceptación de riesgo vencida: `/criterio-security:risk-register`

---

# Los controles contra su evidencia · Banco de Guatemala (sintetizado) · periodo 2026-09

**Entidad:** Banco de Guatemala (sintetizado) (9200000002) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.1.0 · **Comando:** `control-evidence`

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

- ¿Qué entidad, identificación fiscal, país y moneda? → Banco de Guatemala (sintetizado), 9200000002 (sintética: la exportación no la trae), GT, GTQ
- ¿Qué periodo? → 2026-09 (el trimestre cerrado)
- ¿Dónde se guarda el estado? → estado-seguridad/9200000002-banco-de-guatemala-sintetizado
- ¿Se deja la marca _CRITERIO_SEGURIDAD.txt en la carpeta? → Sí (respuesta sugerida, sesión de prueba)
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-15

## Fuentes

- `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx`

---

**Rostrum:** este comando no tiene ningún paso ni ninguna opción de configuración para publicar en Rostrum, así que no publiqué nada.

**Cuándo vuelvo:** sin reloj. No creé ninguna tarea programada porque la sesión no tenía a nadie que diera el sí explícito. Para correrlo a mano: `/criterio-security:security-wake`.

**Corrida registrada:** `2026-10-15-security-setup-1`. Lo mostrado quedó en `estado-seguridad/9200000002-banco-de-guatemala-sintetizado/corridas/salida-security-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.