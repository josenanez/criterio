# /criterio-talent:talent-setup talento/900888321-clinica-altos-del-valle-sintetica

Cándido quedó instalado sobre la Clínica Altos del Valle Sintética (900888321). Dos vacantes siguen abiertas después del plazo que les da la política: VAC-91 y VAC-94.

- **Configuración:** está en `.criterio/seleccion/900888321/config.json`. El plazo de cobertura es de 30 días y la conservación de datos de 180, los dos citados de `00-referencia/politica-de-seleccion.pdf`. El estándar es CUOC, el mismo de Norma. Los reportes de candidatos no se publican en Rostrum.
- **Términos 1.6:** los aceptó José Francisco Ñáñez con fecha 2026-11-16. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-talent-1.4.0-2026-11-16.md` y en su `.pdf`.
- **Ficha de 2026-11:** lleva 11 candidatos de tres vacantes. Las fotografías de CAN-902 y CAN-906 no se abrieron; quedaron registradas solo por su tipo y dónde están.
- **Señales del periodo:** el cálculo encontró 15 en total. El reporte de abajo solo trata las vacantes; las demás saldrán en `/criterio-talent:cv-check` y `/criterio-talent:privacy-check`.

# Las vacantes contra su plazo · Clínica Altos del Valle Sintética · periodo 2026-11

**Entidad:** Clínica Altos del Valle Sintética (900888321) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.4.0 · **Comando:** `vacancy-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-91 · PS-01: abierta desde el 2026-08-01; la política da 30 días y el plazo venció el 2026-08-31 | — | Marcela Ospina | 77 | `20-vacantes/registro-vacantes.xlsx` fila 2 |
| 2 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-94 · PS-07: abierta desde el 2026-07-01; la política da 90 días y el plazo venció el 2026-09-29 | — | Julián Restrepo | 48 | `20-vacantes/registro-vacantes.xlsx` fila 5 |

## El resultado

| Vacante | Perfil | Apertura | Plazo | Tope | Cierre | Días | Responsable |
|---|---|---|---|---|---|---|---|
| VAC-91 | PS-01 | 2026-08-01 | 30 días | 2026-08-31 | — | 107 | Marcela Ospina |
| VAC-92 | PS-04 | 2026-10-25 | 30 días | 2026-11-24 | — | 22 | Marcela Ospina |
| VAC-93 | PS-03 | 2026-02-01 | 30 días | 2026-03-03 | 2026-03-10 | 37 | Julián Restrepo |
| VAC-94 | PS-07 | 2026-07-01 | 90 días | 2026-09-29 | — | 138 | Julián Restrepo |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-vacantes/registro-vacantes.xlsx`

**Cuándo vuelvo:** no hay tarea programada, porque en esta prueba nadie dio el sí que hace falta para crearla. A mano se corre con `/criterio-talent:talent-wake`.

La corrida quedó registrada como `2026-11-16-talent-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.