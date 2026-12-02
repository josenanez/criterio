# /criterio-roles:profile-build 

No armé ningún borrador de perfil: el argumento no trae una ocupación ni un cargo, y los documentos no muestran ninguna ocupación que necesite un perfil nuevo.

Los términos están vigentes: criterio-roles 1.4.0, términos 1.6, aceptados el 2026-11-16 por José Francisco Ñáñez. No hizo falta registrarlos de nuevo.

**Por qué no hay ocupación de la que partir:**
- **El estándar ya está cubierto.** La CUOC sintética trae cuatro ocupaciones (24211, 41101, 24111 y 12190) y cada una ya tiene perfil (PV-01/02, PV-03, PV-04 y PV-07). Sus ocupaciones afines también lo tienen.
- **Ninguna vacante está sin perfil.** Las cuatro (VAC-A1 a VAC-A4) apuntan a un perfil que existe.
- **Los dos perfiles sin ocupación no encuentran una en el estándar:**
  - PV-05 · Mensajero trae el código 96299, y el motor responde «el código 96299 no está en CUOC».
  - PV-06 · Coordinador de cuentas no trae código, y ningún nombre de cargo del estándar coincide con el suyo ni con el de mensajero.

**Lo que tiene que decidir una persona:**
- Qué ocupación o cargo quiere perfilar. Con un código CUOC o el nombre del cargo, el comando se puede volver a correr.
- Qué hacer con PV-05 y PV-06: cargar una descarga de la CUOC que traiga esas ocupaciones o asignarles una de las cuatro que ya están.

No escribí nada en `perfiles/borradores/` ni en `10-perfiles/`. La salida quedó en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/corridas/salida-profile-build.md`. La corrida quedó registrada como `2026-11-16-profile-build-1` sin `--caso`, porque no había código de ocupación que poner. El motor le anotó 14 hallazgos: son las señales que ya estaban abiertas en los perfiles, no salen de esta corrida.