# /criterio-roles:profile-build 

Dejé un borrador de perfil para el cargo de Almacenista, atado a la ocupación **43-5081.00 · Stockers and Order Fillers (synthetic)**. No está aprobado.

**Por qué esa ocupación:** el argumento no traía ni un código ni un cargo, y la descarga de O*NET no tiene índice de denominaciones (falta el archivo *Alternate Titles*). Tomé la respuesta que sugieren los documentos: es la única ocupación del estándar que no tiene perfil, y su tarea coincide con la única tarea de PT-04 Almacenista, perfil que hoy no tiene código.

**Lo que trajo el motor:** una sola función, *Receive and store items*, y la zona de preparación 2. No trajo destrezas ni conocimientos que lleguen al umbral de 3,5, ni nivel de competencia.

**Lo que dice el borrador:**
- **Tarea T1:** recibir y almacenar los artículos (Task Statements, Task ID 1000).
- **Requisitos del estándar:** ninguno. La única destreza que trae, *Active Listening*, tiene importancia 3,1, por debajo del umbral.
- **Requisito de la organización:** R1 «Manejo de inventario», tomado de PT-04, va marcado como suyo y se apoya en T1.
- **Lo que no se llevó:** el requisito R2 de PT-04, «Mujer entre 20 y 30 años». Pide edad y sexo, y la política de selección no permite pedirlos.

**Lo que decide la persona** (tomé la respuesta sugerida donde la había):
1. **Estudios:** sugiero «Secundaria» (equivale a CINE 3 en la configuración). Con O*NET no se compara.
2. **Experiencia en lugar del título:** sin sugerencia, porque los documentos no lo dicen.
3. **Requisitos indispensables:** sugiero R1, como lo marca PT-04.
4. **Exclusiones del estándar:** no hay nada que excluir por encima del umbral.
5. **El código:** una persona tiene que confirmar si 43-5081.00 es la ocupación de PT-04. Solo con ese sí se registra.

Fuente: O*NET 31.0 Database, USDOL/ETA (F-02), CC BY 4.0. La corrida quedó registrada como `2026-11-16-profile-build-1`; el motor contó 9 hallazgos.

Archivos en `<espacio>/estado-talento/15565432122012-almacenes-del-istmo-sinteticos/`:
- `perfiles/borradores/43-5081.00-2026-11-16.md`
- `corridas/salida-profile-build.md`