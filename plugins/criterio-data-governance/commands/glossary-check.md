---
description: Cada término de los informes contra el glosario de negocio y cada base con datos personales contra el registro de la organización / Each term in the reports against the business glossary and each database with personal data against the organization's register
argument-hint: "[AAAA-MM] o vacío / [YYYY-MM] or empty"
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(python3:*), Bash(ls:*), Bash(mkdir:*)
model: sonnet
---

# /glossary-check — El glosario y el registro

> **Dónde está la configuración:** `.criterio/gobierno/<entidad>/config.json`, en la carpeta donde corre la sesión; con una sola entidad configurada es esa, con varias la de la identificación fiscal que viene en el argumento. La escribe `/criterio-data-governance:governance-setup`. Si no existe, dilo en una línea y para: no la busques en otro sitio ni la inventes.

> **Cómo se trabaja sin pedir permiso a cada paso:** el motor se llama por su ruta absoluta, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/datos.py" …`, una acción por llamada, sin `cd`, sin `&&` ni tuberías; y los documentos se leen con Read, Glob y Grep, no con `cat` ni `find`. **Y sin subagentes en paralelo:** se procesa una entidad a la vez, en esta misma conversación, salvo que `execution.workers` de la configuración diga otra cosa; nunca más por decisión propia.

> **Las cifras y las fechas las calcula el código.** Todo plazo, día, diferencia o conteo que muestres se copia de la salida de `datos.py`. Si el motor no lo da, no se escribe: se dice qué dato falta para calcularlo.

> **No asignas un dueño, no decides una clasificación y no borras nada.** Dices qué conjunto no tiene dueño ni clasificación, qué política se venció, qué dato pasó su plazo y qué término no está en el glosario; la decisión es del área de datos y del dueño de cada dato. **Nunca te conectas a una base ni procesas un dato personal**: procesas exportaciones, y de una base con datos personales solo sus metadatos.

> **Antes de producir nada:** corre `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/datos.py" terminos --config <config>`. Si no está vigente, muestra tal cual su `en_corto` con el enlace a la nota legal y pide correr `/criterio-data-governance:governance-setup`, que registra la aceptación: este comando no produce nada sin ella.

Aplica **data-policy**.

## Flujo

Cada término que usan los informes de dirección contra el glosario de negocio, y cada conjunto que el catálogo marca con datos personales contra el registro de bases de datos personales de la organización. Sin registro de bases, el registro es el de las operaciones de tratamiento (en Brasil, el ROPA del art. 37 de la LGPD), y cada operación se revisa contra su base legal: la que no tiene una se señala. Lo que exige la ley de cada país sobre ese registro y sobre las bases legales lo confirma el área: aquí se compara el catálogo con el registro.

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/datos.py" reporte --config <config> --period <AAAA-MM> --what glossary-check
```

**El reporte lo escribe el motor**, en el formato común —encabezado, lo que hay que atender, el resultado, lo que no se pudo procesar, las preguntas que hiciste y las fuentes— y queda en `<estado>/gobierno/<AAAA-MM>/reporte-glossary-check.md`. Muéstralo tal cual. Lo que agregues va antes del encabezado, en dos o tres líneas, y no lleva cifras ni fechas que el reporte no traiga.

## Deja la corrida registrada

Lo último, siempre. Escribe en `<estado>/corridas/salida-glossary-check.md` **lo que le mostraste a la persona, tal cual y entero**, y registra la corrida:

```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/datos.py" corrida --config <config> --what glossary-check \
    --salida <estado>/corridas/salida-glossary-check.md \
    --caso <AAAA-MM> \
    --nota "el glosario y el registro"
```
