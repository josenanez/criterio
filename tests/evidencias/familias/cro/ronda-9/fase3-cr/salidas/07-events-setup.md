# /criterio-risk-events:events-setup riesgos/9300000003-banco-de-costa-rica-sintetizado

Soy Casandra. Pongo cada indicador clave al lado de su umbral y cada evento de pérdida al lado de su registro y de la matriz; no califico riesgos ni cierro eventos.

**Carpeta:** encontré una sola, `riesgos/9300000003-banco-de-costa-rica-sintetizado`, con las cinco subcarpetas que espero (00-marco, 10-exposicion, 20-indicadores, 30-eventos, 40-actas). Trabajé sobre ella. Procesé 13 documentos y todos estaban en su lugar.

**Cómo quedó configurada** (cada respuesta, la sugerida por los documentos o la que diste):
- **Entidad:** Banco de Costa Rica (sintetizado), identificación fiscal 9300000003 (sintética), Costa Rica, en colones (CRC). Periodo 2026-09; fecha de la prueba, 2026-10-15.
- **Plazo para registrar un evento:** 5 días hábiles desde que se descubre (política de riesgo operacional, punto 1). Los días hábiles se cuentan sin los feriados del punto 4: 2026-07-25, 2026-08-02, 2026-08-15 y 2026-09-15. Todos los eventos de la base son de 2026, así que esos feriados alcanzan.
- **Eventos repetidos:** cuentan como repetidos si caen dentro de 30 días calendario (punto 2) y comparten proceso, causa y categoría de Basilea (punto 3).
- **Publicación:** sí se publica en Rostrum.
- **Dónde guardo lo que encuentro:** `estado-riesgos/9300000003-banco-de-costa-rica-sintetizado`.
- **Marca:** dejé el archivo `_CRITERIO_RIESGOS.txt` en la carpeta.
- **Términos 1.6:** aceptados por José Francisco Ñáñez el 2026-10-15. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-risk-events-1.7.1-2026-10-15.md` y `.pdf`. En las respuestas también aparece «José Ñáñez»; usé el nombre completo de la instrucción de la prueba.
- **Configuración:** `.criterio/eventos/9300000003/config.json`.

**Ficha 2026-09:** el acta del 2026-09-30 acuerda una acción sobre KRI-31: el despliegue de biometría conductual, con compromiso al 2026-11-30. El acta del 2026-06-30 no trae acciones sobre indicadores.

El motor encontró 3 señales en 2026-09. Este reporte muestra solo la de los indicadores. Las otras dos, un evento repetido y uno registrado fuera de plazo, se detallan con `/criterio-risk-events:pattern-check` y `/criterio-risk-events:event-check`.

# Cada indicador contra su umbral · Banco de Costa Rica (sintetizado) · periodo 2026-09

**Entidad:** Banco de Costa Rica (sintetizado) (9300000003) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Casandra, versión 1.7.1 · **Comando:** `kri-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un indicador clave está en su umbral de alerta o de límite y no tiene acción registrada (`kri_alert_without_action`) | KRI-32 · Minutos indisponibilidad pagos: dio 145 en 2026-09, en su zona de alerta (120), y no hay una acción registrada en la tabla de acciones ni en un acta | — | VP Operaciones | — | `00-marco/indicadores_2026-09-30.xlsx` fila 3 · `20-indicadores/valores_2026-09-30.xlsx` fila 6 |

## El resultado

| Indicador | Sentido | Alerta | Límite | Valor del periodo | Zona | Acción |
|---|---|---|---|---|---|---|
| KRI-31 · Monto fraude externo digital | mayor es peor | 47,500,000 | 60,000,000 | 74,000,000 | límite | sí |
| KRI-32 · Minutos indisponibilidad pagos | mayor es peor | 120 | 180 | 145 | alerta | no |
| KRI-33 · Tasa de reprocesos manuales | mayor es peor | 1.5 | 3 | 1.2 | normal | no |

Los umbrales los fija el marco de apetito de la organización.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-marco/indicadores_2026-09-30.xlsx`
- `20-indicadores/valores_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

**Cuándo vuelvo:** sin reloj. No creé la tarea programada porque en una sesión sin interfaz nadie pudo dar el sí explícito. Para correrlo a mano: `/criterio-risk-events:events-wake`.

La corrida quedó registrada como `2026-10-15-events-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.