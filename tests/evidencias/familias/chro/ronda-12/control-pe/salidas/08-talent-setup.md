# /criterio-talent:talent-setup talento/20601234567-servicios-andinos-control-sinteticos

Cándido quedó configurado para Servicios Andinos Control Sintéticos y los términos están aceptados. Pero la ficha de las hojas de vida no se escribió: `compute` reporta los 30 documentos de candidatos como «no está en la ficha». Falta correr `/criterio-talent:talent-scan`.

- **Configuración:** `.criterio/seleccion/20601234567-servicios-andinos-control-sinteticos/config.json`, para Perú (PEN), periodo 2026-11. Las respuestas salieron de los documentos, porque nadie contestó:
  - **Plazo de cobertura:** 40 días, de la política de selección.
  - **Conservación de datos:** 150 días, de la política de selección.
  - **Canales:** mínimo 2 por vacante, del procedimiento de selección.
  - **Estándar:** O*NET con umbral de importancia 3,5, de la política.
  - **Plazo de respuesta al candidato:** no lo puse, porque el procedimiento no lo dice.
  - **Rostrum:** no se publica.
  - **Estado:** `estado-talento/20601234567-servicios-andinos-control-sinteticos`.
- **Términos:** la versión 1.6 queda aceptada a nombre de José Francisco Ñáñez, con fecha 2026-11-16. Los comprobantes quedaron en `.criterio/terminos/aceptacion-criterio-talent-1.7.0-2026-11-16.md` y `.pdf`.
- **Inventario:** 51 documentos. Convertí 30 de los 31 documentos de candidatos. El diploma `.jpg` de CAN-506 no se pudo procesar: el formato no está soportado.
- **Vacantes contra el plazo de 40 días** (corte 2026-11-16, del reporte `vacancy-status`):

| Vacante | Perfil | Apertura | Tope | Cierre | Días |
|---|---|---|---|---|---|
| VAC-41 | SA-01 | 2026-10-10 | 2026-11-19 | — | 37 |
| VAC-43 | SA-02 | 2026-11-05 | 2026-12-15 | — | 11 |
| VAC-42 | SA-02 | 2026-05-01 | 2026-06-10 | 2026-06-19 | 49 |

  El reporte dice «nada abierto». VAC-41 vence en 3 días, el 2026-11-19. VAC-42 se cerró a los 49 días, 9 por encima del plazo; el reporte no lo marca.
- **No hice:**
  - La marca `_CRITERIO_TALENTO.txt` en la carpeta: no la pedí porque no había quien respondiera.
  - El reloj: queda «sin reloj». Se corre a mano con `/criterio-talent:talent-wake`.
  - La línea de la estrella de GitHub tampoco la dije.
- **Registro de la corrida:** `2026-11-16-talent-setup-1`, con lo mostrado guardado en `corridas/salida-talent-setup.md`.