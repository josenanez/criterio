# /criterio-security:security-setup seguridad/9500000005-banco-de-honduras-sintetizado

Alexis quedó listo para Banco de Honduras (sintetizado), periodo 2026-09. En la carpeta no había credenciales, llaves ni respaldos, así que no excluí nada. El motor reconoció las cuatro tablas (declaración de aplicabilidad, sistemas, terceros y riesgos) sin tener que indicarle las columnas.

- **Configuración:** está en `.criterio/seguridad/9500000005/config.json`.
- **Términos:** quedaron aceptados a nombre de José Francisco Ñáñez el 2026-10-15. El comprobante está en `.criterio/terminos/aceptacion-criterio-security-2.1.0-2026-10-15.md` y `.pdf`.
- **Marca de la carpeta:** no la dejé, porque la prueba no lo autorizó.
- **Ficha 2026-09:** procesé 2 evidencias de control (A.5.15 y A.8.13), 2 revisiones de accesos (SYS-HON-01 y SYS-HON-02) y 2 evaluaciones de terceros (PRV-HON-01 y PRV-HON-02).

Este reporte solo cubre la evidencia de los controles. El motor también encontró señales en accesos, terceros y riesgos: una revocación sin hacer (USR-202 en SYS-HON-02), SYS-HON-03 sin ninguna revisión de accesos, la evaluación de PRV-HON-02 vencida, PRV-HON-03 sin ninguna evaluación y la aceptación del riesgo RSK-SEG-51 vencida. Esas se ven con `/criterio-security:access-reviews`, `/criterio-security:third-parties` y `/criterio-security:risk-register`.

# Los controles contra su evidencia · Banco de Honduras (sintetizado) · periodo 2026-09

**Entidad:** Banco de Honduras (sintetizado) (9500000005) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.1.0 · **Comando:** `control-evidence`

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

- ¿Cuál es la entidad, su identificación fiscal y su país? → Banco de Honduras (sintetizado), 9500000005 (sintética: la exportación no la trae), HN, HNL
- ¿Qué periodo se procesa? → 2026-09 (el trimestre cerrado)
- ¿Dónde se guarda el estado? → estado-seguridad/9500000005-banco-de-honduras-sintetizado
- ¿Acepta los términos? → Sí, José Francisco Ñáñez
- ¿Dejo la marca _CRITERIO_SEGURIDAD.txt en la carpeta? → No (sin respuesta de la persona; respuesta sugerida)

## Fuentes

- `00-referencia/declaracion-aplicabilidad_2026-09-30.xlsx`

---

No creé la tarea programada diaria, porque en esta sesión de prueba nadie respondió. Para correrlo a mano: `/criterio-security:security-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-10-15-security-setup-1`, con 8 hallazgos. Lo que se mostró quedó guardado en `estado-seguridad/9500000005-banco-de-honduras-sintetizado/corridas/salida-security-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.