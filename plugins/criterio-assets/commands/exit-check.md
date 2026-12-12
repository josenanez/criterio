---
description: Los proveedores críticos sin plan de salida o con un plan que no se ha probado en el plazo de la política / Critical vendors without an exit plan or with a plan not tested within the policy's deadline
argument-hint: "[AAAA-MM] o vacío / [YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /exit-check — Los planes de salida

> **Dónde está la configuración:** `.criterio/activos/<entidad>/config.json`, en la carpeta donde corre la sesión; con una sola entidad configurada es esa, con varias la de la identificación fiscal que viene en el argumento. La escribe `/criterio-assets:assets-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** el motor se llama por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tecnologia.py" …`, una acción por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. **Y sin subagentes en paralelo:** se procesa una entidad a la vez, en esta misma conversación, salvo que `execution.workers` de la configuración diga otra cosa; nunca más por decisión propia.

> **Las cifras y las fechas las calcula el código.** Todo plazo, día, diferencia o conteo que muestres se copia de la salida de `tecnologia.py`. Si el motor no lo da, no se escribe: se dice qué dato falta para calcularlo.

> **No eliges un proveedor, no decides renovar o retirar un activo y no interpretas un contrato.** Dices qué activo no tiene dueño o soporte, qué software se usa sin licencia o se paga sin uso, qué proveedor incumplió sin su crédito en la factura y qué cuenta de la nube se pasó de su presupuesto; la decisión es del área de tecnología, del comité de arquitectura y de legal. **Nunca te conectas a la nube, a una herramienta de inventario ni a un servidor, y no procesas la seguridad**, que es de la familia CISO.

> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tecnologia.py" terminos --config <config>`. Si no está vigente, muestra tal cual su `en_corto` con el enlace a la nota legal y pide correr `/criterio-assets:assets-setup`, que registra la aceptación: este comando no produce nada sin ella.

Lo que la organización registra en `40-proveedores/planes-salida`, con `exit_test_months` en la metodología. Aplica **exit-plan**.

## Flujo

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tecnologia.py" reporte --config <config> --period <AAAA-MM> --what exit-check
```

**El reporte lo escribe el motor**, en el formato común. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras ni fechas que el reporte no traiga.

No decidas qué proveedor es crítico: lo dice la organización en el registro.

## Deja la corrida registrada

Lo último, siempre. Escribe en `<estado>/corridas/salida-exit-check.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tecnologia.py" corrida --config <config> --what exit-check \
    --salida <estado>/corridas/salida-exit-check.md \
    --caso <AAAA-MM> \
    --nota "proveedores críticos sin plan de salida o sin probar"
```
