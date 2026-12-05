# La ronda enfocada de la PMO · diciembre de 2026

Las dos capacidades nuevas de la PMO, corridas por sus agentes con Claude Code sin interfaz (`claude -p`, Sonnet), sobre el material fijo de cada plugin y contra sus respuestas conocidas. Corren la instalación y el comando nuevo; se califican solo sus señales.

| Carpeta | Agente | Material | Comandos | Señales | Tokens |
|---|---|---|---|---|---:|
| [vera](vera/) | Vera | `tests/criterio-portfolio/input`: PRY-003 (sembrado) y PRY-002 (sin señales de beneficios) | portfolio-setup, benefits-check PRY-003, benefits-check PRY-002 | 2 de 2 · 0 de más | 2,33 M |
| [alba-PRD-QR](alba-PRD-QR/) | Alba | `tests/criterio-product/input/PRD-QR` | product-setup, product-requirements, intent-check | 2 de 2 · 0 de más | 2,12 M |
| [alba-PRD-NOMINA](alba-PRD-NOMINA/) | Alba | `tests/criterio-product/input/PRD-NOMINA`, el control | product-setup, product-requirements, intent-check | 0 de 0 · 0 de más | 2,56 M |

Antes de correr se corrigió un defecto del material: la respuesta conocida de REQ-001 citaba su `intent.md` y su `spec.md`, pero los archivos no estaban en el material (commit 00045852).
