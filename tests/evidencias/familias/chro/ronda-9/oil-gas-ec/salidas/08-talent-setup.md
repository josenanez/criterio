# /criterio-talent:talent-setup talento/1792876543001-operadora-petrolera-del-oriente-sintetica

Cándido quedó listo sobre la Operadora Petrolera del Oriente (sintética), RUC 1792876543001, y ya corrió la primera ficha. Hay dos vacantes que pasaron su plazo de cobertura: VAC-B1 y VAC-B4.

- **Configuración:** está en `.criterio/seleccion/1792876543001/config.json`. Tomé de la configuración de Norma la entidad, la carpeta, el periodo (2026-11) y el estándar (O*NET con umbral 3,5). De la política de selección tomé 30 días para cubrir una vacante y 120 días para conservar los datos de un candidato, con su cita. Los reportes de candidatos no se publican en Rostrum.
- **Columnas:** reconocí todas las de los cuatro registros (vacantes, autorizaciones, ATS y base interna). No hubo que registrar ninguna aparte.
- **Términos:** los aceptó José Francisco Ñáñez con fecha 2026-11-16. El comprobante quedó en `.criterio/terminos/aceptacion-criterio-talent-1.4.0-2026-11-16.md` y en `.pdf`.
- **Marca:** la carpeta tiene ahora `_CRITERIO_TALENTO.txt`.
- **Ficha:** procesé las 10 hojas de vida con sus soportes. Las dos imágenes `foto.jpg` no las abrí: quedaron registradas solo como fotografía. La fecha de nacimiento que trae la hoja de vida de CAN-B06 quedó solo como el tipo de dato y dónde está, sin su valor. El motor encontró 13 señales en el periodo; las de hojas de vida y autorizaciones las muestran `/criterio-talent:cv-check` y `/criterio-talent:privacy-check`.

# Las vacantes contra su plazo · Operadora Petrolera del Oriente (sintética) · periodo 2026-11

**Entidad:** Operadora Petrolera del Oriente (sintética) (1792876543001) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.4.0 · **Comando:** `vacancy-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-B1 · PO-01: abierta desde el 2026-09-15; la política da 30 días y el plazo venció el 2026-10-15 | — | Verónica Salazar | 32 | `20-vacantes/registro-vacantes.xlsx` fila 2 |
| 2 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-B4 · PO-04: abierta desde el 2026-10-01; la política da 30 días y el plazo venció el 2026-10-31 | — | Verónica Salazar | 16 | `20-vacantes/registro-vacantes.xlsx` fila 5 |

## El resultado

| Vacante | Perfil | Apertura | Plazo | Tope | Cierre | Días | Responsable |
|---|---|---|---|---|---|---|---|
| VAC-B1 | PO-01 | 2026-09-15 | 30 días | 2026-10-15 | — | 62 | Verónica Salazar |
| VAC-B2 | PO-03 | 2026-10-25 | 30 días | 2026-11-24 | — | 22 | Verónica Salazar |
| VAC-B3 | PO-02 | 2026-03-01 | 30 días | 2026-03-31 | 2026-04-10 | 40 | Verónica Salazar |
| VAC-B4 | PO-04 | 2026-10-01 | 30 días | 2026-10-31 | — | 46 | Verónica Salazar |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-vacantes/registro-vacantes.xlsx`

**Reloj:** no creé la tarea diaria porque esta sesión no tenía a nadie que diera el sí explícito que pide. Para correrlo a mano: `/criterio-talent:talent-wake`.

**Cuándo vuelvo:** sin reloj.

La corrida quedó registrada como `2026-11-16-talent-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.