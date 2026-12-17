# Plan · 0002 · Optimizar las 12 familias antes de cualquier prueba

**Punto de partida.**
- Las líneas base son del 14 de diciembre: de 5,0 a 28,2 M por entidad.
- Cero palancas registradas.
- Los relojes baratos (tesorería, legal, finanzas y EA) son el patrón a copiar.

## Pasos (todos en la nube; ninguna ronda hasta el paso 7)

1. **Medir dónde se va el costo**, con las salidas publicadas. Por familia, en el reloj, el setup, el barrido y los seis comandos de la PMO:
   - turnos;
   - herramientas por tipo;
   - llamadas al motor;
   - documentos que se vuelven a abrir.

   Sale una palanca por comando.
2. **El reloj.** Se compara con el patrón de tesorería, legal, finanzas y EA:
   - qué hace el motor y qué hace el modelo;
   - el camino corto;
   - qué se vuelve a procesar.

   Se lleva cada reloj a ese patrón.
3. **Una llamada al motor por reporte** en barridos e instalaciones: `reporte --revisar` en lugar de `compute` y `reporte`, en los 21 plugins y en Mercedes.
4. **El setup:** la palanca 3 de la decisión 0032 (dos llamadas), en todos, y las instrucciones repetidas fuera.
5. **La PMO:**
   - sus seis comandos pesados;
   - «procesa» en lugar de «lee»;
   - su lugar en `cobertura.py`.
6. **Decisión 0041 y su puerta en `armar`.** Cada palanca se anota en `palancas`.
7. **Las rondas, ya optimizadas.** La primera es la de la CAE, que corrige además sus 6 defectos de los paquetes reales. Cada una abre una celda y mide.

## Archivos que se tocan

| Ruta | Cambio |
|---|---|
| `plugins/*/commands/*-wake.md`, `*-scan.md`, `*-setup.md` | Las palancas |
| `plugins/criterio-assets/scripts/nucleo.py` y los motores | Lo que pasa del modelo al código, con su autoprueba |
| `families/*/eficiencia.json` | `palancas` |
| `tests/ronda_familia.py`, `docs/decisions/0041-…md` | La puerta |
| `scripts/cobertura.py`, `families/criterio-pmo/` | La PMO en la pirámide |

## Costo estimado (tokens)

- **Pasos 1 a 6, en la nube:** de 8 a 12 M, sin rondas.
- **Rondas del paso 7:** cada una se estima con su línea base y se lanza solo después de revisar el plan de uso de José.

## Riesgos y cómo se revierten

- **Que la calidad baje.** La ronda califica contra la clave; si un agente baja de su piso, se revierte la palanca de ese comando.
- **Que el costo no baje.** Se dice, con la razón escrita en `justificaciones`.
- **Que algo se rompa.** Cada palanca va en su propio commit, y se revierte sin reescribir la historia publicada.

## Aprobación

Aprobado por José: 16-dic-2026 («aprobado»).
