# 0002 · Optimizar las 12 familias antes de cualquier prueba

**Pedido (palabras de José, 16-dic-2026).** «Debe ingresar, pero analiza sí el valor de los 28M es porque no está optimizada» y «deben estar optimizadas, no puedes seguir lanzando pruebas sin optimización».

**Problema que resuelve.**
- **Ninguna familia tiene una palanca registrada** desde que se fijaron las líneas base el 14 de diciembre. En las 12, `palancas` está vacío en `families/*/eficiencia.json`.
- **El reloj diario es el costo que paga quien usa Criterio todos los días**, y está sin optimizar:
  - En 9 familias, cada reloj con pendientes cuesta de 537 a 750 mil tokens por agente. Una familia de tres agentes pasa de 1,6 M al día solo en relojes.
  - Los mejores ya están por debajo de 350 mil: el de tesorería en 100 mil, el legal en 237 mil, el de finanzas en 301 mil y el de la EA en 304 mil.
- **Los barridos y las instalaciones todavía llaman dos veces al motor:**
  - en 21 plugins, `compute` antes de `reporte`;
  - en Mercedes, 6 de sus 9 comandos.

  En la EA, quitar esa llamada fue parte de la baja de 32 % por entidad.
- **El setup se lleva entre el 13 % y el 24 % de cada entidad.** Es la primera impresión de quien instala.
- **La PMO cuesta 28,2 M por entidad**, el doble que cualquier otra familia. Su comando mediano cuesta 621 mil tokens (las demás, de 401 a 462 mil), y seis comandos suman 9,6 M. Se midió en octubre, antes de toda palanca.
- **Nada impide hoy lanzar una ronda sobre una familia sin optimizar.**

**Resultado esperado.**
1. **Las palancas aplicadas en las 12 familias**, cada una registrada en `palancas` con lo que cambió:
   - el reloj, llevado al patrón de los relojes baratos;
   - una sola llamada al motor por reporte en barridos e instalaciones;
   - el setup en dos llamadas y con instrucciones más cortas;
   - los seis comandos pesados de la PMO.
2. **Decisión 0041: «Ninguna prueba sin la familia optimizada».** `tests/ronda_familia.py armar` se niega a armar una ronda en dos casos:
   - la familia no tiene una palanca registrada después de su línea base;
   - algún comando suyo todavía llama a `compute` antes de `reporte`.
3. **La PMO entra a la pirámide de cobertura** (verificación 112), contada por industria.

**Restricciones.**
- Las decisiones 0001 a 0040.
- La calidad no baja, y ninguna capacidad se quita para bajar el costo.
- Cada palanca que mueve lógica al código entra con su autoprueba antes del cambio.

**Cómo sabremos que funcionó.**
- `scripts/verificar.py` en verde, con la puerta nueva.
- La ronda siguiente de cada familia, que además abre su celda (0040), mide el costo contra su línea base (0039).
  - Meta del reloj con pendientes: 350 mil tokens o menos por agente.
  - Meta de la PMO: 18 M o menos por entidad.
  - Ningún comando por encima de su línea base.
- Las señales de esa ronda: todas las sembradas encontradas y ninguna de más.

**Aprobada por José:** 16-dic-2026 («aprobado»).
