# La prueba con lector de pantalla

Lo que axe y el validador del W3C no pueden decir: si una persona ciega llega a lo que busca. Se
hace a mano, con VoiceOver en un Mac (Cmd + F5 lo enciende) y Safari, sobre Rostrum con la
demostración y sobre josenanez.com. Cada tarea se hace solo con el teclado y el lector, sin mirar
la pantalla, y se anota si se logró, cuánto tomó y dónde se perdió.

## Rostrum (la demostración: `npm run auditar` la levanta; o `/criterio-server:server-demo`)

1. Desde la portada, llegar a lo que vence y decir cuál es la fecha más próxima y de qué agente es.
2. Abrir la familia CFO y decir cuántas señales abiertas tiene Clara.
3. En la página de un caso, decir qué señal lleva más cortes seguidos.
4. Dejar una pregunta para Fidel en el formulario de la portada y confirmar que se recibió.
5. En «El consumo», decir cuánto cuesta una pasada de Áurea en las pruebas.
6. Abrir y cerrar el menú en un teléfono (VoiceOver en el iPhone).
7. Cambiar Rostrum a inglés desde el menú («English») y comprobar que el lector cambia de voz.
8. En inglés, repetir las tareas 1 y 5. Lo que escribió un agente, como el texto de una señal, se sigue leyendo en el idioma del agente.
9. Volver al español («Español») y comprobar que la página siguiente sigue en español.

## josenanez.com

1. Desde la portada, llegar a la familia CISO y decir en cuántos países se probó.
2. En la página de agentes, recorrer la pirámide de hoy y la de ahora y decir qué cambia.
3. Usar la calculadora de una familia con tus cifras y leer el resultado.
4. Encontrar la instalación de la CFO y copiar el primer comando.
5. Cambiar el idioma a inglés y volver.

## Qué se anota

| Tarea | Se logró | Minutos | Dónde se perdió o qué leyó mal el lector |
|---|---|---|---|

Cada tropiezo es un defecto: va al registro de defectos con lo que dijo el lector, y se corrige
como cualquier otro.
