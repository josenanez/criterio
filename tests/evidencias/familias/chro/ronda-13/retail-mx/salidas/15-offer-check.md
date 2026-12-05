# /criterio-talent:offer-check 

Los términos están vigentes (versión 1.6, aceptada con la 1.8.0), así que corrí el reporte con fecha de corte 2026-11-16.

# Las ofertas · Tiendas del Bajío Sintéticas · periodo 2026-11

**Entidad:** Tiendas del Bajío Sintéticas (TBA110315K21) · **Fecha de corte:** 2026-11-16 · **Agente:** Cándido, versión 1.8.0 · **Comando:** `offer-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | Una oferta está fuera de la banda del perfil, sin excepción aprobada (`offer_outside_band`) | VAC-11 · CAN-201: la oferta está fuera de la banda del perfil PT-01 y no registra la aprobación de la excepción | 45,000.00 | `60-evaluacion/ofertas.csv` fila 2 · `70-compensacion/bandas.csv` fila 2 |

## El resultado

| Vacante | Candidato | Perfil | Oferta | Mínimo | Máximo | En la banda | Excepción aprobada |
|---|---|---|---|---|---|---|---|
| VAC-11 | CAN-201 | PT-01 | 45,000.00 | 25,000.00 | 37,500.00 | no | no |
| VAC-12 | CAN-207 | PT-03 | 50,000.00 | 40,000.00 | 60,000.00 | sí | no |
| VAC-13 | CAN-209 | PT-02 | 40,625.00 | 32,500.00 | 48,750.00 | sí | no |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- CAN-204 no tiene autorización de tratamiento de datos en el registro. Su hoja de vida y sus soportes no se llevaron a la ficha. La política exige la autorización registrada antes de tratar la hoja de vida.

## Fuentes

- `60-evaluacion/ofertas.csv`
- `70-compensacion/bandas.csv`

La salida quedó guardada en `estado-talento/tba110315k21-tiendas-del-bajio-sinteticas/corridas/salida-offer-check.md`. La corrida quedó registrada como `2026-11-16-offer-check-1`.

No se necesitó ninguna decisión de la persona: el comando no pidió respuestas. No hice ninguna acción de aceptación de términos porque ya estaban vigentes, así que el nombre de José Francisco Ñáñez no se registró.