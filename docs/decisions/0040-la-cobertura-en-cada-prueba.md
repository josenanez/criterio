# 0040 · La cobertura, en cada prueba

**Fecha:** 2026-12-16 · **Estado:** aceptada, por José el 2026-12-16 («Esta decisión debe ir de la mano de cualquier prueba que hagamos, eso garantiza el cubrimiento de la brecha paulatina, no como una tarea adicional, hace parte de todos los cambios que hagamos»).

## Contexto

La cobertura de Criterio es una pirámide invertida. Los siete países base tienen las 11 familias. Argentina,
Costa Rica, Guatemala, Honduras y Paraguay tienen 6, y Estados Unidos y Canadá tienen 3. Por industria, el
sector público, seguros y telecomunicaciones tienen 5, y banca tiene 10. La brecha venía cerrándose por
campañas: una fase de paquetes, un grupo de corrección. Entre una campaña y otra, cada ronda volvía a probar lo
que ya estaba probado.

Una ronda cuesta lo mismo si repite una celda que si abre una nueva. La diferencia es lo que deja.

## Decisión

1. **La pirámide sale de la evidencia.** Cada ronda publicada dice su país y su industria, porque los dice la
   clave de su entidad. Cada paquete real probado también, en `tests/evidencias/reales/resumen.json`.
   `scripts/cobertura.py` cuenta cuántas familias tienen cada país y cada industria, y escribe
   `tests/evidencias/cobertura.json`.
2. **Cada ronda abre al menos una celda** —un país o una industria que ninguno de sus agentes había
   probado—, en el orden de la pirámide: primero lo que menos familias tienen. Rige desde la ronda que dice
   `desde_ronda` en `families/criterio-<familia>/cobertura.json`.
3. **Una ronda que no abre ninguna celda lleva su justificación escrita** en `justificaciones` del mismo
   archivo, con el número de la ronda. Por ejemplo: una verificación de un defecto, o un control.
4. **La puerta `scripts/cobertura.py --check`** falla si una ronda no abrió ninguna celda y no trae su
   justificación. También falla si la sección del diseño de una familia no está al día.
5. **El diseño de cada familia lo dice.** `DISENO.es.md` y `DISENO.md` llevan la sección de la cobertura:
   sus países y sus industrias, lo que le falta y lo siguiente. La genera `scripts/cobertura.py`; no se edita
   a mano.
6. **El arnés lo dice al armar.** `tests/ronda_familia.py armar` informa qué celda abre la entidad. Si no abre
   ninguna, informa las tres siguientes de la familia.
7. **El costo se gasta donde abre.**
   - Las rondas completas con los agentes van sobre los paquetes que abren una celda.
   - Los demás paquetes se procesan solo con el motor.
   - La PMO va por muestreo.

## Consecuencias

- La brecha se cierra en cada prueba, no en una tarea aparte. Cada cambio a una familia trae su ronda, y
  cada ronda trae una celda nueva o su razón escrita.
- El orden de las especificaciones para las empresas que apoyan con material sale de la misma pirámide:
  `scripts/cobertura.py --siguiente <familia>`.
- Va de la mano de la decisión 0039. Cada ronda mide su costo contra la línea base y deja una celda nueva.
