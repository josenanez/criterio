# /criterio-finance:audit-pack 

El paquete del auditor de 2026-09 está calculado y la corrida quedó registrada. De los 5 requerimientos, 3 están respondidos con soporte y 2 siguen sin responder. Ninguno está vencido a la fecha de prueba, 2026-10-06.

Los términos (versión 1.6) ya estaban vigentes, así que no hizo falta aceptarlos de nuevo. Las preguntas del flujo quedaron con la respuesta sugerida, y la aceptación consta como José Francisco Ñáñez, 2026-10-06.

El paso 1 convirtió los 4 documentos de la carpeta de auditoría, sin ninguno ilegible. Todos los requerimientos ya estaban en la tabla del auditor (`pbc-2026-09.xlsx`), así que no hubo nada que extraer a la ficha.

# Paquete del auditor · Consultores del Pacífico Guatemalteco (sintéticos) · periodo 2026-09

**Entidad:** Consultores del Pacífico Guatemalteco (sintéticos) (71452362) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `audit-pack`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Requerimiento | Solicitud | Responsable | Vence | Estado | Respuesta |
|---|---|---|---|---|---|
| R-01 | Conciliaciones bancarias de septiembre | Andrés Paz | 2026-10-03 | respondido con soporte | `2026-09/50-auditoria/respuestas/R-01-respuesta.md` |
| R-02 | Auxiliar de cartera con antigüedad | Marta Ríos | 2026-10-03 | respondido con soporte | `2026-09/50-auditoria/respuestas/R-02-respuesta.md` |
| R-03 | Detalle de facturas emitidas | Lucía Mora | 2026-10-03 | respondido con soporte | `2026-09/50-auditoria/respuestas/R-03-respuesta.docx` |
| R-04 | Actas del comité de presupuesto | Sofía León | 2026-10-09 | sin responder | — |
| R-05 | Contratos de los proveedores principales | Jorge Vela | 2026-10-08 | sin responder | — |

El índice no mueve ni copia archivos: cita dónde está cada uno.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Es esta la carpeta de la entidad? → Sí: la única candidata, con 00-referencia/ y nueve periodos (sin respuesta; se tomó la sugerida)
- ¿Cuál es la entidad? → Consultores del Pacífico Guatemalteco (sintéticos), NIT 71452362, Guatemala, GTQ (del nombre de la carpeta y del NITEmisor de la FEL)
- ¿Qué marco contable adoptó la entidad? → NIIF para las PYMES, según el perfil de Guatemala (F-33); sin respuesta, se tomó la sugerida
- ¿Cuál es el periodo que se está cerrando? → 2026-09, el último con 10-contabilidad/
- ¿Qué cuentas cruzan las facturas? → Ventas 4135; compras 5135, 5145, 5195; IVA generado 2408; IVA descontable 2408 (las que sostienen las facturas del periodo)
- ¿Qué cuentas se concilian contra auxiliar y qué cuentas bancarias se esperan? → 1305 y 2205; bancos andino-15101 y pacifico-15102
- ¿Qué checklist se usa? → El de la organización, 00-referencia/checklist-cierre.csv
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (C-09 del checklist); festivos: no se dieron
- ¿Dónde se guarda el estado? → estado-finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Se marca la carpeta con _CRITERIO_FINANZAS.txt? → Sin respuesta explícita: no se marcó

## Fuentes

- Sin documentos citados.

El reporte está en `estado-finanzas/71452362-consultores-del-pacifico-guatemalteco-sinteticos/cierre/2026-09/reporte-audit-pack.md`. Lo que mostré arriba lo guardé en `corridas/salida-audit-pack.md` y la corrida quedó registrada con el id `2026-10-06-audit-pack-1`.