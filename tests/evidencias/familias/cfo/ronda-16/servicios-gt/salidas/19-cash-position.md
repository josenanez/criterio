# /criterio-treasury:cash-position 

La caja consolidada al 2026-09-30 es de 337,258.80 GTQ, y una cuenta está bajo su mínimo. Los términos 1.6 ya estaban vigentes y aceptados. No hubo que registrar ninguna aceptación ni responder ninguna pregunta.

# La posición de caja · Consultores del Pacífico Guatemalteco (sintéticos) · periodo 2026-09

**Entidad:** Consultores del Pacífico Guatemalteco (sintéticos) (71452362) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Áurea, versión 1.8.0 · **Aprueba:** Sofía León

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | Saldo bajo el mínimo de la política (`cash_below_minimum`) | andino-15101: saldo 67,258.80 GTQ, bajo el mínimo de 89,710.56 | 22,451.76 | `2026-09/20-bancos/andino-15101/extracto.csv` fila 17 · `00-referencia/politica-tesoreria.csv` fila 2 |

## El resultado

**Caja consolidada:** 337,258.80

| Cuenta | Moneda | Saldo | Según | Mínimo | Proyectado | Desviación % |
|---|---|---|---|---|---|---|
| andino-15101 | GTQ | 67,258.80 | extracto | 89,710.56 | 67,258.80 | 0.00 |
| pacifico-15102 | GTQ | 270,000.00 | extracto | 126,000.00 | 270,000.00 | 0.00 |

Todo lo que llegó se procesó, y el motor no hizo preguntas en esta corrida.

**Fuentes:** `00-referencia/politica-tesoreria.csv`, `2026-09/20-bancos/andino-15101/extracto.csv`.

Que andino-15101 esté bajo el mínimo es un hecho del extracto, no una recomendación. Qué hacer con eso lo decide la tesorería.

Dos cosas que debes saber de lo que dejé registrado:
- La salida guardada en `estado-finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos/corridas/salida-cash-position.md` es el reporte del motor sin mi introducción.
- La corrida quedó como `2026-10-06-cash-position-1`. El motor la registró con 3 hallazgos, aunque el reporte muestra una sola señal. No lo investigué.

La nota de la corrida dice «sin exposición en otras monedas» porque las dos cuentas están en GTQ. Esa frase la escribí yo, y el motor no la entrega como cifra.