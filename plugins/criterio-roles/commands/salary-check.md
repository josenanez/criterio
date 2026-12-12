---
description: Los salarios fuera de su banda, los perfiles sin banda y las diferencias sin justificar entre personas del mismo perfil / Salaries outside their band, profiles without a band and unjustified differences between people in the same profile
argument-hint: "[AAAA-MM] o vacío / [YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /salary-check — Las bandas salariales

> **Dónde está la configuración:** `.criterio/perfiles/<entidad>/config.json`, en la carpeta donde corre la sesión; con una sola entidad configurada es esa, con varias la de la identificación fiscal que viene en el argumento. La escribe `/criterio-roles:roles-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** el motor se llama por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/talento.py" …`, una acción por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. **Y sin subagentes en paralelo:** se procesa una entidad a la vez, en esta misma conversación, salvo que `execution.workers` de la configuración diga otra cosa; nunca más por decisión propia.

> **Las cifras y las fechas las calcula el código.** Todo plazo, día o conteo que muestres se copia de la salida de `talento.py`. Si el motor no lo da, no se escribe: se dice qué dato falta para calcularlo.

> **No apruebas un perfil, no fijas un salario ni un cargo y no evalúas a una persona.** Dices qué perfil no tiene su ocupación, qué le falta frente a su estándar, qué requisito no se apoya en una tarea y qué pide que la ley o la política no permiten pedir; la decisión es de una persona. **Del estándar solo usas su descarga oficial**: ninguna ocupación, destreza ni nivel se escribe de memoria.

> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/talento.py" terminos --config <config>`. Si no está vigente, muestra tal cual su `en_corto` con el enlace a la nota legal y pide correr `/criterio-roles:roles-setup`, que registra la aceptación: este comando no produce nada sin ella.

Las bandas y los salarios de `70-compensacion/`, con la diferencia que tolera la política en `compensation.gap_pct`. Aplica **salary-bands**.

## Flujo

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/talento.py" reporte --config <config> --period <AAAA-MM> --what salary-check
```

**El reporte lo escribe el motor**, en el formato común. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras ni fechas que el reporte no traiga.

Cada persona va por su código. No uses ningún dato personal para comparar ni propongas un salario.

## Deja la corrida registrada

Lo último, siempre. Escribe en `<estado>/corridas/salida-salary-check.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/talento.py" corrida --config <config> --what salary-check \
    --salida <estado>/corridas/salida-salary-check.md \
    --caso <AAAA-MM> \
    --nota "salarios fuera de banda, perfiles sin banda y brechas sin justificar"
```
