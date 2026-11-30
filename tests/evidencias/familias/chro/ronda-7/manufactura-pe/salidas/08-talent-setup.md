# /criterio-talent:talent-setup talento/20608765432-ensambladora-del-callao-sintetica

Cándido quedó configurado para la Ensambladora del Callao Sintética (RUC 20608765432) y ya corrió la primera ficha. La configuración está en `.criterio/seleccion/20608765432/config.json`. El comprobante de los términos, aceptados por José Francisco Ñáñez el 2026-11-16, quedó en `.criterio/terminos/aceptacion-criterio-talent-1.2.0-2026-11-16.md` y en su `.pdf`.

- **Plazo de cobertura:** 30 días, y conservación de datos de 120 días, ambos de la política de selección (sección «Plazos»).
- **Lo que la política prohíbe pedir:** edad, sexo, estado civil, fotografía y apariencia.
- **Entidad, periodo y estándar:** los tomé de la configuración de Norma. Periodo 2026-11 y estándar O*NET.
- **Rostrum:** no se publica.
- **Marca:** no volví a marcar la carpeta porque ya tenía `_CRITERIO_TALENTO.txt`.
- **Columnas:** el motor reconoció todas las cabeceras de vacantes, autorizaciones, ATS y base interna.

Procesé 29 documentos de 10 candidatos en VAC-81, VAC-82 y VAC-83. No abrí las imágenes `foto.jpg` de CAN-802 y CAN-806: en la ficha quedan solo como «fotografía» y dónde están. Lo mismo con la fecha de nacimiento que trae la hoja de vida de CAN-806: se registra el tipo de dato y dónde, nunca su valor. El motor encontró 13 señales en total; el reporte de abajo trae solo las 2 de vacantes. Las demás tocan soportes, fechas de empleo, autorizaciones y conservación de datos, y las detallan `/criterio-talent:cv-check` y `/criterio-talent:privacy-check`.

# Las vacantes contra su plazo · Ensambladora del Callao Sintética · periodo 2026-11

**Entidad:** Ensambladora del Callao Sintética (20608765432) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.2.0 · **Comando:** `vacancy-status`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-81 · PM-01: abierta desde el 2026-09-15; la política da 30 días y el plazo venció el 2026-10-15 | — | Rocío Huamán | 32 | `20-vacantes/registro-vacantes.xlsx` fila 2 |
| 2 | Una vacante sigue abierta después del plazo de cobertura de la política (`vacancy_past_target`) | VAC-84 · PM-04: abierta desde el 2026-10-01; la política da 30 días y el plazo venció el 2026-10-31 | — | Rocío Huamán | 16 | `20-vacantes/registro-vacantes.xlsx` fila 5 |

## El resultado

| Vacante | Perfil | Apertura | Plazo | Tope | Cierre | Días | Responsable |
|---|---|---|---|---|---|---|---|
| VAC-81 | PM-01 | 2026-09-15 | 30 días | 2026-10-15 | — | 62 | Rocío Huamán |
| VAC-82 | PM-03 | 2026-10-25 | 30 días | 2026-11-24 | — | 22 | Rocío Huamán |
| VAC-83 | PM-02 | 2026-03-01 | 30 días | 2026-03-31 | 2026-04-10 | 40 | Rocío Huamán |
| VAC-84 | PM-04 | 2026-10-01 | 30 días | 2026-10-31 | — | 46 | Rocío Huamán |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-vacantes/registro-vacantes.xlsx`

---

**Cuándo vuelvo:** no hay revisión diaria programada, porque crearla requiere un sí explícito y en esta prueba nadie lo dio. Para correrlo a mano: `/criterio-talent:talent-wake`.

La corrida quedó registrada como `2026-11-16-talent-setup-1`. Lo que mostré está en `estado-talento/20608765432-ensambladora-del-callao-sintetica/corridas/salida-talent-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.