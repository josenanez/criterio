# /criterio-finance:einvoice-check 

Cruce de facturas del periodo 2026-09 (fecha de prueba 2026-10-06). Hay una señal por atender: un documento de compras sin factura electrónica.

# Facturas electrónicas · Operadora de Vaca Muerta Sintética · periodo 2026-09

**Entidad:** Operadora de Vaca Muerta Sintética (30717331598) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `einvoice-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un registro que la necesita no tiene factura electrónica que lo soporte (`recorded_without_einvoice`) | documento 00002-00000202 en las cuentas de compras por 11.882.500,00 sin factura electrónica en recibidas/ | 11.882.500,00 | — | — | `2026-09/10-contabilidad/libro-mayor.xlsx` fila 56 · fila 57 |

## El resultado

16 facturas y notas electrónicas procesadas · 16 cruzadas con su registro · 0 identificadas solo por la clave de acceso · 0 líneas de ventas o compras sin número de documento.

Sin opinión fiscal: lo que es criterio tributario queda como pregunta para la persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Es esta la carpeta de la entidad? → Sí: finanzas/30717331598-operadora-de-vaca-muerta-sintetica (única candidata)
- Entidad, identificación fiscal, país y moneda → Operadora de Vaca Muerta Sintética · CUIT 30717331598 · Argentina · ARS
- Marco contable → No sé: ningún documento lo declara; en Argentina la entidad elige entre NIIF, NIIF para las PYMES o normas de la FACPCE (F-26)
- ¿Qué periodo se está cerrando? → 2026-09, el último con 10-contabilidad/
- Cuentas que cruzan las facturas → Ventas 4135; compras 5135, 5145, 5195; IVA 2408
- Cuentas que se concilian y bancos → 1305 y 2205; andino-17301 y pacifico-17302
- Checklist → El de la organización
- Quién aprueba el cierre y festivos → Sofía León; festivos: ninguno a mano
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-06

## Fuentes

- `2026-09/10-contabilidad/libro-mayor.xlsx`
- Fuentes técnicas: F-24, F-25

---
La corrida quedó registrada como `2026-10-06-einvoice-check-1`. La salida completa está en `estado-finanzas/30717331598-operadora-de-vaca-muerta-sintetica/corridas/salida-einvoice-check.md`.

**Qué se hizo:**
- **Términos:** estaban vigentes (versión 1.6, aceptados por José Francisco Ñáñez el 2026-10-06), así que no hubo que registrarlos de nuevo.
- **Honduras:** no aplica, porque la entidad es argentina. No se corrió `convertir`.
- **Fecha de prueba:** `--today 2026-10-06` se pasó al reporte y a la corrida. `terminos` también lo recibió.