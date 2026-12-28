# 0004 · Tu avance con Criterio, en Rostrum

**Pedido (palabras de José, 28-dic-2026).** «Debemos crear los widgets para el proyecto y que las personas vean sus avances de criterio cuando lo utilizan». Eligió Rostrum como el lugar y las cuatro medidas: señales resueltas, lo que vence, uso de los agentes, y eficiencia y consumo. Y lo afinó el mismo día: «dejamos de lado los dashboards tradicionales: nos integramos con los celulares del nivel C y vemos cómo vamos avanzando». Eligió que llegue al celular como app web instalable, dentro de la red de la organización.

**Problema que resuelve.**
- **Rostrum ya tiene los datos y no muestra el avance.** Guarda cada señal con su fecha de apertura y de cierre, cada corrida con sus documentos, lo que vence y los tokens de cada comando. Hoy esos datos se reparten en seis páginas (`/cambios`, `/vence`, `/corridas`, `/insumos`, `/consumo` y `/arrastres`). Nadie ve de un vistazo si su organización avanza: si resuelve más señales de las que abre, si llega a tiempo a lo que vence o si los agentes trabajan más barato.
- **Quien instala necesita una razón para seguir usándolo.** Ver el avance propio, con sus cifras, es esa razón. Además es lo que un CEO pide en un comité: «¿estamos mejor que el mes pasado?».

**Resultado esperado.**
- **Primero el parte, no el tablero.** Arriba de `/avance`, tres tarjetas para leer en el celular antes de entrar a un comité: **qué cambió**, **qué te necesita** y **qué sigue**. Cada una con su cifra, una frase y el enlace a la página que la respalda.
- **Rostrum se instala en el celular** como app («Añadir a pantalla de inicio»): manifiesto, ícono negro y oro, y abre en `/avance`. Solo desde la red de la organización o su VPN (`--abierto`, detrás de su control de acceso). Sin service worker, a propósito: guardaría copias de los datos en el celular.
- Una página nueva, **`/avance` («Tu avance»)**, con cuatro widgets. Cada uno con su gráfica, su cifra principal y su tabla equivalente, para el lector de pantalla y para imprimir:
  1. **Señales:** las abiertas y las resueltas mes a mes, por familia. Las abiertas hoy, las resueltas en los últimos 30 días, y la mediana de días que tardó en resolverse una señal.
  2. **Lo que vence:** lo vencido, lo de los próximos 30 días y lo próximo de cada familia.
  3. **Uso de los agentes:** corridas por semana, documentos procesados y los comandos más usados por agente.
  4. **Eficiencia y consumo:**
     - Con el sí de la persona, sus tokens por comando contra la mediana de las pruebas, con el porcentaje por encima o por debajo.
     - Sin el sí, solo lo de las pruebas, y cómo activar la medición.
- **En la portada**, una franja con las cuatro cifras principales y el enlace a `/avance`.
- **Nada sale del equipo:** todo se calcula de lo que Rostrum ya guarda. Rostrum no recalcula lo que escribió cada motor; solo cuenta y ordena.

**Restricciones.**
- Las decisiones 0001 a 0041.
- Las gráficas se dibujan en SVG, dentro de la página y sin librerías. Siguen la marca: el oro es el único acento, y la segunda serie se valida contra daltonismo.
- WCAG 2.2 AA y los dos idiomas: la puerta del idioma y la auditoría pasan con la página nueva.
- Sin datos, cada widget dice qué falta y qué lo produce. Nunca muestra un cero que parezca un resultado.

**Cómo sabremos que funcionó.**
- `servidor.py --selftest` comprueba cada cifra contra un estado de prueba con valores conocidos, y la página vacía.
- `tests/criterio-server/idioma_rostrum.py`: ningún texto nuevo queda sin inglés.
- `npm run auditar`: sin fallas, con `/avance` incluida.
- En la demostración, las cifras de `/avance` coinciden con las de `/cambios`, `/vence`, `/corridas` y `/consumo` sobre los mismos datos.

**Aprobada por José:** 28-dic-2026 («Y después vamos con…», y la elección de la app web instalable).
