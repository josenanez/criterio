# /criterio-budget:transfer-log 

Las tres actas de `40-actas/` ya estaban en la ficha, así que no registré movimientos nuevos. El único cambio entre versiones del presupuesto es un traslado y tiene su acta. No hay actas sin cambio aplicado.

# Traslados y sus actas · Operadora de Vaca Muerta Sintética · presupuesto 2026, corte 2026-09

**Entidad:** Operadora de Vaca Muerta Sintética (30717331598) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `transfer-log`

## Lo que hay que atender

Nada abierto en lo que procesa este comando.

## El resultado

| Versión | Área | Línea | Valor | Tipo | Acta | Estado |
|---|---|---|---|---|---|---|
| `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` | Comercial | Eventos | 10.500.000,00 | traslado | `presupuesto-2026/40-actas/acta-05-traslado.docx` | con acta |
| `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` | Comercial | Publicidad | -10.500.000,00 | traslado | `presupuesto-2026/40-actas/acta-05-traslado.docx` | con acta |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la entidad y el año presupuestal? → Operadora de Vaca Muerta Sintética, CUIT 30717331598; presupuesto 2026 (de la configuración de Clara y de presupuesto-2026/)
- ¿Cuál es la versión aprobada? → La vigente es la más reciente de 10-aprobado/ (v2, 2026-06-30); la v1 la aprueba el acta 01 del 2026-01-20 y el traslado el acta 05 del 2026-06-28
- ¿Áreas y responsables? → Áreas del mapeo: Administración, Comercial, Tecnología, Operaciones, Personal; responsables no declarados en los documentos
- ¿Mapeo de cuentas a líneas? → 00-referencia/mapeo-presupuesto.csv
- ¿Umbrales? → Los del ejemplo: desviación 10 %, comprometido 95 %, proyección vencida a los 45 días (configuración, no norma)
- ¿Fechas del comité? → No hay una próxima fecha en los documentos; el último comité fue el 2026-09-10 (acta 06)
- ¿Fichas PMO? → estado-pmo/records (PRY-310.json)
- ¿Dónde guardo el estado? → estado-finanzas/30717331598-operadora-de-vaca-muerta-sintetica (el mismo de Clara)
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Marco la carpeta? → Ya estaba marcada con _CRITERIO_FINANZAS.txt desde el setup de Clara; no se vuelve a marcar

## Fuentes

- Sin documentos citados.

---
La corrida quedó registrada como `2026-10-06-transfer-log-1`. La salida completa está en `estado-finanzas/30717331598-operadora-de-vaca-muerta-sintetica/corridas/salida-transfer-log.md`.