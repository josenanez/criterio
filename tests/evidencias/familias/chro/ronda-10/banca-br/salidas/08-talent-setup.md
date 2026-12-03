# /criterio-talent:talent-setup talento/23456789000155-banco-bandeirante-sintetico

Cándido quedó listo sobre el Banco Bandeirante Sintético (CNPJ 23456789000155). Proceso las 11 hojas de vida de `30-candidatos/` y el periodo 2026-11 trae 17 señales; abajo va el reporte de vacantes tal como lo escribió el motor.

- **Configuración:** quedó en `.criterio/seleccion/23456789000155/config.json`.
- **Respuestas:** las tomé de `00-referencia/politica-de-selecao.pdf`: 45 días para cubrir una vacante, 2 aprobaciones con APV-TA-01 siempre, y 180 días de conservación de los datos. Del setup de Norma tomé la CBO como estándar. No se publica en Rostrum.
- **Columnas:** el motor reconoció las de los cuatro registros, aunque vienen en portugués. Ninguna quedó sin reconocer.
- **Términos 1.6:** los aceptó José Francisco Ñáñez el 2026-11-16. El comprobante está en `.criterio/terminos/aceptacion-criterio-talent-1.5.2-2026-11-16.md` y en `.pdf`.
- **Marca:** la carpeta ya tenía `_CRITERIO_TALENTO.txt`, así que no la volví a pedir.
- **Datos que no se tratan:** no abrí los dos `foto.jpg`, de CAN-C02 y CAN-C06. La ficha los registra como fotografía, solo con su tipo y dónde están. La fecha de nacimiento que trae la hoja de vida de CAN-C06 quedó registrada igual, sin su valor.
- **Una corrección en la ficha:** CAN-C02 no entregó diploma. El motor lo detectó en el primer cálculo, puse ese soporte en vacío y lo volví a correr.

# Las vacantes contra su plazo · Banco Bandeirante Sintético · periodo 2026-11

**Entidad:** Banco Bandeirante Sintético (23456789000155) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.5.2 · **Comando:** `vacancy-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-01 · PC-01: abierta desde el 2026-08-01; la política da 45 días y el plazo venció el 2026-09-15 | — | Lúcia Pereira | 62 | `20-vacantes/registro-vagas.xlsx` fila 2 |
| 2 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-04 · PC-01: abierta desde el 2026-07-01; la política da 90 días y el plazo venció el 2026-09-29 | — | André Moraes | 48 | `20-vacantes/registro-vagas.xlsx` fila 5 |
| 3 | Una vacante se abrió sin las aprobaciones que pide la política de selección (`vacancy_without_approval`) | VAC-02 · PC-04: registra 1 aprobación (APV-DIR-02) y la política pide 2; falta la de APV-TA-01 | — | Lúcia Pereira | — | `20-vacantes/registro-vagas.xlsx` fila 3 |
| 4 | Una vacante se cubrió en el periodo después del plazo de cobertura de la política (`vacancy_filled_late`) | VAC-05 · PC-03: abierta el 2026-09-15 y cubierta el 2026-11-12, a los 58 días; la política da 45 | — | André Moraes | 13 | `20-vacantes/registro-vagas.xlsx` fila 6 |

## El resultado

| Vacante | Perfil | Apertura | Plazo | Tope | Cierre | Días | Responsable |
|---|---|---|---|---|---|---|---|
| VAC-01 | PC-01 | 2026-08-01 | 45 días | 2026-09-15 | — | 107 | Lúcia Pereira |
| VAC-02 | PC-04 | 2026-10-20 | 45 días | 2026-12-04 | — | 27 | Lúcia Pereira |
| VAC-03 | PC-03 | 2026-02-01 | 45 días | 2026-03-18 | 2026-03-10 | 37 | André Moraes |
| VAC-04 | PC-01 | 2026-07-01 | 90 días | 2026-09-29 | — | 138 | André Moraes |
| VAC-05 | PC-03 | 2026-09-15 | 45 días | 2026-10-30 | 2026-11-12 | 58 | André Moraes |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-vacantes/registro-vagas.xlsx`

---

**Cuándo vuelvo:** sin reloj, porque nadie dio un sí explícito a la tarea programada. Para correrlo a mano: `/criterio-talent:talent-wake`.

La salida de esta sesión quedó registrada como `2026-11-16-talent-setup-1`, con 17 hallazgos.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.