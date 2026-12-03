# /criterio-roles:profile-language 

Corrí `profile-language` para Banco do Brasil Sul (sintetizado), periodo 2026-10, pero no revisó ningún perfil. El motor registró `perfiles: 0` en ese periodo, así que ningún requisito se comparó con las reglas.

Los términos vigentes (versión 1.6) ya estaban aceptados, así que no registré ninguna aceptación nueva.

Esto dice el reporte:
- **Reglas que aplicó:** edad, sexo, estado civil y fotografía, todas por la política de selección de la organización.
- **Requisitos señalados:** ninguno. La tabla de perfiles con requisitos que piden algo que no se puede pedir salió vacía.
- **Fuentes:** el reporte no cita ningún documento.

Los dos perfiles (`perfil_analista-credito` y `perfil_analista-sistemas`) están en `cache/10-perfis`. La única ficha que hay es la de 2026-09, y el motor la procesó sin requisitos. No corrí 2026-09, porque el periodo no venía en el argumento y no quise elegirlo por mi cuenta. Si quiere revisar esos perfiles, hay que volver a correr `roles-scan` para 2026-10 o correr este comando con `--period 2026-09`.

Dejé la salida en `estado-talento/00000000000272-banco-do-brasil-sul-sintetizado/corridas/salida-profile-language.md`. La corrida quedó registrada como `2026-10-15-profile-language-1`, y el motor le contó 1 hallazgo.