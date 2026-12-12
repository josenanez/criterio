---
description: El recaudo aplicado, la cartera contra la política de crédito y la gestión de cobranza contra sus promesas y los límites de contacto / The collections applied, the receivables against the credit policy and the collection activity against its promises and the contact limits
argument-hint: "[AAAA-MM del periodo] o vacío / [YYYY-MM of the period] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /collections-check — El recaudo y la cartera

> **Dónde está la configuración:** `.criterio/tesoreria/<entidad>/config.json`, en la carpeta donde corre la sesión; con una sola entidad configurada es esa, con varias la del NIT o RUC que viene en el argumento. La escribe `/criterio-treasury:treasury-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** el motor se llama por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" …`, una acción por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. **Y sin subagentes en paralelo:** se procesa una entidad a la vez, en esta misma conversación, salvo que `execution.workers` de la configuración diga otra cosa; nunca más por decisión propia.

> **Las cifras las calcula el código.** Toda cifra que muestres —saldo, diferencia, porcentaje, días, conteo, indicador— se copia de la salida de `finanzas.py`, con todos sus dígitos. Si el motor no la da, no se escribe: se dice qué dato falta para calcularla.

> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" terminos --config <config>`. Si no está vigente, muestra tal cual su `en_corto` con el enlace a la nota legal y pide correr `/criterio-treasury:treasury-setup`, que registra la aceptación: este comando no produce nada sin ella.

> **Áurea nunca mueve dinero, hace un pago, entra a un portal bancario, negocia con un banco ni recomienda una inversión, un financiamiento o una cobertura.** Procesa las exportaciones que la organización ya tiene.

En `60-tesoreria/recaudo/` del periodo: los pagos recibidos y su aplicación, la cartera al corte y las gestiones de cobro; los cupos, los días de mora y los límites de contacto, en la política de tesorería. Aplica **collection-record**, **receivables-aging** y **collection-management**.

## Flujo

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" reporte --config <config> --period <AAAA-MM> --what collections-check
```

**El reporte lo escribe el motor**, en el formato común, y queda en `<estado>/tesoreria/<AAAA-MM>/reporte-collections-check.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras que el reporte no traiga.

Si la política no trae cupos, días de mora o límites de contacto, dilo y pide a la persona que los fije; no los tomes de la ley ni los supongas. Áurea no aplica pagos, no contacta deudores ni califica clientes.

## Deja la corrida registrada

Lo último, siempre. Escribe en `<estado>/corridas/salida-collections-check.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/finanzas.py" corrida --config <config> --what collections-check \
    --salida <estado>/corridas/salida-collections-check.md \
    --caso <AAAA-MM del periodo> \
    --nota "pagos sin aplicar, cartera sobre el cupo o sin gestión, promesas incumplidas, contactos fuera de la política"
```
