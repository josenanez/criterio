# 0038 · La extracción de la CCO y la CISO se califica dato por dato

**Fecha:** 2026-11-30 · **Estado:** aceptada, por José el 2026-11-30 («si», al orden de la pirámide invertida).

## Contexto

La calidad de una familia se mide en dos cosas: las señales que levanta y los datos que el agente extrae
de los documentos escritos a su ficha. La ronda compara la ficha con la clave campo por campo. En la CHRO,
la CDO, la CRO, la CMO y la CTO, una lista de registros —los perfiles, los requisitos, las aprobaciones—
se abre registro por registro, y cada dato de cada registro cuenta.

En la CCO y la CISO no: cada lista se comparaba entera, como un solo campo. Una ronda de la CCO calificaba
5 campos —la lista de evidencias, la lista de cotizaciones y las tres partes del pronóstico—; una de la
CISO, 8. Con tan pocos datos, el piso de los datos quedaba cerca del 95 % aunque nunca fallaran: 95,6 % en
la CCO y 96,4 % en la CISO. No era que la extracción fuera débil; era que casi no se medía.

## Decisión

1. **Cada registro, por lo que lo identifica.** En la CCO, cada evidencia por su archivo y cada cotización
   por su id. En la CISO, cada evidencia por su archivo, cada revisión de accesos por su sistema, cada
   evaluación de un tercero por el tercero, cada incidente por su id, cada revisión posterior por su
   incidente y cada prueba por la prueba. Cada dato de cada registro —el monto, la fecha, el tipo, el
   descuento, quién aprobó, la severidad, la hora de contención— cuenta.
2. **La cita, por su archivo.** El agente escribe la cita con su página o su línea; para encontrar el
   registro, la ronda toma solo el archivo (`_citas_sin_pagina`).
3. **Lo ya corrido se vuelve a calificar con la regla nueva**, sin volver a correr al agente: la ficha que
   escribió es la misma. Se vuelven a calificar las rondas cuyo espacio de trabajo existe: la CCO en Panamá
   (ronda 4) y en Brasil (ronda 5), y la CISO en Ecuador (ronda 5) y en Panamá (ronda 6). Las demás quedan
   con su calificación de entonces; la regla de calidad toma la ronda más reciente de cada entidad.

## Consecuencias

- Con la regla nueva, las cuatro rondas que se volvieron a calificar sacan 138 de 138, 123 de 123, 141 de
  141 y 141 de 141 datos bien. Ningún dato estaba mal; el piso de los datos de las dos familias sube porque
  ahora se mide.
- Una ronda nueva de la CCO o de la CISO califica cada dato de su ficha, como las demás familias.
