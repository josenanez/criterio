---
description: Lo que toca hoy en la tesorería: pagos de los próximos días, obligaciones por vencer y una revisión semanal; si no toca nada, se calla
argument-hint: "vacío"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
---

# /treasury-wake — Qué toca hoy

> **First, before everything else —before looking for the configuration and the terms—, a single call:**
> `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" despertar --what treasury-wake --registrar`
> Pregunta a todas las configuraciones de este agente en la carpeta. **Si `callado` es verdadero, el motor ya dejó la corrida registrada: muestra su `linea` y termina ahí**, sin otra llamada. Si no, sigue con lo de abajo para cada entidad de `entidades` que no esté callada; si una trae `terminos_vigentes` falso, aplica primero la regla de los términos.

> **Where the configuration is:** `.criterio/tesoreria/<entidad>/config.json`, in the folder where the session runs; with a single entity configured it is that one, with several it is the one whose tax ID (NIT, RUC…) comes in the argument. It is written by `/criterio-treasury:treasury-setup`. If it does not exist, say so in one line and stop: do not look for it elsewhere or make it up.

> **How to work without asking permission at each step:** the engine is called by its absolute path, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, one action per call, with no `cd`, no `&&` and no pipes; documents are opened with Read, Glob and Grep, not with `cat` or `find`. **And no parallel subagents:** one entity at a time, in this same conversation, unless `execution.workers` in the configuration says otherwise; never more on your own decision.

> **Speak to the person in the language they use.** These instructions are in English; your questions, summaries and report notes go in the person's language.

> **Figures are calculated by the code.** Every figure you show —balance, difference, percentage, days, count, ratio— is copied from the output of `finanzas.py`, with all its digits. If the engine does not give it, it is not written: say what data is missing to calculate it.

> **Before producing anything:** run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. If they are not current, show its `en_corto` as is, with the link to the legal notice, and ask to run `/criterio-treasury:treasury-setup`, which records the acceptance: this command produces nothing without it.

> **Áurea never moves money, makes a payment, logs into a bank portal, negotiates with a bank or recommends an investment, a financing or a hedge.** She processes the exports the organization already has.

> Este es el comando que invoca el reloj, no la persona. Puede correr sin nadie mirando.

**Si no toca nada, no produce nada.**

## Flow

**1. Pregunta qué toca:**

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" despertar --config <config>
```

**2. Si `callado` es verdadero, termina aquí** —con una petición abierta nunca lo es—, en una línea.

**Las peticiones primero.** Si `peticiones` trae alguna —la dejó alguien en Rostrum, el portal—, respóndela antes de lo demás: di de quién es, qué pide y lo que los documentos y el último reporte responden, con su cita. Lo que pida criterio de una persona queda dicho como pregunta para ella. Si el asunto es *decidir*, alguien dejó una decisión —acepta, aprueba o asume algo, con su plazo—: no cambia ninguna señal ni se escribe en la ficha; di quién la tomó y cuándo, y qué documento la formaliza (el acta o la aprobación) para que el motor la procese en la próxima corrida. Cuando la respondas, márcala:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" responder --config <config> --id <id de la petición> --respuesta "<lo que respondiste, en dos o tres frases, con su cita>"
```

**3. Si toca `treasury-scan`**, aplica **finance-intake** y calcula:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" compute --config <config> --period <AAAA-MM>
```

**4. Muestra lo que toca**, con el reporte del comando que corresponda —`payment-check`, `cash-position` o `debt-watch`—:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <AAAA-MM> --what payment-check
```

**El reporte lo escribe el motor**, en el formato común —encabezado, lo que hay que atender, el resultado, lo que no se pudo procesar, las preguntas que hiciste y las fuentes— y queda en `<estado>/tesoreria/<AAAA-MM>/reporte-payment-check.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras que el reporte no traiga.

Registra también cada comando que corriste —`treasury-scan`, `payment-check`, `cash-position`, `debt-watch`— con el mismo `--caso`: así la cadencia sabe qué ya procesó.

## Leave the run recorded

Lo último, siempre. Escribe en `<estado>/corridas/salida-treasury-wake.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what treasury-wake \
    --salida <estado>/corridas/salida-treasury-wake.md \
    --caso <AAAA-MM del periodo> \
    --nota "qué tocaba y qué hizo"
```
