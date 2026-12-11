---
description: Todas las facturas electrónicas del periodo contra la contabilidad —no una muestra—: sin registro, registros sin factura, diferencias y duplicados
argument-hint: "[AAAA-MM] o vacío"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /einvoice-check — Facturas contra contabilidad

> **Where the configuration is:** `.criterio/finanzas/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-finance:finance-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-finance:finance-setup`, which records the acceptance: this command produces nothing without it.

Cada XML de `30-facturacion/` se procesa con la estructura oficial de su país —la de cada lector, con su fuente, está en **einvoice-matching**— y se cruza con los registros de las cuentas de ventas, compras e IVA de la configuración. Aplica **einvoice-matching**.

**En Honduras no hay XML** (decisión 0024): antes del cruce, cada factura de `30-facturacion/` que no esté en la ficha del cierre se convierte y se extrae a `invoices` aplicando **close-record**, con su CAI, su rango autorizado y su fecha límite de emisión:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" convertir --config <config> --caso <AAAA-MM>/30-facturacion
```

El motor valida esos datos y levanta `invoice_outside_authorization` en la factura recibida fuera de su autorización. En Paraguay la levanta desde el XML: la factura recibida emitida antes del inicio de la vigencia de su timbrado.

## Flow

Si una factura no se pudo procesar y la persona pregunta por qué, el motor la muestra campo por campo:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" factura --file <ruta del XML>
```

El cruce del periodo:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <AAAA-MM> --what einvoice-check
```

**El reporte lo escribe el motor**, en el formato común —encabezado, lo que hay que atender, el resultado, lo que no se pudo procesar, las preguntas que hiciste y las fuentes— y queda en `<estado>/cierre/<AAAA-MM>/reporte-einvoice-check.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras que el reporte no traiga.

**Sin opinión fiscal.** Clara no dice si un gasto es deducible, qué tarifa aplica ni cómo se trata una diferencia: lo que es criterio tributario queda como pregunta para la persona. Tampoco dice de memoria una tarifa, un plazo ni el valor de una unidad tributaria.

En Ecuador, los comprobantes que no son factura —notas, retenciones, guías— se identifican por su clave de acceso, y en Perú la nota de crédito, por su serie y número; sus valores no se cruzan en esta versión: el reporte los cuenta aparte.

## Leave the run recorded

Lo último, siempre. Escribe en `<estado>/corridas/salida-einvoice-check.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what einvoice-check \
    --salida <estado>/corridas/salida-einvoice-check.md \
    --caso <AAAA-MM> \
    --nota "facturas procesadas, cruzadas y señales"
```
