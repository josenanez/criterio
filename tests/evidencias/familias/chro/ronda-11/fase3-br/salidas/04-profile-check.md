# /criterio-roles:profile-check 

Corrí `profile-check` para el periodo 2026-10 de Banco do Brasil Sul (sintetizado), con corte al 2026-10-15. El reporte salió con la tabla de perfiles vacía. Eso quiere decir que no había perfiles en la ficha del periodo contra los que comparar, así que no se revisó ninguna ocupación.

- **Términos:** ya estaban vigentes (versión 1.6, aceptada con la 1.6.0). No tuve que registrar la aceptación de José Francisco Ñáñez.
- **Reporte:** dice «Nada abierto en lo que procesa este comando» y «Todo lo que llegó se procesó». No hizo preguntas.
- **Reporte guardado:** está en `estado-talento/00000000000272-banco-do-brasil-sul-sintetizado/perfiles/2026-10/reporte-profile-check.md`.
- **Salida de la corrida:** copié el reporte completo a `corridas/salida-profile-check.md`, en la misma carpeta de estado.
- **Corrida registrada:** quedó como `2026-10-15-profile-check-1`. El registro cuenta 1 hallazgo, aunque el reporte dice que no hay nada abierto. No lo investigué.
- **Periodo de la configuración:** apunta a 2026-09, pero pasé 2026-10 porque es el periodo del caso.

Si esperabas ver perfiles en la tabla, falta correr `/criterio-roles:roles-scan` para llevar los de `10-perfiles/` a la ficha del periodo.