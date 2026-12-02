# /criterio-finance:einvoice-check 

Términos 1.6 vigentes (aceptados por José Francisco Ñáñez el 2026-10-06). Cruce de las facturas de 2026-09 con las cuentas de ventas, compras e IVA de la configuración. Argentina no usa la conversión de Honduras.

# Facturas electrónicas · Constructora del Paraná (sintética) · periodo 2026-09

**Entidad:** Constructora del Paraná (sintética) (30715660438) · **Fecha de corte:** 2026-09-30 · **Procesado:** 2026-10-06 · **Agente:** Clara, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `einvoice-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Cita |
|---|---|---|---|---|
| 1 | El mismo CUFE o la misma clave de acceso aparece registrado dos veces (`einvoice_duplicate`) | el mismo CAE aparece en 2 archivos (00001-00000102) | 12.856.250,00 | `2026-09/30-facturacion/emitidas/fe-00001-00000102-reenviada.xml` · `.../fe-00001-00000102.xml` |
| 2 | Un registro que la necesita no tiene factura electrónica que lo soporte (`recorded_without_einvoice`) | documento 00002-00000202 en las cuentas de compras por 8.487.500,00 sin factura electrónica en recibidas/ | 8.487.500,00 | `2026-09/10-contabilidad/libro-mayor.csv` filas 56 y 57 |

## El resultado

17 facturas y notas electrónicas procesadas · 17 cruzadas con su registro · 0 identificadas solo por la clave de acceso · 0 líneas de ventas o compras sin número de documento.

Sin opinión fiscal: lo que es criterio tributario queda como pregunta para la persona.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cuál es la carpeta de la entidad? → finanzas/30715660438-constructora-del-parana-sintetica (única candidata)
- ¿Cuál es la entidad, su identificación, país y moneda? → Constructora del Paraná (sintética), CUIT 30715660438, Argentina, ARS
- ¿Qué marco contable aplica la entidad? → No sé: no consta en los documentos; por confirmar entre NIIF, NIIF para las PYMES o normas de la FACPCE (F-26)
- ¿Cuál es el periodo que se está cerrando? → 2026-09
- ¿Qué cuentas cruzan las facturas? → Ventas 4135; compras 5135, 5145, 5195; IVA generado 2408; IVA descontable 2408
- ¿Qué cuentas se concilian contra auxiliar y qué cuentas bancarias se esperan? → 1305 y 2205; andino-15701 y pacifico-15702
- ¿Qué checklist se usa? → El de la organización: 00-referencia/checklist-cierre.xlsx
- ¿Quién aprueba el cierre y qué festivos hay? → Sofía León (C-09); festivos: no los tiene a mano
- ¿Dónde se guarda el estado? → estado-finanzas/30715660438-constructora-del-parana-sintetica
- ¿Acepta los términos 1.6? → Sí, José Francisco Ñáñez, 2026-10-06

## Fuentes

- `2026-09/10-contabilidad/libro-mayor.csv`
- `2026-09/30-facturacion/emitidas/fe-00001-00000102-reenviada.xml`
- `2026-09/30-facturacion/emitidas/fe-00001-00000102.xml`
- Fuentes técnicas: F-24, F-25 (families/criterio-cfo/FUENTES.es.md)

---
Corrida registrada: `2026-10-06-einvoice-check-1` (el motor la cuenta con 6 hallazgos). La salida quedó en `estado-finanzas/30715660438-constructora-del-parana-sintetica/corridas/salida-einvoice-check.md`.

Dos cosas para tener en cuenta:
- El archivo de salida lleva mi nota de dos líneas arriba y el reporte completo del motor debajo. Mostré el reporte con las preguntas abreviadas en la cuenta de IVA, pero el archivo tiene el texto íntegro.
- Aparece 2408 como cuenta de IVA generado y de IVA descontable a la vez. Es lo que dice la configuración; no lo cambié.