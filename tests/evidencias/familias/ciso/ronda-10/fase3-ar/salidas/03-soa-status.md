# /criterio-security:soa-status 

Los seis controles de la declaración de aplicabilidad de Banco de Argentina (sintetizado) tienen estado y responsable. Cinco son aplicables y todos tienen responsable, así que no hay nada que atender. La corrida quedó registrada.

# La declaración de aplicabilidad · Banco de Argentina (sintetizado) · periodo 2026-10

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.2.0 · **Comando:** `soa-status`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Control | Nombre | Aplicable | Estado | Responsable | Periodicidad |
|---|---|---|---|---|---|
| 5.15 | Control de acceso | sí | Implementado | Seguridad TI | 92 días |
| 5.19 | Seguridad de la información en relaciones con proveedores | sí | Implementado | Riesgo Terceros | 183 días |
| 8.8 | Gestión de vulnerabilidades técnicas | sí | Implementado | Infraestructura TI | 31 días |
| 8.13 | Respaldo de la información | sí | Implementado | Operaciones TI | 31 días |
| 5.24 | Planificación y preparación de gestión de incidentes | sí | Implementado | CSIRT Interno | — |
| 8.28 | Codificación segura | no | — | — | — |

La declaración la aprueba una persona: aquí se dice qué control aplicable no tiene responsable.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.

Dos cosas sobre la corrida:
- Los términos ya estaban vigentes (versión 1.6, aceptada con la 2.2.0), así que no registré una aceptación nueva a nombre de José Francisco Ñáñez.
- El reporte ya traía el nombre y la fecha de corte 2026-10-15, porque pasé `--today 2026-10-15` en cada llamada.
- El motor guardó la corrida como `2026-10-15-soa-status-1`.
- Lo que mostré lo guardé en `estado-seguridad/9100000001-banco-de-argentina-sintetizado/corridas/salida-soa-status.md`.
- No pude copiar la salida del motor palabra por palabra: añadí al principio una línea de contexto, que no lleva cifras ni fechas.