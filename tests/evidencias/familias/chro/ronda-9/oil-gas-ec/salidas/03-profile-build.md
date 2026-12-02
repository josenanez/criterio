# /criterio-roles:profile-build 

No escribí ningún borrador: el comando necesita una ocupación y ni el argumento ni el estándar traen una que se pueda usar.

- **Términos:** vigentes, versión 1.6, aceptados por José Francisco Ñáñez el 2026-11-16.
- **El argumento** no trae un código de ocupación ni el nombre de un cargo.
- **Lo que sugerían los documentos** era el único perfil sin ocupación: PO-04 · Auxiliar de bodega de campo (`10-perfiles/PO-04_auxiliar-de-bodega-de-campo.docx`, «Ocupación (ONET): sin código»).
- **El estándar no tiene una ocupación para ese cargo.** La descarga `00-referencia/onet-31-0-sintetico` solo trae dos:
  - 47-5071.00 · Roustabouts, Oil and Gas
  - 47-1011.00 · First-Line Supervisors of Construction and Extraction Workers

  Ninguna habla de bodega, almacén, materiales ni montacargas.
- **No hay índice de nombres de cargo:** a la descarga le falta el archivo `Alternate Titles` de O*NET, así que no se puede buscar un cargo por su nombre.

Como pide la prueba, lo dije y terminé, sin asignarle al cargo una ocupación inventada.

Para seguir hace falta una de dos cosas: el código de una ocupación que esté en la descarga, o una descarga de O*NET 31.0 en `00-referencia/` que incluya la ocupación de bodega y su `Alternate Titles`. Con eso se corre `/criterio-roles:profile-build <código>`.

La corrida quedó registrada como `2026-11-16-profile-build-1`, con la salida en `estado-talento/1792876543001-operadora-petrolera-del-oriente-sintetica/corridas/salida-profile-build.md`. Como no había código de ocupación, en el registro puse `sin-ocupacion` como identificador del caso.