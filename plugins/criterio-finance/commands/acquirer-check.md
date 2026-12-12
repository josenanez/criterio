---
description: Las ventas con tarjeta y por pasarela contra la liquidación del adquirente: lo que no se liquidó, el neto que no cuadra y la comisión sobre la tarifa pactada / Card and payment-gateway sales against the acquirer's settlement: what was not settled, the net that does not tie and the fee above the agreed rate
argument-hint: "[AAAA-MM] o vacío / [YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /acquirer-check — Liquidaciones de adquirentes

> **Dónde está la configuración:** `.criterio/finanzas/<entidad>/config.json`, en la carpeta donde corre la sesión; con una sola entidad configurada es esa, con varias la del NIT o RUC que viene en el argumento. La escribe `/criterio-finance:finance-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** el motor se llama por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, una acción por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. **Y sin subagentes en paralelo:** se procesa una entidad a la vez, en esta misma conversación, salvo que `execution.workers` de la configuración diga otra cosa; nunca más por decisión propia.

> **Las cifras las calcula el código.** Toda cifra que muestres —saldo, diferencia, porcentaje, días, conteo— se copia de la salida de `finanzas.py`, con todos sus dígitos. Si el motor no la da, no se escribe: se dice qué dato falta para calcularla.

> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. Si no está vigente, muestra tal cual su `en_corto` con el enlace a la nota legal y pide correr `/criterio-finance:finance-setup`, que registra la aceptación: este comando no produce nada sin ella.

Cada carpeta de `70-operaciones/adquirentes/` es un adquirente o una pasarela: sus ventas contra su liquidación, y la tarifa pactada en `00-referencia/tarifas-adquirentes`. Aplica **acquirer-settlement**.

## Flujo

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <AAAA-MM> --what acquirer-check
```

**El reporte lo escribe el motor**, en el formato común, y queda en `<estado>/cierre/<AAAA-MM>/reporte-acquirer-check.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras que el reporte no traiga.

Si un adquirente no tiene tarifa en la referencia, dilo y pide el contrato o la tarifa a la persona; no la supongas.

## Deja la corrida registrada

Lo último, siempre. Escribe en `<estado>/corridas/salida-acquirer-check.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what acquirer-check \
    --salida <estado>/corridas/salida-acquirer-check.md \
    --caso <AAAA-MM> \
    --nota "adquirentes revisados, lotes sin liquidar, netos distintos, comisiones sobre la tarifa"
```
