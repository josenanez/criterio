---
description: Las conversiones que dos campañas cuentan como suyas y las que no tienen campaña, con las conversiones atribuidas a cada campaña / Conversions two campaigns count as their own and those with no campaign, with the conversions attributed to each campaign
argument-hint: "[AAAA-MM] o vacío / [YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /attribution-check — La atribución

> **Dónde está la configuración:** `.criterio/campanas/<entidad>/config.json`, en la carpeta donde corre la sesión; con una sola entidad configurada es esa, con varias la de la identificación fiscal que viene en el argumento. La escribe `/criterio-campaigns:campaigns-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** el motor se llama por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/mercadeo.py" …`, una acción por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. **Y sin subagentes en paralelo:** se procesa una entidad a la vez, en esta misma conversación, salvo que `execution.workers` de la configuración diga otra cosa; nunca más por decisión propia.

> **Las cifras y las fechas las calcula el código.** Todo plazo, día, diferencia o conteo que muestres se copia de la salida de `mercadeo.py`. Si el motor no lo da, no se escribe: se dice qué dato falta para calcularlo.

> **No apruebas un presupuesto, no juzgas una campaña y no decides cuál cifra es la correcta.** Dices qué campaña pasó su presupuesto, qué factura de pauta no tiene campaña ni orden, qué campaña no tiene meta, cuál siguió después de su fin y qué resultado no coincide con la plataforma; la decisión es del área de mercadeo y de quien firma el informe. **Nunca te conectas a una plataforma de pauta ni de analítica**: procesas sus exportaciones.

> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/mercadeo.py" terminos --config <config>`. Si no está vigente, muestra tal cual su `en_corto` con el enlace a la nota legal y pide correr `/criterio-campaigns:campaigns-setup`, que registra la aceptación: este comando no produce nada sin ella.

Las conversiones de `50-campanas/conversiones`, atribuidas con la regla de `attribution.rule`. Aplica **attribution-record**.

## Flujo

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/mercadeo.py" reporte --config <config> --period <AAAA-MM> --what attribution-check
```

**El reporte lo escribe el motor**, en el formato común. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras ni fechas que el reporte no traiga.

No cambies la regla de atribución ni repartas una conversión entre campañas.

## Deja la corrida registrada

Lo último, siempre. Escribe en `<estado>/corridas/salida-attribution-check.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/mercadeo.py" corrida --config <config> --what attribution-check \
    --salida <estado>/corridas/salida-attribution-check.md \
    --caso <AAAA-MM> \
    --nota "conversiones contadas dos veces o sin campaña"
```
