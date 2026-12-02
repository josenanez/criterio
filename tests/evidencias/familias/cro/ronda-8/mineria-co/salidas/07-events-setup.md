# /criterio-risk-events:events-setup riesgos/900555476-minera-del-nordeste-antioqueno-sintetica

Soy Casandra. Pongo cada indicador clave al lado de su umbral y cada evento de pérdida al lado de su registro y de la matriz. No califico riesgos ni cierro eventos.

Casandra quedó configurada para Minera del Nordeste Antioqueño Sintética. La primera revisión de indicadores (kri-check) del periodo 2026-10 está abajo, tal como la escribió el motor. Encontró dos indicadores en alerta sin ninguna acción registrada y dos que no tienen valor en el periodo.

**Respuestas que tomé de los documentos (no hubo preguntas abiertas):**
1. **Carpeta:** `riesgos/900555476-minera-del-nordeste-antioqueno-sintetica`, la única candidata. Ya tenía la marca `_CRITERIO_RIESGOS.txt` del 2026-11-25, así que no la volví a marcar.
2. **Entidad:** Minera del Nordeste Antioqueño Sintética, NIT 900555476, Colombia. Es la misma que ya había fijado la configuración de Severo.
3. **Último periodo cerrado:** 2026-10, el de `valores_indicadores_2026-10.xlsx`.
4. **Plazos de la política de riesgo operacional** (`00-marco/politica_de_riesgo_operacional.pdf`): un evento se registra dentro de 30 días calendario desde que se descubre. Dos eventos del mismo tipo en el mismo proceso dentro de 12 meses cuentan como repetidos.
5. **Publicar en Rostrum:** sí.
6. **Dónde guardo lo que encuentro:** `estado-riesgos/900555476-minera-del-nordeste-antioqueno-sintetica`.
7. **Términos:** mostré el resumen de la versión 1.6 y quedaron aceptados a nombre de José Francisco Ñáñez el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-risk-events-1.5.0-2026-11-25.md` y en su `.pdf`.
8. **Configuración:** quedó en `.criterio/eventos/900555476/config.json`.

**Acta procesada:** `40-actas/acta_comite_riesgos_2026-10.pdf`. Llevé a la ficha una acción: para KRI-06, el comité aprueba la conciliación diaria automática de las cuentas puente. Sobre KRI-01 el acta solo dice «se revisará en la próxima sesión», y eso no es una acción acordada.

---

# Cada indicador contra su umbral · Minera del Nordeste Antioqueño Sintética · periodo 2026-10

**Entidad:** Minera del Nordeste Antioqueño Sintética (900555476) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Casandra, versión 1.5.0 · **Comando:** `kri-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un indicador clave está en su umbral de alerta o de límite y no tiene acción registrada (`kri_alert_without_action`) | KRI-01 · Faltantes de concentrado por cada 1.000 toneladas despachadas: dio 52 en 2026-10, en su zona de alerta (40), y no hay una acción registrada en la tabla de acciones ni en un acta | — | Operaciones | — | `00-marco/indicadores_clave.xlsx` fila 2 · `20-indicadores/valores_indicadores_2026-10.xlsx` fila 2 |
| 2 | Un indicador clave está en su umbral de alerta o de límite y no tiene acción registrada (`kri_alert_without_action`) | KRI-12 · Bloqueos de las comunidades por mes: dio 19 en 2026-10, en su zona de alerta (15), y no hay una acción registrada en la tabla de acciones ni en un acta | — | Asuntos corporativos | — | `00-marco/indicadores_clave.xlsx` fila 7 · `20-indicadores/valores_indicadores_2026-10.xlsx` fila 6 |
| 3 | Un indicador clave no tiene valor en el periodo (`kri_not_reported`) | KRI-03 · Rotación del personal de operación de la mina: no tiene valor en 2026-10 | — | Gerencia comercial | — | `00-marco/indicadores_clave.xlsx` fila 4 |
| 4 | Un indicador clave no tiene valor en el periodo (`kri_not_reported`) | KRI-22 · Toneladas procesadas por turno: no tiene valor en 2026-10 | — | Asuntos corporativos | — | `00-marco/indicadores_clave.xlsx` fila 8 |

## El resultado

| Indicador | Sentido | Alerta | Límite | Valor del periodo | Zona | Acción |
|---|---|---|---|---|---|---|
| KRI-01 · Faltantes de concentrado por cada 1.000 toneladas despachadas | mayor es peor | 40 | 60 | 52 | alerta | no |
| KRI-02 · Disponibilidad del sistema de control de la planta | menor es peor | 99.5 | 99 | 99.6 | normal | no |
| KRI-03 · Rotación del personal de operación de la mina | mayor es peor | 8 | 12 | — | sin valor | no |
| KRI-05 · Concentración de las ventas en los 5 mayores compradores | mayor es peor | 25 | 30 | 29 | alerta | sí |
| KRI-06 · Partidas sin conciliar a fin de mes | mayor es peor | 5 | 10 | 7 | alerta | sí |
| KRI-12 · Bloqueos de las comunidades por mes | mayor es peor | 15 | 25 | 19 | alerta | no |
| KRI-22 · Toneladas procesadas por turno | mayor es peor | 10 | 15 | — | sin valor | no |

Los umbrales los fija el marco de apetito de la organización.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/indicadores_clave.xlsx`
- `20-indicadores/valores_indicadores_2026-10.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito y en esta sesión nadie podía darlo. Para correrlo a mano: `/criterio-risk-events:events-wake`.

La corrida quedó registrada como `2026-11-25-events-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.