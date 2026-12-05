# /criterio-claims:price-check 

Dos de las cuatro piezas revisadas tienen un problema de precio. Corrí el reporte con fecha 2026-11-25 y los términos ya estaban vigentes, así que no hizo falta registrar una aceptación nueva.

# Los precios publicados · Banco Altiplano Sintético · periodo 2026-11

**Entidad:** Banco Altiplano Sintético (20603335551) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Lucía, versión 1.6.0 · **Comando:** `price-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una pieza publica una tasa, costo o tarifa distinta de la vigente en el tarifario (`published_price_differs`) | PZ-P3: publica Precio de lista de Producto estrella en 129900 y el tarifario vigente el 2026-10-12 dice 119900 | — | — | — | `10-piezas/precios-publicados.csv` fila 4 · `00-politica/tarifario.csv` fila 3 |
| 2 | Una pieza publica un concepto que el tarifario no trae vigente (`published_price_without_rate`) | PZ-P4: publica Garantía extendida de Producto estrella y el tarifario no lo trae vigente el 2026-10-12 | — | — | — | `10-piezas/precios-publicados.csv` fila 5 |

## El resultado

| Pieza | Producto | Concepto | Publicado | Vigente | Fecha |
|---|---|---|---|---|---|
| PZ-P1 | Producto estrella | Precio de lista | 119900.0 | 119900.0 | 2026-10-05 |
| PZ-P2 | Producto estrella | Costo de envío | 9900.0 | 9900.0 | 2026-10-05 |
| PZ-P3 | Producto estrella | Precio de lista | 129900.0 | 119900.0 | 2026-10-12 |
| PZ-P4 | Producto estrella | Garantía extendida | 15000.0 | — | 2026-10-12 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `00-politica/tarifario.csv`
- `10-piezas/precios-publicados.csv`

La salida quedó guardada en `.criterio/piezas/20603335551/corridas/salida-price-check.md`. La corrida quedó registrada como `2026-11-25-price-check-1`.

El config no declara una carpeta de estado, así que usé `.criterio/piezas/20603335551/` y creé `corridas/` dentro. Si el estado debería estar en otro sitio, hay que moverlo.