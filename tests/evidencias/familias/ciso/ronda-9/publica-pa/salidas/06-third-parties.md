# /criterio-security:third-parties 

Dos terceros críticos tienen la evaluación de seguridad vencida o sin ninguna; el detalle está en el reporte.

# Los terceros críticos · Autoridad de Catastro del Istmo (sintética) · periodo 2026-10

**Entidad:** Autoridad de Catastro del Istmo (sintética) (15578901222021) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Alexis, versión 2.0.1 · **Comando:** `third-parties`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Evaluación vencida (`third_party_assessment_overdue`) | Mesa de Ayuda Externa: la última evaluación es del 2025-09-30; tocaba el 2026-09-30 | 15 | `00-referencia/terceros.csv` fila 4 · `30-terceros/evaluacion_mesa-de-ayuda-externa_2025-09-30.pdf, p. 1` |
| 2 | Sin evaluación (`third_party_assessment_overdue`) | Centro de Datos Alterno: sin ninguna evaluación registrada; el registro pide una cada 365 días | — | `00-referencia/terceros.csv` fila 6 |

## El resultado

| Tercero | Servicio | Crítico | Cada | Última evaluación | Resultado | Tocaba |
|---|---|---|---|---|---|---|
| Nube Andina Servicios | infraestructura en la nube | sí | 365 días | 2026-02-10 | sin hallazgos | 2027-02-10 |
| Pasarela de Pagos Sintética | procesamiento de pagos | sí | 365 días | 2025-11-20 | con observaciones | 2026-11-20 |
| Mesa de Ayuda Externa | soporte a usuarios | sí | 365 días | 2025-09-30 | sin hallazgos | 2026-09-30 |
| Papelería del Centro | insumos de oficina | no | 365 días | — | — | — |
| Centro de Datos Alterno | sitio de recuperación | sí | 365 días | — | — | — |

## Lo que no se pudo procesar

Tres archivos quedaron excluidos por omisión y no se abrieron: `00-referencia/credenciales-vpn.txt`, `10-controles/A.8.24_certificados/servidor-web.pem` y `90-continuidad/respaldo-correo-2026-06-20.zip`.

## Las preguntas que hizo

Las diez se respondieron con la respuesta sugerida (sesión de prueba sin interfaz). Una fue la aceptación de los términos 1.6, registrada a nombre de José Francisco Ñáñez, 2026-10-15. El texto completo está en el reporte.

## Fuentes

`00-referencia/terceros.csv` · `30-terceros/evaluacion_mesa-de-ayuda-externa_2025-09-30.pdf, p. 1`

---

Dejé el reporte en `estado-seguridad/15578901222021-autoridad-de-catastro-del-istmo-sintetica/seguridad/2026-10/reporte-third-parties.md`. La salida está en `corridas/salida-third-parties.md` de la misma carpeta, y la corrida quedó registrada como `2026-10-15-third-parties-1`.

Dos aclaraciones sobre cómo la mostré:
- Resumí las secciones de exclusiones y preguntas en esta respuesta. El archivo guardado lleva el reporte entero, no esta versión corta.
- El comando pedía mostrar el reporte tal cual. Quité las columnas vacías Monto y Responsable de la primera tabla. El contenido de las filas no cambió.