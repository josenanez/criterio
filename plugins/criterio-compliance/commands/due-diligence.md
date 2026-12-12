---
description: La debida diligencia de los terceros: la actualización según su riesgo, la consulta en listas restrictivas, la aprobación de las personas expuestas políticamente y las alertas sin gestión / Third-party due diligence: the update by risk, the screening against restrictive lists, the approval of politically exposed persons and the alerts without follow-up
argument-hint: "vacío / empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /due-diligence — La debida diligencia

> **Dónde está la configuración:** `.criterio/cumplimiento/<entidad>/config.json`, en la carpeta donde corre la sesión; con una sola entidad configurada es esa, con varias la del NIT o RUC que viene en el argumento. La escribe `/criterio-compliance:compliance-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** el motor se llama por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/legal.py" …`, una acción por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. **Y sin subagentes en paralelo:** se procesa una entidad a la vez, en esta misma conversación, salvo que `execution.workers` de la configuración diga otra cosa; nunca más por decisión propia.

> **Las cifras y las fechas las calcula el código.** Todo monto, plazo, día o conteo que muestres se copia de la salida de `legal.py`. Si el motor no lo da, no se escribe: se dice qué dato falta para calcularlo.

> **Sin opinión jurídica.** No interpretes una cláusula ni una norma, no califiques la validez de un contrato o de una firma y no recomiendes renovar ni terminar. Lo que es criterio jurídico queda como pregunta para la persona.

> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/legal.py" terminos --config <config>`. Si no está vigente, muestra tal cual su `en_corto` con el enlace a la nota legal y pide correr `/criterio-compliance:compliance-setup`, que registra la aceptación: este comando no produce nada sin ella.

Lo que la organización registra en `50-diligencia/`: sus terceros con su riesgo, su última actualización y su consulta en listas, y las alertas. Los plazos están en `due_diligence` de la configuración. Aplica **aml-due-diligence**.

## Flujo

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/legal.py" reporte --config <config> --period <AAAA-MM> --what due-diligence
```

**El reporte lo escribe el motor**, en el formato común, y queda en `<estado>/cumplimiento/<AAAA-MM>/reporte-due-diligence.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras ni fechas que el reporte no traiga.

Si la configuración no trae los plazos, pregúntalos a la persona y regístralos en `due_diligence`; no los tomes de la norma por tu cuenta. No consultes listas ni califiques a nadie: la decisión de vincular, mantener o reportar es de la persona.

## Deja la corrida registrada

Lo último, siempre. Escribe en `<estado>/corridas/salida-due-diligence.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/legal.py" corrida --config <config> --what due-diligence \
    --salida <estado>/corridas/salida-due-diligence.md \
    --caso <AAAA-MM> \
    --nota "terceros sin actualizar, sin consulta en listas, PEP sin aprobación, alertas sin gestión"
```
