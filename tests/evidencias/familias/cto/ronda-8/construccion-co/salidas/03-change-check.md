# /criterio-changes:change-check 

Los documentos de la carpeta son de octubre de 2026. Por eso el reporte útil es el de 2026-10. El de 2026-11 solo vio los despliegues y no leyó la exportación de cambios. Este es el reporte de 2026-10, tal cual lo escribió el motor.

# Cada cambio con su aprobación · Constructora del Valle de Aburrá Sintética · periodo 2026-10

**Entidad:** Constructora del Valle de Aburrá Sintética (901888345) · **Fecha de corte:** 2026-11-25 · **Agente:** Fausto, versión 0.8.0 · **Comando:** `change-check`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Cambio normal implementado sin aprobación, o antes de ella | CHG-220 · Regla del cortafuegos de la red interna: implementado el 2026-10-16 y aprobado por el comité el 2026-10-22, después | 6 | `cambios_2026-10.xlsx` fila 8 |
| 2 | Cambio normal implementado sin aprobación, o antes de ella | CHG-210 · Migración del servidor de archivos: implementado el 2026-10-06 sin aprobación en las actas | — | `cambios_2026-10.xlsx` fila 7 |
| 3 | Despliegue sin cambio registrado | D-510 · Motor de reglas: desplegado el 2026-10-14 sin un cambio que lo autorice | — | `despliegues_2026-10.xlsx` fila 5 |
| 4 | Despliegue sin cambio registrado | D-520 · Servicio de notificaciones: desplegado el 2026-10-23 con el cambio CHG-999, que no está en la exportación | — | `despliegues_2026-10.xlsx` fila 6 |
| 5 | Cambio de emergencia sin revisión en el plazo | CHG-310 · Reinicio de emergencia del clúster de base de datos: implementado el 2026-10-03. La política da 5 días y no hay revisión en las actas. | 48 | `cambios_2026-10.xlsx` fila 9 |
| 6 | Cambio de emergencia sin revisión en el plazo | CHG-320 · Parche de emergencia del servidor de aplicaciones: implementado el 2026-10-09 y revisado el 2026-10-22, tarde | 42 | `cambios_2026-10.xlsx` fila 10 |
| 7 | Cambio fallido o revertido sin revisión | CHG-410 · Sistema de nómina: «Revertido» el 2026-10-07, sin revisión en las actas | — | `cambios_2026-10.xlsx` fila 11 |
| 8 | Cambio fallido o revertido sin revisión | CHG-420 · App móvil: «Fallido» el 2026-10-13, sin revisión en las actas | — | `cambios_2026-10.xlsx` fila 12 |

## El resultado

Días de la política para revisar un cambio de emergencia: 5.

| Cambio | Tipo | Implementado | Resultado | Aprobado | Revisado |
|---|---|---|---|---|---|
| CHG-100 | Normal | 2026-10-05 | Exitoso | 2026-10-01 | — |
| CHG-101 | Estándar | 2026-10-20 | Exitoso | — | — |
| CHG-102 | Emergencia | 2026-10-10 | Exitoso | — | 2026-10-15 |
| CHG-103 | Normal | 2026-10-08 | Exitoso | 2026-10-08 | — |
| CHG-104 | Normal | 2026-10-12 | Revertido | 2026-10-08 | 2026-10-15 |
| CHG-210 | Normal | 2026-10-06 | Exitoso | — | — |
| CHG-220 | Normal | 2026-10-16 | Exitoso | 2026-10-22 | — |
| CHG-310 | Emergencia | 2026-10-03 | Exitoso | — | — |
| CHG-320 | Emergencia | 2026-10-09 | Exitoso | — | 2026-10-22 |
| CHG-410 | Normal | 2026-10-07 | Revertido | 2026-10-01 | — |
| CHG-420 | Normal | 2026-10-13 | Fallido | 2026-10-08 | — |

| Despliegue | Fecha | Sistema | Cambio | En la exportación |
|---|---|---|---|---|
| D-100 | 2026-10-05 | Portal | CHG-100 | sí |
| D-101 | 2026-10-08 | Portal | CHG-103 | sí |
| D-510 | 2026-10-14 | Motor de reglas | — | no |
| D-520 | 2026-10-23 | Servicio de notificaciones | CHG-999 | no |

Si un cambio se aprueba lo decide el comité de cambios: aquí se dice cuál llegó a producción sin su aprobación o sin su revisión.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-cambios/cambios_2026-10.xlsx`
- `10-cambios/despliegues_2026-10.xlsx`
- Fuentes técnicas: F-01 (`families/criterio-cto/FUENTES.es.md`)

---

**Corrida registrada:** `2026-11-25-change-check-1`, con 12 hallazgos. La salida completa está en `estado-tecnologia/901888345-constructora-del-valle-de-aburra-sintetica/corridas/salida-change-check.md`.

Hay dos cosas que revisar:
- **Términos:** salieron vigentes sin pedir aceptación nueva, así que no registré ninguna con el nombre de José Francisco Ñáñez. Los términos son la versión 1.6 y la aceptación registrada es de la versión 0.8.0.
- **Hallazgos:** el reporte trae 8 señales y la corrida registró 12 hallazgos. No sé a qué se debe la diferencia. El motor no la explica, y puede deberse a que cuenta también los del reporte de 2026-11.