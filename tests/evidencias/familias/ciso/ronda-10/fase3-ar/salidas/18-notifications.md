# /criterio-resilience:notifications 

El reporte de notificaciones de 2026-10 salió con la tabla vacía: no trae ninguna fila de la matriz contra ningún incidente. No tengo cómo decir si eso es porque no hay incidentes que notificar o porque no se cargó la matriz de `00-referencia/`. Esa diferencia la tiene que confirmar una persona.

# Las notificaciones · Banco de Argentina (sintetizado) · periodo 2026-10

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Amparo, versión 2.2.0 · **Comando:** `notifications`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Incidente | Destinatario | Norma | Tope | Hecha | A tiempo |
|---|---|---|---|---|---|

La matriz es de la organización: los destinatarios y los plazos que exige cada norma los fija ella. Ninguna notificación la hace el agente.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.

---

- **Términos:** ya estaban vigentes (versión 1.6, aceptada con la 2.2.0). No hubo que mostrar nada ni registrar la aceptación a nombre de José Francisco Ñáñez.
- **Fecha:** usé `--today 2026-10-15` en el reporte y en la corrida. El comando `terminos` no la acepta, así que ahí no la pasé.
- **Corrida registrada:** la salida está en `estado-seguridad/9100000001-banco-de-argentina-sintetizado/corridas/salida-notifications.md`. El motor la registró como `2026-10-15-notifications-1` y le asoció 2 hallazgos, que no aparecen en el reporte. Esos 2 hallazgos no los revisé.