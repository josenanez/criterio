# /criterio-changes:change-check 

Los términos (versión 1.6) estaban vigentes. El reporte salió con dos despliegues en producción que no tienen un cambio que los autorice, y la tabla de cambios salió vacía. Mientras no se cargue la exportación de cambios, el reporte no puede decir qué cambios llegaron sin aprobación o sin revisión.

# Cada cambio con su aprobación · Petroleira do Espírito Santo Sintética · periodo 2026-11

**Entidad:** Petroleira do Espírito Santo Sintética (61234567000188) · **Fecha de corte:** 2026-11-25 · **Agente:** Fausto 0.7.0 · **Comando:** `change-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Despliegue en producción sin cambio registrado (`deployment_without_change`) | D-510 · Motor de regras: desplegado el 2026-10-14 sin un cambio que lo autorice | `10-cambios/implantacoes_2026-10.xlsx` fila 5 |
| 2 | Despliegue en producción sin cambio registrado (`deployment_without_change`) | D-520 · Serviço de notificações: desplegado el 2026-10-23 con el cambio CHG-999, que no está en la exportación de cambios | `10-cambios/implantacoes_2026-10.xlsx` fila 6 |

## El resultado

**Días de la política para revisar un cambio de emergencia:** 5.

| Despliegue | Fecha | Sistema | Cambio | En la exportación |
|---|---|---|---|---|
| D-100 | 2026-10-05 | Portal | CHG-100 | sí |
| D-101 | 2026-10-08 | Portal | CHG-103 | sí |
| D-510 | 2026-10-14 | Motor de regras | — | no |
| D-520 | 2026-10-23 | Serviço de notificações | CHG-999 | no |

La tabla de cambios (tipo, implementación, resultado, aprobación, revisión) salió sin filas.

Si un cambio se aprueba lo decide el comité de cambios: aquí se dice cuál llegó a producción sin su aprobación o sin su revisión.

## Lo que no se pudo procesar
Todo lo que llegó se procesó.

## Las preguntas que hizo
Ninguna en esta corrida.

## Fuentes
- `10-cambios/implantacoes_2026-10.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cto/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-change-check-1`. El motor la registró con 12 hallazgos, aunque el reporte mostró solo 2 señales. No lo investigué. Guardé lo mostrado en `estado-tecnologia/61234567000188-petroleira-do-espirito-santo-sintetica/corridas/salida-change-check.md`.

El comando no pidió ninguna respuesta, así que no tomé ninguna respuesta sugerida. La aceptación de los términos por José Francisco Ñáñez no se registró en esta corrida, porque `terminos` ya la traía como aceptada (versión instalada 0.7.0).