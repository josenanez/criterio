# /criterio-claims:promo-check 

Dos de las tres promociones no publican su fin en las bases: Cumpleaños y Puntos dobles. Navidad trae inicio, fin y condiciones. La decisión sobre las bases es de legal y de mercadeo.

# Cada promoción con sus condiciones · Banco de la Sierra Sintético · periodo 2026-10

**Entidad:** Banco de la Sierra Sintético (1790246813001) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Lucía, versión 1.3.0 · **Comando:** `promo-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una promoción no publica su vigencia o sus condiciones de modo y lugar (`promotion_terms_missing`) | Cumpleaños: sus bases no publican el fin | — | — | — | `30-promociones/bases_promocion_cumpleanos.pdf` |
| 2 | Una promoción no publica su vigencia o sus condiciones de modo y lugar (`promotion_terms_missing`) | Puntos dobles: sus bases no publican el fin | — | — | — | `30-promociones/bases_promocion_puntos_dobles.pdf` |

## El resultado

| Promoción | Inicio | Fin | Condiciones de modo y lugar | Bases |
|---|---|---|---|---|
| Cumpleaños | 2026-10-01 | — | sí | `30-promociones/bases_promocion_cumpleanos.pdf` |
| Navidad | 2026-12-01 | 2026-12-24 | sí | `30-promociones/bases_promocion_navidad.pdf` |
| Puntos dobles | 2026-11-01 | — | sí | `30-promociones/bases_promocion_puntos_dobles.pdf` |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-promociones/bases_promocion_cumpleanos.pdf`
- `30-promociones/bases_promocion_puntos_dobles.pdf`
- Fuentes técnicas: F-01 (families/criterio-cmo/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-promo-check-1`. Los términos ya estaban vigentes y aceptados por José Francisco Ñáñez el 2026-11-25, así que no hubo que registrar nada nuevo. Usé el período 2026-10 de la configuración, porque el comando no traía otro.