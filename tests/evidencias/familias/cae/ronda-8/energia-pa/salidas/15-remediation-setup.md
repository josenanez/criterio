# /criterio-remediation:remediation-setup auditoria/155756789-2-2016-generadora-hidroelectrica-de-chiriqui-sintetica

Configuré Remedios para Generadora Hidroeléctrica de Chiriquí Sintética (RUC 155756789-2-2016) y corrí el primer reporte con fecha de corte 2026-11-24.

- **Respuestas:** las tomé de `00-referencia/metodologia-de-auditoria.pdf` y de la configuración que ya habían dejado Prudencia y Justo.
  - **Entidad:** Panamá, en USD.
  - **Periodo:** 2026-11.
  - **Reprogramaciones:** se permiten 2, según la sección «Seguimiento» de la metodología.
  - **Rostrum:** no se publica nada.
  - **Estado:** se guarda en `estado-auditoria/155756789-2-2016-generadora-hidroelectrica-de-chiriqui-sintetica`.
  - **Marca:** la carpeta ya estaba marcada, así que no la volví a marcar.
- **Configuración:** quedó en `.criterio/seguimiento/155756789-2-2016/config.json`.
- **Términos (v1.6):** registré la aceptación a nombre de José Francisco Ñáñez con fecha 2026-11-24. El comprobante está en `.criterio/terminos/aceptacion-criterio-remediation-1.5.0-2026-11-24.md` y `.pdf`.
- **Ficha de 2026-11:** procesé `30-seguimiento/` y lo crucé contra el registro de hallazgos. En la ficha anoté la evidencia de H-20 y los dos hallazgos del informe del auditor externo, RF-01 y RF-02. El motor encontró 7 señales en total; este reporte muestra las 3 que tocan a los planes de acción. Las otras 4 son de cierres y riesgos aceptados.

# Los planes contra su fecha · Generadora Hidroeléctrica de Chiriquí Sintética · periodo 2026-11

**Entidad:** Generadora Hidroeléctrica de Chiriquí Sintética (155756789-2-2016) · **Fecha de corte:** 2026-11-24 · **Procesado:** 2026-11-24 · **Agente:** Remedios, versión 1.5.0 · **Comando:** `action-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un plan de acción pasó su fecha sin la evidencia de su implementación ni la explicación documentada del atraso (norma 15.2) (`action_plan_overdue`) | H-03 · Cuentas privilegiadas sin revisión trimestral: venció el 2026-09-30 sin la evidencia de su implementación ni la explicación documentada del atraso (norma 15.2) | — | Gerencia de tecnología | 55 | `30-seguimiento/registro_hallazgos.xlsx` fila 5 |
| 2 | Un hallazgo comunicado no tiene plan de acción, responsable o fecha (norma 15.1) (`action_plan_missing`) | H-02 · Materiales con más de tres años sin rotación ni revisión: comunicado el 2026-04-30 y sin responsable (norma 15.1) | — | — | — | `30-seguimiento/registro_hallazgos.xlsx` fila 4 |
| 3 | La fecha de un plan se corrió más veces de las que permite la metodología (`due_date_extended_repeatedly`) | H-03 · Cuentas privilegiadas sin revisión trimestral: su fecha se corrió 3 veces y la metodología permite 2 | — | Gerencia de tecnología | — | `30-seguimiento/registro_hallazgos.xlsx` fila 5 |

## El resultado

**Reprogramaciones que permite la metodología:** 2.

| Hallazgo | Trabajo | Prioridad | Responsable | Fecha | Reprogramaciones | Evidencias |
|---|---|---|---|---|---|---|
| H-01 | TR-01 | Alta | Gerencia de la central | 2026-12-31 | 0 | 0 |
| H-02 | TR-01 | Media | — | 2026-12-15 | 0 | 0 |
| H-03 | TR-02 | Media | Gerencia de tecnología | 2026-09-30 | 3 | 0 |
| RF-01 | — | Media | Gestión humana | 2026-12-31 | 0 | 0 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-seguimiento/registro_hallazgos.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cae/FUENTES.es.md)

---

**Reloj:** no creé la tarea programada diaria, porque necesita un sí explícito y en esta prueba no lo hubo. Se corre a mano con `/criterio-remediation:remediation-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-11-24-remediation-setup-1`, con la salida en `estado-auditoria/155756789-2-2016-generadora-hidroelectrica-de-chiriqui-sintetica/corridas/salida-remediation-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.