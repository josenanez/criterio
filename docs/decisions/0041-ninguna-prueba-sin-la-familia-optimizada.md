# 0041 · Ninguna prueba sin la familia optimizada

**Fecha:** 2026-12-16 · **Estado:** aceptada, por José el 2026-12-16 («deben estar optimizadas, no puedes seguir lanzando pruebas sin optimización»; intención 0002, «aprobado»).

## Contexto

La decisión 0039 fijó el 14 de diciembre una línea base de costo por comando en cada familia, y pidió atacar el comando más caro en cada cambio. Dos días después, ninguna de las 12 familias tenía una palanca registrada, y se seguían lanzando rondas.

Una ronda sin optimizar gasta tokens en medir lo que ya se sabía caro. Además, publica como línea base un costo que nadie decidió.

## Decisión

1. **Antes de armar una ronda, la familia está optimizada.** `tests/ronda_familia.py armar` se niega a armarla si falta una de estas dos cosas:
   - **Una palanca reciente.** Tiene que haber una palanca en `families/criterio-<familia>/eficiencia.json` con fecha igual o posterior a su línea base, o una justificación escrita en `justificaciones`, con la fecha del día, de por qué no hace falta.
   - **El reporte lo escribe el motor.** Ningún comando de sus agentes llama a `compute` para escribir después el reporte a mano: el reporte lo escribe el motor, en una sola llamada (`reporte --revisar`).
2. **Cada palanca se anota con su antes.** El después lo mide la ronda siguiente, que además abre una celda (decisión 0040) y compara cada comando contra su línea base (decisión 0039).
3. **La línea base nueva se fija con esa ronda.** Desde ahí, la ronda siguiente vuelve a pedir una palanca o su justificación.

## Consecuencias

- **El orden de trabajo es siempre el mismo:** primero optimizar, después probar. La prueba mide la optimización y abre cobertura en la misma corrida.
- **Familias que hoy no se pueden probar:**
  - la PMO, cuyos 24 comandos escriben el reporte a mano desde `compute`;
  - la EA, sin palanca desde su línea base.
- **Va con las decisiones 0039 y 0040:** cada prueba mide el costo, abre una celda y llega con su familia optimizada.
