# /criterio-changes:change-check 

La tabla de cambios del reporte salió vacía. No se cruzó ningún cambio contra su aprobación o su revisión; solo se cruzaron los despliegues. Con esta salida no puedo decir si algún cambio llegó a producción sin su aprobación.

Los términos estaban vigentes (versión 1.6, aceptada en la 0.7.0), así que no hizo falta registrar la aceptación.

# Cada cambio con su aprobación · Comercializadora de Energía del Caribe Sintética · periodo 2026-11

**Entidad:** Comercializadora de Energía del Caribe Sintética (900555698) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Fausto, versión 0.7.0 · **Comando:** `change-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un despliegue en producción no corresponde a ningún cambio registrado (`deployment_without_change`) | D-510 · Motor de reglas: desplegado en producción el 2026-10-14 sin un cambio que lo autorice | — | — | — | `10-cambios/despliegues_2026-10.xlsx` fila 5 |
| 2 | Un despliegue en producción no corresponde a ningún cambio registrado (`deployment_without_change`) | D-520 · Servicio de notificaciones: desplegado en producción el 2026-10-23 con el cambio CHG-999, que no está en la exportación de cambios | — | — | — | `10-cambios/despliegues_2026-10.xlsx` fila 6 |

## El resultado

**Días de la política para revisar un cambio de emergencia:** 5.

| Cambio | Tipo | Implementado | Resultado | Aprobado | Revisado |
|---|---|---|---|---|---|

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

- `10-cambios/despliegues_2026-10.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cto/FUENTES.es.md)

---

La corrida quedó registrada como `2026-11-25-change-check-1`. El motor la contó con 12 hallazgos, mientras que el reporte muestra 2 señales. No sé a qué se debe la diferencia, porque la salida del motor no la explica.

El reporte está en `estado-tecnologia/900555698-comercializadora-de-energia-del-caribe-sintetica/cambios/2026-11/reporte-change-check.md`. Lo que mostré a la persona está en `corridas/salida-change-check.md`, en esa misma carpeta, y lleva el párrafo inicial de esta respuesta antes del reporte.