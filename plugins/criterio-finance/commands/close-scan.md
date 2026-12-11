---
description: Procesa lo que cambió en el periodo, actualiza la ficha del cierre y dice qué señales nuevas aparecieron
argument-hint: "[AAAA-MM] o vacío para el periodo configurado"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
---

# /close-scan — Lo que cambió en el periodo

> **Where the configuration is:** `.criterio/finanzas/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-finance:finance-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-finance:finance-setup`, which records the acceptance: this command produces nothing without it.

El barrido del periodo. Solo se reprocesa lo que cambió: el inventario guarda la huella de cada archivo y dice cuál es nuevo, cuál cambió y cuál se borró.

## Flow

**1. El inventario**, contra el de la corrida anterior. Aplica **finance-intake**:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" inventario --config <config>
```

Reporta en dos líneas qué es nuevo, qué cambió y qué está fuera de su lugar, con el destino sugerido. No muevas nada.

**2. Lo que solo trae un documento escrito.** Si entre lo nuevo hay un correo, un informe o un acta que declara el estado del cierre, o un requerimiento del auditor que llegó en Word o PDF, conviértelo y extráelo a la ficha aplicando **close-record**:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" convertir --config <config> --caso <parte de la ruta, por ejemplo 2026-09/50-auditoria>
```

Las tablas —balance, mayor, extractos, auxiliares, checklist, índice del auditor— y las facturas electrónicas en XML **no se extraen**: las procesa el motor directamente. **La excepción es Honduras**, que no tiene un esquema de factura: cada factura nueva o cambiada de `30-facturacion/` se convierte y se extrae a `invoices` de la ficha aplicando **close-record** y **einvoice-matching**, con su CAI, su rango autorizado y su fecha límite de emisión (decisión 0024).

**3. Calcula y muestra:**

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" compute --config <config> --period <AAAA-MM>
```

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <AAAA-MM> --what close-scan
```

**El reporte lo escribe el motor**, en el formato común —encabezado, lo que hay que atender, el resultado, lo que no se pudo procesar, las preguntas que hiciste y las fuentes— y queda en `<estado>/cierre/<AAAA-MM>/reporte-close-scan.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras que el reporte no traiga. Antes del reporte, una línea: cuántos archivos nuevos o cambiados y cuántas señales nuevas respecto de la corrida anterior.

## Leave the run recorded

Lo último, siempre. Escribe en `<estado>/corridas/salida-close-scan.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what close-scan \
    --salida <estado>/corridas/salida-close-scan.md \
    --caso <AAAA-MM> \
    --nota "cuántos archivos nuevos o cambiados, cuántas señales"
```
