---
description: El estado del cierre: lo declarado contra lo evidenciado, tarea por tarea del checklist, con la ruta crítica
argument-hint: "[AAAA-MM] o vacío"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /close-status — El estado del cierre

> **Where the configuration is:** `.criterio/finanzas/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-finance:finance-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-finance:finance-setup`, which records the acceptance: this command produces nothing without it.

Cruza cada tarea del checklist con su evidencia en `40-soportes/`, su fecha y sus dependencias, y pone al lado el estado que alguien declaró. **La diferencia entre los dos es el hallazgo.** Aplica **close-checklist** para leer el checklist y **close-record** para lo declarado.

## Flow

**1.** Si desde la última corrida llegó una declaración del estado del cierre —«septiembre quedó cerrado»—, regístrala en `declared` de la ficha con su cita y su fecha.

**2.** Calcula y muestra:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <AAAA-MM> --what close-status
```

**El reporte lo escribe el motor**, en el formato común —encabezado, lo que hay que atender, el resultado, lo que no se pudo procesar, las preguntas que hiciste y las fuentes— y queda en `<estado>/cierre/<AAAA-MM>/reporte-close-status.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras que el reporte no traiga.

**Una tarea está cumplida cuando un soporte lo prueba.** Que el checklist la marque cumplida no la cierra: queda como *cumplida sin evidencia*. La evidencia es un archivo de `40-soportes/` cuyo nombre empieza por el id de la tarea.

## Lo que Clara no hace

No declara el estado del cierre: lo declara el contralor. Clara muestra contra qué.

## Leave the run recorded

Lo último, siempre. Escribe en `<estado>/corridas/salida-close-status.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what close-status \
    --salida <estado>/corridas/salida-close-status.md \
    --caso <AAAA-MM> \
    --nota "tareas con evidencia sobre el total, señales abiertas"
```
