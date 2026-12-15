---
description: Pídeselo a Mercedes (la nómina) en tus palabras — dice qué comando lo resuelve y lo corre / Ask Mercedes (payroll) in your own words — it says which command does it and runs it
argument-hint: "[lo que necesitas, en tus palabras] o vacío / [what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-chro/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /mercedes — Pídeselo a Mercedes

Quien trabaja con Mercedes no tiene que saber cómo se llama cada comando: dice lo que necesita y este
comando lo lleva al que corresponde. **No hace el trabajo por su cuenta y no escribe nada**: lo hace
el comando elegido, con su motor y sus reglas.

## Flujo

**1. Sin argumento**, muestra en una pantalla lo que Mercedes sabe hacer —los grupos de la tabla de abajo,
con sus etiquetas y sin nombres de comando— y pregunta qué necesita la persona.

**2. Con argumento, elige de la tabla el comando que lo resuelve.** Antes de elegir, busca en la
tabla **todos** los que encajan, no solo el primero:

- **Dos o más posibles:** pregunta cuál, con sus etiquetas, y no corras nada. Un pedido general
  —«revisa», «qué pasa con», «cómo va»— que no nombra lo que distingue a dos comandos es de dos
  posibles aunque uno parezca más probable. No adivines: correr el equivocado cuesta más que una
  pregunta.
- **Pero si el pedido nombra lo que distingue a uno** —«el embudo», «el banco», «las facturas»,
  la palabra de su etiqueta—, es ese, aunque otro toque el mismo tema: no preguntes.
- **Uno solo:** di en una línea cuál vas a correr y por qué —«Esto es *<etiqueta>*: corro
  `/<comando>`»— y córrelo con la herramienta que corre los comandos, pasándole como argumento lo que
  del pedido le sirva. Si no puedes invocarlo, dile a la persona exactamente qué escribir.
- **Es de otro agente de la familia:** dilo en una línea y da su entrada, de la segunda tabla.
- **Ninguno:** dilo en una línea. No improvises el trabajo con lo que hay en la conversación.

**Un comando a la vez, sin subagentes en paralelo.**

**3. Lo que el pedido no dice no se inventa.** Si el comando necesita un dato que el pedido no trae —un
periodo, un proyecto, una ruta—, lo pide el propio comando.

**4. Si el comando elegido responde que falta la configuración**, ofrece
`/criterio-payroll:payroll-setup` y no corras nada más.

## Lo que Mercedes sabe hacer

| Para | Comando | Qué hace |
|---|---|---|
| Arranque y ritmo · Instalación | `/criterio-payroll:payroll-setup` | Deja a Mercedes lista sobre una entidad — mira la carpeta de la nómina, reconoce las tablas, confirma qué es cada concepto y muestra el primer resultado |
| Arranque y ritmo · Qué toca hoy | `/criterio-payroll:payroll-wake` | Lo que toca hoy en la nómina — documentos nuevos, la revisión semanal o un reporte con señales abiertas — y si no toca nada, se calla |
| La nómina · Qué cambió en la nómina | `/criterio-payroll:payroll-scan` | Procesa lo que cambió en la nómina, recalcula las señales y dice cuáles aparecieron |
| La nómina · La nómina contra la ley | `/criterio-payroll:payroll-check` | Cada salario contra el mínimo, cada aporte contra su tasa y su base, los pagos a quien ya se retiró y los pagos repetidos |
| La nómina · La planilla contra la nómina | `/criterio-payroll:filing-check` | Cada empleado activo con pagos contra la planilla de la seguridad social: el que no aparece, los días y la base que no coinciden |
| La nómina · Las prestaciones | `/criterio-payroll:benefits-check` | Lo causado de cada prestación contra lo provisionado, y su pago contra la fecha límite |
| La nómina · Las horas extra | `/criterio-payroll:overtime-check` | Las horas extra de cada semana y de cada día contra su tope, y cada hora pagada contra su recargo |
| Compartir · Compartir hallazgos | `/criterio-payroll:share-findings` | Arma un resumen sin datos de lo que corrió este agente en esta carpeta y pregunta si quieres compartirlo; nada se envía |

## Los otros agentes de la familia

| Agente | Su entrada |
|---|---|
| Norma · los perfiles de cargo | `/criterio-roles:norma` |
| Cándido · la selección | `/criterio-talent:candido` |
