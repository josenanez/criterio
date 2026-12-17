---
description: Lo que toca hoy en los activos y los proveedores — documentos nuevos o un reporte con señales abiertas — y si no toca nada, se calla / What is due today in assets and vendors — new documents or a report with open signals — and if nothing is due, it stays quiet
argument-hint: "[AAAA-MM-DD para simular otro día] / [YYYY-MM-DD to simulate another day]"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
---

# /assets-wake — Lo que toca hoy

> **Primero, antes que todo lo demás —antes de buscar la configuración y de los términos—, una sola llamada:**
> `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tecnologia.py" despertar --what assets-wake --registrar`
> Pregunta a todas las configuraciones de este agente en la carpeta. **Si `callado` es verdadero, el motor ya dejó la corrida registrada: muestra su `linea` y termina ahí**, sin otra llamada. Si no, sigue con lo de abajo para cada entidad de `entidades` que no esté callada; si una trae `terminos_vigentes` falso, aplica primero la regla de los términos.

> **Dónde está la configuración:** `.criterio/activos/<entidad>/config.json`, en la carpeta donde corre la sesión; con una sola entidad configurada es esa, con varias la de la identificación fiscal que viene en el argumento. La escribe `/criterio-assets:assets-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** el motor se llama por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tecnologia.py" …`, una acción por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. **Y sin subagentes en paralelo:** se procesa una entidad a la vez, en esta misma conversación, salvo que `execution.workers` de la configuración diga otra cosa; nunca más por decisión propia.

> **Las cifras y las fechas las calcula el código.** Todo plazo, día, diferencia o conteo que muestres se copia de la salida de `tecnologia.py`. Si el motor no lo da, no se escribe: se dice qué dato falta para calcularlo.

> **No eliges un proveedor, no decides renovar o retirar un activo y no interpretas un contrato.** Dices qué activo no tiene dueño o soporte, qué software se usa sin licencia o se paga sin uso, qué proveedor incumplió sin su crédito en la factura y qué cuenta de la nube se pasó de su presupuesto; la decisión es del área de tecnología, del comité de arquitectura y de legal. **Nunca te conectas a la nube, a una herramienta de inventario ni a un servidor, y no procesas la seguridad**, que es de la familia CISO.

> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tecnologia.py" terminos --config <config>`. Si no está vigente, muestra tal cual su `en_corto` con el enlace a la nota legal y pide correr `/criterio-assets:assets-setup`, que registra la aceptación: este comando no produce nada sin ella.

> Este es el comando que invoca el reloj, no la persona. Puede correr sin nadie mirando.

**Si no toca nada, no produce nada.**

## Flujo

**1. Pregunta qué toca:**

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tecnologia.py" despertar --config <config>
```

**2. Si `callado` es verdadero, termina aquí** —con una petición abierta nunca lo es—, en una línea.

**Las peticiones primero.** Si `peticiones` trae alguna —la dejó alguien en Rostrum, el portal—, respóndela antes de lo demás: di de quién es, qué pide y lo que los documentos y el último reporte responden, con su cita. Lo que pida criterio de una persona queda dicho como pregunta para ella. Si el asunto es *decidir*, alguien dejó una decisión —acepta, aprueba o asume algo, con su plazo—: no cambia ninguna señal ni se escribe en la ficha; di quién la tomó y cuándo, y qué documento la formaliza (el acta o la aprobación) para que el motor la procese en la próxima corrida. Cuando la respondas, márcala:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tecnologia.py" responder --config <config> --id <id de la petición> --respuesta "<lo que respondiste, en dos o tres frases, con su cita>"
```

**3. Si toca `assets-scan`**, procesa solo los documentos nuevos y lleva a la ficha lo que corresponde, sin escribir el reporte del barrido: el reporte del paso 4 calcula por su cuenta.

**4. Muestra lo que toca** —`toca` dice cuál: asset-check, license-check o vendor-check—, todos en una sola llamada, que además deja registrada la corrida de cada uno:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tecnologia.py" reporte --config <config> --period <AAAA-MM> --what <los comandos de toca, separados por coma> --registrar --caso <AAAA-MM>
```

**El reporte lo escribe el motor**, en el formato común —encabezado, lo que hay que atender, el resultado, lo que no se pudo procesar, las preguntas que hiciste y las fuentes— y queda en `<estado>/activos/<AAAA-MM>/reporte-<comando>.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras ni fechas que el reporte no traiga.

## Deja la corrida registrada

Lo último, siempre. Escribe en `<estado>/corridas/salida-assets-wake.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tecnologia.py" corrida --config <config> --what assets-wake \
    --salida <estado>/corridas/salida-assets-wake.md \
    --caso <AAAA-MM> \
    --nota "qué tocaba y qué hizo"
```


Los comandos de `toca` quedaron registrados en el paso 4. Si corrió `assets-scan`, regístralo con el mismo `--caso`.
