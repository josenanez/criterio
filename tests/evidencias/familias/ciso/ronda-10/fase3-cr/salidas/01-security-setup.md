# /criterio-security:security-setup seguridad/9300000003-banco-de-costa-rica-sintetizado

Alexis quedó configurado para el Banco de Costa Rica (sintetizado), y el primer reporte encontró 3 controles marcados como «Implementado» que no tienen ninguna evidencia de que operaron.

- **Configuración:** está en `.criterio/seguridad/9300000003/config.json`. El motor la validó sin problemas y reconoció las columnas de todas las tablas, así que no quedó nada sin procesar.
- **Excluidos:** no hubo ninguno; en la carpeta no hay credenciales, llaves ni respaldos.
- **Archivos fuera de lugar** (es solo una sugerencia, no moví nada): `50-escaneos/activos-escaneados_*.csv` iría en `00-referencia/`, y `80-revisiones/INC-2026-31_revision_2026-08-28.pdf` en `70-incidentes/`.
- **Términos 1.6:** la aceptación quedó registrada a nombre de José Francisco Ñáñez con fecha 2026-10-15. El comprobante está en `.criterio/terminos/aceptacion-criterio-security-2.1.0-2026-10-15.md` y `.pdf`. Dejé la marca `_CRITERIO_SEGURIDAD.txt` en la carpeta, tomando el sí como respuesta propuesta.
- **Rostrum:** la configuración no tiene un campo para publicar en Rostrum, así que no lo agregué.
- **Ficha 2026-09:** tiene 2 evidencias de controles (A.5.15 y A.8.13), 2 revisiones de accesos (SYS-COS-01 y SYS-COS-02) y 2 evaluaciones de terceros (PRV-COS-01 y PRV-COS-02), cada una con su cita.
- **Señales:** el cálculo dio 8. Además de los 3 controles sin evidencia hay 2 evaluaciones de terceros vencidas, 1 revisión de accesos vencida, 1 revocación de acceso decidida sin fecha de ejecución y 1 aceptación de riesgo vencida. Este reporte solo cubre los controles; las otras señales salen en sus propios comandos.

Este es el reporte de controles tal como lo escribió el motor:

---

# Los controles contra su evidencia · Banco de Costa Rica (sintetizado) · periodo 2026-09

**Entidad:** Banco de Costa Rica (sintetizado) (9300000003) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.1.0 · **Comando:** `control-evidence`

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

- ¿Cuál es la entidad, su identificación fiscal, país y moneda? → Banco de Costa Rica (sintetizado), 9300000003 (sintética: la exportación no la trae), CR, CRC
- ¿Cuál es el periodo? → 2026-09 (el trimestre cerrado)
- ¿Dónde se guarda el estado? → estado-seguridad/9300000003-banco-de-costa-rica-sintetizado
- ¿Se acepta los términos 1.6? → Sí, José Francisco Ñáñez
- ¿Se deja la marca _CRITERIO_SEGURIDAD.txt en la carpeta? → Sí (respuesta propuesta)

## Fuentes

- `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx`

---

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta prueba nadie lo dio; para correrlo a mano: `/criterio-security:security-wake`.

La corrida quedó registrada como `2026-10-15-security-setup-1`, con 8 hallazgos.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.