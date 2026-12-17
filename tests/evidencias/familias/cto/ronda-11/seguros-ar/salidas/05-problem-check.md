# /criterio-changes:problem-check 

Los términos están vigentes (versión 1.6, aceptada con la instalación 1.1.3). El reporte lo escribió el motor y lo copio tal cual.

# Los incidentes que se repiten · Aseguradora del Río de la Plata Sintética · periodo 2026-11

**Entidad:** Aseguradora del Río de la Plata Sintética (30715192843) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Fausto, versión 1.1.3 · **Comando:** `problem-check`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Servicio | Incidentes del periodo | Ligados a un problema |
|---|---|---|
| S-01 | 2 | 2 |
| S-02 | 2 | 0 |
| S-03 | 2 | 0 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.
- Fuentes técnicas: F-01 (families/criterio-cto/FUENTES.es.md)

La salida quedó guardada en `estado-tecnologia/30715192843-aseguradora-del-rio-de-la-plata-sintetica/corridas/salida-problem-check.md`. La corrida quedó registrada como `2026-11-25-problem-check-1`.

- **Términos:** no hizo falta registrar la aceptación de José Francisco Ñáñez, porque ya estaba vigente.
- **Fecha:** pasé `--today 2026-11-25` a las llamadas que lo aceptaron. El comando `terminos` no se llamó con esa fecha.
- **S-02 y S-03:** tienen incidentes sin problema ligado, pero el reporte no los marca como señal. Para leerlo bien hay que ver el `recurrence_count` de la metodología, y el motor no lo muestra. No supuse ningún valor.