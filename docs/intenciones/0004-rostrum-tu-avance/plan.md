# 0004 · Plan

| # | Paso | Archivos | Prueba | Tokens estimados |
|---|---|---|---|---|
| 1 | Las cifras: una función por widget, con lo que Rostrum ya calcula (`historia`, `pendientes_con_fecha`, `indice`, `consumo`) | `servidor.py` (`avance()`) | selftest con un estado de cifras conocidas | ~0,4 M |
| 2 | Las gráficas en SVG: barras abiertas y resueltas por mes, línea de corridas por semana y barras de consumo contra la mediana. Cada una con su tabla equivalente | `servidor.py` (`grafica_*`) | paleta validada; auditoría axe y W3C | ~0,6 M |
| 3 | La página `/avance` y la franja de la portada | `servidor.py` (`vista_avance`, `portada`) | selftest: ruta, 200, la página vacía | ~0,3 M |
| 4 | El inglés de los textos nuevos | `rostrum-ingles.json` | `idioma_rostrum.py` | ~0,2 M |
| 5 | Documentación: README del servidor en español e inglés, y la página de Rostrum en el portal | README, portal | `familias.py --check`, `compilar-sin-red.sh` | ~0,3 M |
| 6 | Auditoría de accesibilidad y la verificación completa | — | `npm run auditar`, `verificar.py` | ~0,2 M |
| 7 | Versión de Rostrum 1.9.0 y liberación (con tu «aprobado») | registro | `registro.py verificar` | ~0,1 M |

Total estimado: unos 2 M tokens de trabajo. No corre ninguna ronda con agentes.
