# 0003 · Rostrum en inglés, y la eficiencia a la vista

**Pedido (palabras de José, 18-dic-2026).** «Que tenemos para mejorar en el servidor de rostrum?» y, sobre la lista de mejoras, «corrige todo y al final volvemos a hacer la prueba de voice over».

**Problema que resuelve.**
- **Rostrum hablaba solo español.** Solo la vista de la dirección (`/direccion?l=en`) tenía inglés. El menú, el pie y las otras 15 vistas seguían en español, aunque los agentes ya escriben sus informes en inglés y Estados Unidos y Canadá ya tienen tres familias.
- **La eficiencia no se veía.** `/consumo` mostraba los tokens de cada comando, pero no las palancas de la 6.5 ni su antes y después, que viven en `families/*/eficiencia.json`.
- **Faltan los videos de uso** de CHRO, CDO, CRO, CMO y CTO.

**Resultado esperado.**
1. **Todo Rostrum en inglés.**
   - Cualquier página acepta `?l=en`. Una galleta sostiene el idioma en las páginas siguientes.
   - El idioma por omisión sale del mapa (`language`). Si el mapa no lo dice, Rostrum abre en inglés cuando todos los agentes escriben en inglés.
   - El menú lleva un enlace al otro idioma.
   - Lo que escribió un agente o una persona va como lo escribió, porque es evidencia: el reporte, el recorte de una búsqueda, el texto de una petición. En la página en inglés lleva su `lang`, para el lector de pantalla.
2. **La eficiencia en `/consumo`.** Cada palanca muestra su familia, sus comandos, qué cambió, el antes, el después, la baja y la ronda que la midió.
3. **Los videos de uso de las cinco familias que faltan.** Se graban en el Mac de José, que llega a GitHub.

**Restricciones.**
- Las decisiones 0001 a 0041.
- El español no cambia: las páginas en español son las mismas.
- WCAG 2.2 AA en los dos idiomas.

**Cómo sabremos que funcionó.**
- La puerta nueva, `tests/criterio-server/idioma_rostrum.py`, recorre la demostración en inglés y no encuentra un solo texto de Rostrum en español. La recorre dos veces: llena, con dos cortes y cuatro peticiones, y vacía.
- `servidor.py --selftest` comprueba:
  - el inglés, el español y la galleta;
  - que el reporte de un agente sea el mismo en los dos idiomas;
  - la sección de eficiencia.
- La auditoría de accesibilidad sale sin fallas.
- La prueba con VoiceOver: José la repite al final, en español y en inglés.

**Aprobada por José:** 18-dic-2026 («corrige todo»).
