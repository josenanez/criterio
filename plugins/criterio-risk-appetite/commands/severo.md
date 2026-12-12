---
description: Pídeselo a Severo (el apetito por riesgo) en tus palabras — dice qué comando lo resuelve y lo corre / Ask Severo (risk appetite) in your own words — it says which command does it and runs it
argument-hint: "[lo que necesitas, en tus palabras] o vacío / [what you need, in your own words] or empty"
allowed-tools: Skill, Read, Glob
---
<!-- generado desde families/criterio-cro/familia.json y la descripción de cada comando, por scripts/familias.py; no se edita a mano -->

# /severo — Pídeselo a Severo

Quien trabaja con Severo no tiene que saber cómo se llama cada comando: dice lo que necesita y este
comando lo lleva al que corresponde. **No hace el trabajo por su cuenta y no escribe nada**: lo hace
el comando elegido, con su motor y sus reglas.

## Flujo

**1. Sin argumento**, muestra en una pantalla lo que Severo sabe hacer —los grupos de la tabla de abajo,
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
`/criterio-risk-appetite:appetite-setup` y no corras nada más.

## Lo que Severo sabe hacer

| Para | Comando | Qué hace |
|---|---|---|
| Arranque y ritmo · Instalación | `/criterio-risk-appetite:appetite-setup` | Deja a Severo listo sobre una entidad — mira la carpeta de riesgos, reconoce la matriz, los límites y la exposición y muestra el primer resultado |
| Arranque y ritmo · Qué toca hoy | `/criterio-risk-appetite:appetite-wake` | Lo que toca hoy en el apetito por riesgo — documentos nuevos o un reporte con señales abiertas — y si no toca nada, se calla |
| El apetito por riesgo · Qué cambió en el apetito | `/criterio-risk-appetite:appetite-scan` | Procesa lo que cambió en el apetito por riesgo, lleva la revisión de la declaración y cada exceso aprobado a la ficha del periodo y dice qué señales nuevas aparecieron |
| El apetito por riesgo · Cada exposición contra su límite | `/criterio-risk-appetite:limit-check` | Cada exposición contra su límite y su plan: los límites excedidos sin plan de acción ni aprobación, y los reportes fuera del plazo del marco |
| El apetito por riesgo · El marco y la declaración | `/criterio-risk-appetite:framework-check` | El marco y la declaración: los límites sin dueño o con la revisión vencida, y la declaración de apetito que la junta no revisó en el plazo del marco |
| El apetito por riesgo · Cada riesgo alto con su límite | `/criterio-risk-appetite:coverage-check` | Cada riesgo alto o crítico de la matriz con su límite o su indicador clave: los que no tienen con qué medirse |
| El apetito por riesgo · El inventario de modelos | `/criterio-risk-appetite:model-check` | El inventario de modelos, incluidos los de IA: los que están en producción sin validar o con la validación vencida, sin dueño o validados por quien los desarrolló |
| Compartir · Compartir hallazgos | `/criterio-risk-appetite:share-findings` | Arma un resumen sin datos de lo que corrió este agente en esta carpeta y pregunta si quieres compartirlo; nada se envía |

## Los otros agentes de la familia

| Agente | Su entrada |
|---|---|
| Casandra · los indicadores clave y los eventos de pérdida | `/criterio-risk-events:casandra` |
