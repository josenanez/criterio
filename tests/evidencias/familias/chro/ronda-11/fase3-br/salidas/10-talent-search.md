# /criterio-talent:talent-search 

No pude armar la búsqueda de VG-15: el motor pide un perfil procesado por Norma que todavía no existe.

**Entidad:** Banco do Brasil Sul (sintetizado), 00000000000272. Los términos (versión 1.6.0) ya estaban aceptados el 2026-10-15 a nombre de José Francisco Ñáñez, así que no hubo que registrarlos de nuevo.

**Vacante:** el argumento no la traía. El registro `20-vagas/vagas_2026-09-30.xlsx` tiene dos vacantes, y las dos están cerradas:
- **VG-12:** analista de sistemas, abierta el 2026-07-01 y cerrada el 2026-08-25.
- **VG-15:** analista de crédito, abierta el 2026-08-10 y cerrada el 2026-09-10.

Respuesta sugerida: VG-15, la más reciente.

**Resultado:** el motor respondió:

> el perfil perfil_analista-credito.docx no está entre los que procesó Norma

Por eso no hay cadenas de búsqueda ni personas de la base interna que mostrar. El perfil tiene que pasar antes por Norma (criterio-roles), con `/criterio-roles:roles-setup` y después `/criterio-roles:roles-scan` sobre `10-perfis/`.

Dejé la corrida registrada como `2026-10-15-talent-search-1`, con fecha 2026-10-15. El texto que muestro está en `<espacio>/estado-talento/00000000000272-banco-do-brasil-sul-sintetizado/corridas/salida-talent-search.md`.