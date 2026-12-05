# /criterio-compliance:due-diligence 

Los plazos de la debida diligencia (`due_diligence`) no están en la configuración ni en ningún documento de la carpeta. Nadie podía darlos en esta sesión y no los tomé de la norma por mi cuenta. Por eso el reporte solo comparó la aprobación de las personas expuestas políticamente (PEP). La actualización, la consulta en listas y las alertas sin gestión quedaron sin comparar.

Los términos (versión 1.6) estaban vigentes y aceptados por José Francisco Ñáñez el 2026-10-06. Corrí el motor con `--today 2026-10-06`.

# La debida diligencia · Banco Andino · periodo 2026-10

**Entidad:** Banco Andino (900123456) · **Fecha de corte:** 2026-10-31 · **Procesado:** 2026-10-06 · **Agente:** Constanza, versión 2.0.0 · **Comando:** `due-diligence`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una persona expuesta políticamente no tiene la aprobación que pide la política (`pep_without_approval`) | Proveedor Cuatro (800001043) es una persona expuesta políticamente y no tiene la aprobación que pide la política | — | — | — | `50-diligencia/terceros.csv` fila 5 |

## El resultado

**Terceros:** 4 (alto: 1, bajo: 1, medio: 2) · **Personas expuestas políticamente:** 2 · **Alertas abiertas:** 2

Sin opinión jurídica ni calificación del tercero: los plazos son los que fijó la organización, y la decisión de vincular, mantener o reportar es de la persona.

## Lo que no se pudo procesar

- `50-diligencia/`: la configuración no trae los plazos de la debida diligencia (due_diligence): no se comparan

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-diligencia/terceros.csv`

La corrida quedó registrada como `2026-10-06-due-diligence-1`, con el texto completo en `estado-legal/900123456-banco-andino/corridas/salida-due-diligence.md`. Para comparar actualización, consulta en listas y alertas, la persona responsable debe fijar `update_months`, `screening_days` y `alert_days` en `due_diligence` de la configuración y volver a correr el comando.