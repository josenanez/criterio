---
description: Cada beneficio del caso de negocio contra lo medido: los vencidos sin medición y los medidos por debajo de su meta / Each benefit in the business case against what was measured: those overdue without measurement and those measured below target
argument-hint: "<código del proyecto> o 'portafolio' para el consolidado / <project code> or 'portafolio' for the consolidated view"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*), Bash(mv -n:*)
model: sonnet
---

# /benefits-check — Los beneficios del caso de negocio

> **Dónde está la configuración:** `.criterio/portafolio/config.json`, en la carpeta donde corre la sesión. La escribe `/criterio-portfolio:portfolio-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** los scripts se llaman por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/…"`, uno por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. Un comando compuesto o un script buscado por el disco pide una aprobación cada vez, y en un barrido eso son cientos. **Y sin subagentes en paralelo:** se leen hasta `execution.workers` proyectos a la vez según la configuración —1 si no lo dice, que es uno tras otro en esta misma conversación—; nunca más por decisión propia. El arnés cuenta los subagentes de cada corrida y marca la que se exceda.
> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/portafolio.py" terminos --config <config>`. Si no está vigente —falta, es de otra versión de la familia o el texto de los términos cambió—, muestra tal cual su `en_corto` con el enlace a la nota legal, pide un sí explícito y regístralo con `portafolio.py aceptar --config <config> --por "<nombre>"`, que deja el comprobante en Markdown y PDF. Sin eso, responde preguntas pero no generes el informe.
> Abre declarando de qué documentos sale y de cuándo. Cierra con el pie de rigor.

## Antes de leer nada

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/portafolio.py" corrida-inicio --state <estado>
```

Marca el arranque para que **el tiempo lo mida la corrida**. Un tiempo que alguien escribe al final es un recuerdo, no una medición.

## Invocación

```
/benefits-check PRY-014
/benefits-check portafolio
```

## Flujo

**Primero, que la ficha traiga los beneficios.** Aplica **benefits-realization**: de cada caso de negocio, cada beneficio con su meta y su fecha; de cada medición posterior, lo que se midió. Cada valor con su cita. Si el caso de negocio no trae metas medibles, va `not_found` y se dice.

**Después, recalcula.**

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/portafolio.py" compute --state <estado> --config <config>
```

Toda cifra —meta, medido, porcentaje, días— se copia de esa salida. Un beneficio vencido sin medición es `benefit_unmeasured`; medido por debajo de su meta, `benefit_below_target`.

**Sin juicio sobre el caso de negocio.** No digas si el beneficio era alcanzable ni propongas otra meta: la persona decide si el proyecto sigue, se ajusta o se cierra.

## Deja la corrida registrada

Lo último, siempre. Antes de correrlo, escribe en `<estado>/corridas/salida-<qué>.md` **lo que le mostraste a la persona, tal cual y entero**: es lo que la corrida guarda como evidencia y lo que Rostrum muestra en la página de esa corrida. Sin ese archivo la corrida registra las cifras y declara que el resultado se quedó en la conversación.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/portafolio.py" corrida --state <estado> --what benefits-check \
    --salida <estado>/corridas/salida-benefits-check.md \
    --caso <código del proyecto> \
    --nota "beneficios vencidos sin medición o por debajo de su meta"
```

Sin esto la corrida no se puede compartir ni comparar, y cualquier estadística sobre ella tendría que teclearla una persona — que es medir su transcripción y no la corrida. `corrida` deja `<estado>/corridas/<fecha>-benefits-check.md`: cuánto tardó, sobre cuántos casos, qué señales estaban abiertas, y la nota.
