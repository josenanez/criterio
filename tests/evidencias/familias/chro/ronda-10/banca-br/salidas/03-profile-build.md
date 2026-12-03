# /criterio-roles:profile-build 

No armé el borrador del perfil: la descarga de la CBO que tiene configurada solo trae el código y el título de cada ocupación.

**Términos:** el motor los da por vigentes (versión 1.5.2, aceptados por José Francisco Ñáñez el 2026-11-16).

**La ocupación elegida:** el argumento no traía código ni cargo. Tomé la respuesta sugerida a partir de los documentos: **4211-25 · Operador de caixa**. Es la única ocupación de la descarga sin perfil en la ficha, y el perfil `PC-05_caixa.docx` usa el código 4211-99, que no existe en la CBO.

**Por qué no hay borrador:** el motor devolvió la ocupación sin actividades, destrezas, conocimientos ni nivel. Sin actividades no hay de dónde sacar las tareas ni a qué atar cada requisito, y escribirlas de memoria sería inventarlas. Por eso no dejé nada en `perfiles/borradores/`.

**Qué hace falta para volver a correrlo:**
- Agregar a `00-referencia/cbo/` el archivo del perfil ocupacional de la CBO 2002, que es el que trae las actividades, y apuntarlo con `/criterio-roles:roles-setup`.
- Llenar `education.levels` en la configuración, que está vacío. Aun así, la CBO no da el nivel de estudios que exige la ocupación.
- Lo que decide la persona (si acepta experiencia en lugar del título, qué requisitos son indispensables y qué excluye) queda pendiente hasta que exista el borrador.

Lo que mostré está entero en `<espacio>/estado-talento/23456789000155-banco-bandeirante-sintetico/corridas/salida-profile-build.md`. La corrida quedó registrada como `2026-11-16-profile-build-1`.