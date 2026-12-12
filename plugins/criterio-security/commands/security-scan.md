---
description: Procesa lo que cambió en la carpeta de seguridad, lleva la evidencia nueva a la ficha del periodo y dice qué señales nuevas aparecieron / Processes what changed in the security folder, takes the new evidence to the period record and says which new signals appeared
argument-hint: "[AAAA-MM] o vacío / [YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
---

# /security-scan — Lo que cambió en la seguridad

> **Dónde está la configuración:** `.criterio/seguridad/<entidad>/config.json`, en la carpeta donde corre la sesión; con una sola entidad configurada es esa, con varias la de la identificación fiscal que viene en el argumento. La escribe `/criterio-security:security-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** el motor se llama por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" …`, una acción por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. **Y sin subagentes en paralelo:** se procesa una entidad a la vez, en esta misma conversación, salvo que `execution.workers` de la configuración diga otra cosa; nunca más por decisión propia.

> **Las cifras y las fechas las calcula el código.** Todo plazo, día, hora o conteo que muestres se copia de la salida de `seguridad.py`. Si el motor no lo da, no se escribe: se dice qué dato falta para calcularlo.

> **No aceptas un riesgo, no declaras cumplido un control y no calificas la madurez de la organización.** Dices qué control no tiene la evidencia de que operó, qué revisión o qué evaluación pasó su fecha y qué aceptación de riesgo venció; la decisión es de una persona. **Nunca abres credenciales, llaves ni respaldos**: el motor los lista en `excluidos` y no se abren con Read ni de ninguna otra forma.

> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" terminos --config <config>`. Si no está vigente, muestra tal cual su `en_corto` con el enlace a la nota legal y pide correr `/criterio-security:security-setup`, que registra la aceptación: este comando no produce nada sin ella.

## Flujo

**1. El inventario**, contra el de la corrida anterior, y lo que no se abre. Aplica **security-intake**:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" inventario --config <config>
```

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" excluidos --config <config>
```

**2. Las tablas de `00-referencia/` y de `40-riesgos/` no se extraen:** las procesa el motor. Lo que solo trae un documento escrito se extrae a la ficha del periodo, aplicando **control-evidence-record**: cada documento nuevo de `10-controles/` con su control y la fecha que cubre, cada revisión de `20-accesos/` con su sistema, su fecha y quién revisó, y cada evaluación de `30-terceros/` con su tercero, su fecha y su resultado:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" convertir --config <config> --caso 10-controles
```

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" convertir --config <config> --caso 20-accesos
```

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" convertir --config <config> --caso 30-terceros
```

**3. Calcula y muestra.** Si devuelve `record_issues` en vez del reporte, lleva a la ficha cada documento que no está en ella, o anótalo en `reviewed` con su motivo, y vuelve a correrlo:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" reporte --config <config> --period <AAAA-MM> --what security-scan --revisar
```

**El reporte lo escribe el motor**, en el formato común —encabezado, lo que hay que atender, el resultado, lo que no se pudo procesar, las preguntas que hiciste y las fuentes— y queda en `<estado>/seguridad/<AAAA-MM>/reporte-security-scan.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras ni fechas que el reporte no traiga.

## Deja la corrida registrada

Lo último, siempre. Escribe en `<estado>/corridas/salida-security-scan.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/seguridad.py" corrida --config <config> --what security-scan \
    --salida <estado>/corridas/salida-security-scan.md \
    --caso <AAAA-MM> \
    --nota "documentos llevados a la ficha, excluidos, señales"
```
