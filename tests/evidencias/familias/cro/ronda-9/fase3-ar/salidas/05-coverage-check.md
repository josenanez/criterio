# /criterio-risk-appetite:coverage-check 

Los términos ya estaban vigentes (versión 1.6, aceptada con la 1.8.0). No hizo falta registrar la aceptación otra vez. Pasé `--today 2026-10-15` en cada llamada que lo acepta.

El único riesgo alto de la matriz, RSK-11, tiene límite e indicador. Lo que quedó sin procesar es que ningún área reportó su exposición de 2026-10 para LIM-11, LIM-12 y LIM-13.

# Cada riesgo alto con su límite · Banco de Argentina (sintetizado) · periodo 2026-10

**Entidad:** Banco de Argentina (sintetizado) (9100000001) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Severo, versión 1.8.0 · **Comando:** `coverage-check`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Riesgo | Calificación | Con límite | Con indicador |
|---|---|---|---|
| RSK-11 · Fraude externo en banca móvil y web | Alto | sí | sí |

Si un riesgo necesita un límite o un indicador lo decide el comité de riesgos.

## Lo que no se pudo procesar

- `10-exposicion/exposicion_2026-09-30.xlsx`: LIM-11 · Pérdida por fraude digital trimestral: ningún área reportó su exposición de 2026-10
- `10-exposicion/exposicion_2026-09-30.xlsx`: LIM-12 · Pérdida por fallas de sistemas trimestral: ningún área reportó su exposición de 2026-10
- `10-exposicion/exposicion_2026-09-30.xlsx`: LIM-13 · Pérdida operativa en tesorería trimestral: ningún área reportó su exposición de 2026-10

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- Sin documentos citados.
- Fuentes técnicas: F-01 (families/criterio-cro/FUENTES.es.md)

---
La corrida quedó registrada como `2026-10-15-coverage-check-1`, con 4 hallazgos según el motor. El reporte está en `estado-riesgos/9100000001-banco-de-argentina-sintetizado/apetito/2026-10/reporte-coverage-check.md`. La salida está en `corridas/salida-coverage-check.md`, en la misma carpeta de estado.

Copié la salida desde el archivo del reporte, no desde lo que se mostró en pantalla. Es el mismo texto que está arriba, sin la nota de cierre.