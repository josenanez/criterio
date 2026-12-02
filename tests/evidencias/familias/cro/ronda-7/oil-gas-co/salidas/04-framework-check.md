# /criterio-risk-appetite:framework-check 

Los términos ya estaban vigentes, así que no registré ninguna aceptación nueva. La ficha no trae la declaración de apetito, y el marco tiene límites sin dueño y con la revisión vencida.

# El marco y la declaración · Petrolera de los Llanos Orientales Sintética · periodo 2026-11

**Entidad:** Petrolera de los Llanos Orientales Sintética (900555934) · **Fecha de corte:** 2026-11-25 · **Agente:** Severo 1.5.0 · **Comando:** `framework-check`

## Lo que hay que atender

| # | Señal | Qué | Responsable | Días | Cita |
|---|---|---|---|---|---|
| 1 | Límite sin dueño | L-02 · Cobertura de caja a 90 días | — | — | `00-marco/limites.xlsx` fila 3 |
| 2 | Límite sin dueño | L-22 · Concentración de la producción en un campo | — | — | `00-marco/limites.xlsx` fila 11 |
| 3 | Revisión vencida | L-32 · Exposición en moneda extranjera: tocaba el 2026-05-31 | Tesorería | 178 | `00-marco/limites.xlsx` fila 12 |
| 4 | Revisión vencida | L-02 · Cobertura de caja a 90 días: tocaba el 2026-06-30 | — | 148 | `00-marco/limites.xlsx` fila 3 |

## El resultado

**Declaración de apetito:** — · revisada por la junta el — · próxima revisión —. La ficha no la trae, así que el motor no puede decir si está vencida.

Los 12 límites (L-01 a L-07, L-12, L-51, L-22, L-32 y L-42) tienen su dueño y su próxima revisión en el reporte. Los únicos que fallan son los cuatro de la tabla anterior.

## Lo que no se pudo procesar

Ningún área reportó su exposición de 2026-11 para ninguno de los 12 límites. El archivo que hay es `10-exposicion/exposicion_2026-10.xlsx`.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

`00-marco/limites.xlsx` · fuentes técnicas F-01 y F-10.

---

La corrida quedó registrada como `2026-11-25-framework-check-1`, con 12 hallazgos. El reporte está en `apetito/2026-11/reporte-framework-check.md` y lo mostrado, en `corridas/salida-framework-check.md`, ambos dentro de la carpeta de estado de la entidad.