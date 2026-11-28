# /criterio-claims:claim-check 

Los términos (v1.6) ya estaban vigentes. No hizo falta pedir la aceptación de nuevo.

El periodo 2026-11 no tiene ficha, así que el reporte es del 2026-10, que es donde está lo que procesó el escaneo. Aquí se dice qué afirmación no tiene soporte. Que el soporte basta lo decide legal.

# Cada afirmación con su soporte · Banco de la Sierra Sintético · periodo 2026-10

**Entidad:** Banco de la Sierra Sintético (1790246813001) · **Fecha de corte:** 2026-11-25 · **Agente:** Lucía, versión 1.3.0 · **Comando:** `claim-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Afirmación sin soporte (`claim_without_substantiation`) | P-03: «9 de cada 10 clientes nos recomiendan.» no tiene un soporte en la carpeta de soportes | `10-piezas/pieza_P-03.pdf` |
| 2 | Afirmación sin soporte (`claim_without_substantiation`) | P-12: «Atención en menos de 5 minutos en todas las sucursales.» no tiene un soporte en la carpeta de soportes | `10-piezas/pieza_P-12.pdf` |
| 3 | Comparativa sin fuente ni fecha (`comparative_claim_without_source`) | P-02: «El precio más bajo del mercado en la canasta básica.» compara con la competencia y la pieza no dice su fuente ni su fecha | `10-piezas/pieza_P-02.pdf` |
| 4 | Comparativa sin fuente ni fecha (`comparative_claim_without_source`) | P-22: «Más barato que cualquier otra cadena en útiles escolares.» compara con la competencia y la pieza no dice su fuente ni su fecha | `10-piezas/pieza_P-22.pdf` |

## El resultado

| Pieza | Afirmación | Soporte | En la carpeta | Comparativa | Fuente citada |
|---|---|---|---|---|---|
| P-01 | Entrega en 24 horas en las ciudades principales. | `20-soportes/tiempos_de_entrega.xlsx` | sí | no | — |
| P-02 | El precio más bajo del mercado en la canasta básica. | `20-soportes/comparativo_de_precios_2026-10.pdf` | sí | sí | — |
| P-03 | 9 de cada 10 clientes nos recomiendan. | — | no | no | — |
| P-04 | Mi pedido llegó al día siguiente. | `20-soportes/tiempos_de_entrega.xlsx` | sí | no | — |
| P-05 | Fabricado en el país. | `20-soportes/certificado_de_origen.pdf` | sí | no | — |
| P-06 | La colección llega en tres colores. | `20-soportes/catalogo_de_la_coleccion.pdf` | sí | no | — |
| P-12 | Atención en menos de 5 minutos en todas las sucursales. | — | no | no | — |
| P-22 | Más barato que cualquier otra cadena en útiles escolares. | `20-soportes/comparativo_de_utiles_2026-10.pdf` | sí | sí | — |
| P-32 | La tienda abre hasta las 10 de la noche. | `20-soportes/horarios_de_atencion.pdf` | sí | no | — |
| P-42 | Devoluciones en 30 días. | `20-soportes/politica_de_devoluciones.pdf` | sí | no | — |

## Lo que no se pudo procesar
Todo lo que llegó se procesó.

## Las preguntas que hizo
Ninguna en esta corrida.

## Fuentes
- `10-piezas/pieza_P-02.pdf`, `10-piezas/pieza_P-03.pdf`, `10-piezas/pieza_P-12.pdf`, `10-piezas/pieza_P-22.pdf`
- Fuentes técnicas: F-01 (families/criterio-cmo/FUENTES.es.md)

La salida quedó guardada en `corridas/salida-claim-check.md` y la corrida quedó registrada como `2026-11-25-claim-check-1`.