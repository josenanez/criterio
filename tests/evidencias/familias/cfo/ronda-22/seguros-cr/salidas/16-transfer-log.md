# /criterio-budget:transfer-log 

# Traslados y sus actas · Aseguradora del Pacífico Central (sintética) · presupuesto 2026, corte 2026-09

**Entidad:** Aseguradora del Pacífico Central (sintética) (3101516239) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 2.4.2 · **Aprueba:** Gerencia financiera · **Comando:** `transfer-log`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un traslado o una modificación no tiene el acta que lo aprueba (`transfer_without_approval`) | Operaciones · Transporte: cambió 5.280.000,00 entre la versión 1 y la 2 sin acta que lo apruebe | 5.280.000,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` · `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.csv` |
| 2 | Un traslado o una modificación no tiene el acta que lo aprueba (`transfer_without_approval`) | Tecnología · Licencias: cambió -5.280.000,00 entre la versión 1 y la 2 sin acta que lo apruebe | -5.280.000,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` · `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.csv` |

## El resultado

| Versión | Área | Línea | Valor | Tipo | Acta | Estado |
|---|---|---|---|---|---|---|
| `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` | Comercial | Eventos | 3.300.000,00 | traslado | `presupuesto-2026/40-actas/acta-05-traslado.docx` | con acta |
| `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` | Comercial | Publicidad | -3.300.000,00 | traslado | `presupuesto-2026/40-actas/acta-05-traslado.docx` | con acta |
| `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` | Operaciones | Transporte | 5.280.000,00 | traslado | — | sin acta |
| `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` | Tecnología | Licencias | -5.280.000,00 | traslado | — | sin acta |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la versión aprobada? → La más reciente de 10-aprobado/ (v2, 2026-06-30); el acta 01 aprueba la v1 y el acta 05 el traslado que la origina
- ¿Quién es el responsable de cada área? → No encontrado en los documentos
- ¿Fechas del comité de presupuesto? → No encontradas; el acta 06 solo dice «el próximo comité»

## Fuentes

- `presupuesto-2026/10-aprobado/presupuesto-2026-v1-2026-01-15.csv`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`

La corrida quedó registrada como `2026-10-06-transfer-log-1`. Hay dos cosas que no coinciden con lo que pedía el comando:

- **Términos:** ya estaban vigentes y aceptados (versión 2.4.2), así que no registré ninguna aceptación nueva a nombre de José Francisco Ñáñez.
- **Fecha:** la sesión corre con fecha real 2026-12-17. Usé `--today 2026-10-06` solo donde el comando lo aceptó. `convertir` y `terminos` no mostraron efecto de la fecha, y no pasé `--today` a `convertir`.