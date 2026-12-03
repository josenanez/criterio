# /criterio-security:third-parties 

Los términos (versión 1.6) están vigentes y quedaron registrados a nombre de José Francisco Ñáñez, 2026-10-15. Dos de los cuatro terceros críticos tienen la evaluación de seguridad vencida o sin hacer.

# Los terceros críticos · Operador de Fibra del Pacífico Sintético · periodo 2026-10

**Fecha de corte:** 2026-10-15 · **Agente:** Alexis 2.0.1

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Evaluación vencida | **Mesa de Ayuda Externa**: la última evaluación es del 2025-09-30 y tocaba el 2026-09-30 | 15 | `00-referencia/terceros.csv` fila 4 · `30-terceros/evaluacion_mesa-de-ayuda-externa_2025-09-30.pdf, p. 1` |
| 2 | Sin ninguna evaluación | **Centro de Datos Alterno**: no hay ninguna evaluación registrada y el registro pide una cada 365 días | — | `00-referencia/terceros.csv` fila 6 |

## El resultado

| Tercero | Servicio | Crítico | Cada | Última evaluación | Resultado | Tocaba |
|---|---|---|---|---|---|---|
| Nube Andina Servicios | infraestructura en la nube | sí | 365 días | 2026-02-10 | sin hallazgos | 2027-02-10 |
| Pasarela de Pagos Sintética | procesamiento de pagos | sí | 365 días | 2025-11-20 | con observaciones | 2026-11-20 |
| Mesa de Ayuda Externa | soporte a usuarios | sí | 365 días | 2025-09-30 | sin hallazgos | 2026-09-30 |
| Papelería del Centro | insumos de oficina | no | 365 días | — | — | — |
| Centro de Datos Alterno | sitio de recuperación | sí | 365 días | — | — | — |

## Lo que no se pudo procesar

El motor excluyó tres archivos y no se abrieron: `00-referencia/credenciales-vpn.txt`, `10-controles/A.8.24_certificados/servidor-web.pem` y `90-continuidad/respaldo-correo-2026-06-20.zip`. Por nombre o extensión son credenciales, llaves o respaldos.

## Las preguntas que hizo

Tomé la respuesta sugerida para cada pregunta, porque la sesión era sin interfaz:
- Carpeta de la entidad: sí.
- Entidad (NIT 901999123, Colombia): sí.
- Periodo 2026-10: sí.
- Columnas reconocidas: sí.
- Carpeta de estado: sí.
- Términos 1.6: sí, a nombre de José Francisco Ñáñez, 2026-10-15.
- Marca `_CRITERIO_SEGURIDAD.txt` en la carpeta: sí.
- Tarea programada los días hábiles a las 7:00: no, porque no hubo un sí explícito.

## Fuentes

`00-referencia/terceros.csv` y `30-terceros/evaluacion_mesa-de-ayuda-externa_2025-09-30.pdf, p. 1`.

---
La corrida quedó registrada como `2026-10-15-third-parties-1`, con 8 hallazgos. El reporte está en `seguridad/2026-10/reporte-third-parties.md`. La salida completa está en `corridas/salida-third-parties.md`.

La Pasarela de Pagos Sintética aún no vence. Su evaluación tocaba el 2026-11-20 y tuvo observaciones.