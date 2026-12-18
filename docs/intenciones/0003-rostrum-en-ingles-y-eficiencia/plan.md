# 0003 · Plan

| # | Paso | Archivos | Prueba |
|---|---|---|---|
| 1 | El idioma de la petición. Orden: `?l=`, galleta `rostrum_l`, `language` del mapa, `report.language` de los agentes, `CRITERIO_IDIOMA` | `servidor.py` (`Manejador.idioma`, `lengua_de_agentes`) | selftest: inglés, español y galleta |
| 2 | La página se arma en español y se sirve traducida. Las cifras y los nombres propios van como `{0}`; las líneas armadas, parte por parte; lo del agente va entre `<!--agente-->` y `<!--/agente-->`, con su `lang` | `servidor.py` (`traducir`, `en_ingles`, `molde`) | selftest: el reporte es igual en los dos idiomas |
| 3 | El catálogo. `familias` lo genera `scripts/familias.py` desde cada `familia.json` y cada `eficiencia.json`; `mensajes` y `neutros` se escriben a mano | `rostrum-ingles.json`, `scripts/familias.py` | `familias.py --check` |
| 4 | La puerta del idioma, en `verificar.py` | `tests/criterio-server/idioma_rostrum.py` | 0 textos de Rostrum sin traducir |
| 5 | La eficiencia en `/consumo` | `servidor.py` (`seccion_eficiencia`), `scripts/consumo_pruebas.py` | selftest y `consumo_pruebas.py --check` |
| 6 | Dos defectos encontrados en el camino: la ruta de `/consumo` salía escapada dos veces, y la frase de una decisión mezclaba el nombre de la persona con el texto de Rostrum | `servidor.py` | la puerta del idioma |
| 7 | Accesibilidad. El enlace de idioma tiene un área táctil de 44 px | `servidor.py` (CSS) | `npm run auditar` |
| 8 | Los videos de uso de CHRO, CDO, CRO, CMO y CTO, grabados en el Mac | `docs/video/uso/guiones/*` | la transcripción de cada uno |
| 9 | La prueba con VoiceOver, en los dos idiomas | `tests/criterio-server/accesibilidad/LECTOR.md` | la hace José |
