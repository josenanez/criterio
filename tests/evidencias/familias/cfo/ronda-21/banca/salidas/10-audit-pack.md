# /criterio-finance:audit-pack 

Paquete del auditor de 2026-09 listo para Banco Andino. Hay 5 requerimientos: 3 respondidos con soporte y 2 sin responder, ninguno vencido.

# Paquete del auditor · Banco Andino · periodo 2026-09

**Entidad:** Banco Andino (900123456) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 2.2.0 · **Aprueba:** Contralor · **Comando:** `audit-pack`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Requerimiento | Solicitud | Responsable | Vence | Estado | Respuesta |
|---|---|---|---|---|---|
| R-01 | Conciliaciones bancarias de septiembre | Andrés Paz | 2026-10-03 | respondido con soporte | `2026-09/50-auditoria/respuestas/R-01-respuesta.docx` |
| R-02 | Auxiliar de cartera con antigüedad | Marta Ríos | 2026-10-03 | respondido con soporte | `2026-09/50-auditoria/respuestas/R-02-respuesta.docx` |
| R-03 | Detalle de facturas emitidas | Lucía Mora | 2026-10-03 | respondido con soporte | `2026-09/50-auditoria/respuestas/R-03-respuesta.docx` |
| R-04 | Actas del comité de presupuesto | Sofía León | 2026-10-09 | sin responder | — |
| R-05 | Contratos de los proveedores principales | Jorge Vela | 2026-10-08 | sin responder | — |

El índice no mueve ni copia archivos: cita dónde está cada uno.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la carpeta de documentos? → finanzas/900123456-banco-andino (única candidata)
- ¿Entidad, país, moneda y marco contable? → Banco Andino, 900123456, CO, COP, grupo 1 (propuesta por defecto)
- ¿Cuál es el periodo que se está cerrando? → 2026-09 (último con 10-contabilidad)
- ¿Con qué cuentas se cruzan las facturas? → ventas 4135; compras 5135, 5145, 5195; IVA 2408 (las que salen de los datos)
- ¿Cuentas conciliadas contra auxiliar, bancos y transitorias? → 1305, 2205; bancos andino-1101 y pacifico-1102; transitoria 2905
- ¿Checklist? → checklist-cierre.xlsx de la organización, sin aprobar hasta que una persona lo apruebe
- ¿Quién aprueba el cierre y qué festivos? → Contralor; festivo 2026-10-12
- ¿Dónde se guarda el estado? → estado-finanzas/900123456-banco-andino
- ¿Se acepta la versión 1.6 de los términos? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Se deja la marca _CRITERIO_FINANZAS.txt? → Sí (respuesta sugerida)

## Fuentes

- Sin documentos citados.

---
- **Términos:** ya estaban vigentes, así que no pedí aceptarlos de nuevo.
- **Conversión:** no hizo falta. La tabla de requerimientos ya es un CSV y no llegó ninguna solicitud en Word, PDF o correo.
- **Corrida:** quedó registrada como `2026-10-06-audit-pack-1`. Lo mostrado está en `corridas/salida-audit-pack.md`.