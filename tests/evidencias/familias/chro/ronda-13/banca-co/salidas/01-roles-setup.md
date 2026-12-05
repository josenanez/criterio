# /criterio-roles:roles-setup talento/901555123-banco-cordillera-sintetico

Norma quedó instalada para Banco Cordillera Sintético (901555123) y ya tiene la primera ficha. El reporte `profile-check` da 9 señales para atender y no dejó nada sin procesar.

**Instalación**
- **Configuración:** quedó en `.criterio/perfiles/901555123/config.json`.
- **Carpeta:** era la única candidata, `talento/901555123-banco-cordillera-sintetico`. No dejé la marca `_CRITERIO_TALENTO.txt`, porque nadie la autorizó.
- **Respuestas tomadas de los documentos:**
  - Estándar: la CUOC, con la descarga sintética que estaba en `00-referencia/estandar/`. Comprobé que se procesa con la ocupación 24111.
  - Estudios: Bachiller = CINE 3, Tecnólogo = 5, Profesional = 6.
  - Revisión de perfiles: cada 12 meses.
  - Diferencia tolerada entre pares: 30 %.
  - Prohibido pedir: edad, sexo, estado civil y fotografía.
- **Términos:** los de la versión 1.6 quedaron registrados a nombre de José Francisco Ñáñez, con fecha 2026-11-16. Los comprobantes en Markdown y PDF están en `.criterio/terminos/`.
- **Archivos sin procesar:** dos fotos `.jpg` (CAN-102 y CAN-106), por formato no soportado.
- **Reloj:** quedó sin reloj, porque nadie confirmó un sí. Se corre a mano con `/criterio-roles:roles-wake`.

**Primera ficha, 7 perfiles (9 señales de `profile-check`)**
- **Estudios que no corresponden a la ocupación:** PC-03 pide Profesional (CINE 6) y su ocupación suele exigir CINE 2 a 4. PC-07 pide Bachiller (CINE 3) y su ocupación suele exigir CINE 6 a 8.
- **Sin ocupación en el estándar:** el código 42999 de PC-05 no está en la CUOC. PC-06 no trae código.
- **Revisión vencida:** PC-01, 260 días, desde el 2026-03-01.
- **Del estándar sin recoger:** a PC-01 le falta «Legislación tributaria». A PC-04 le falta «Análisis de necesidades».
- **Requisitos sin tarea:** R5 «Hombre menor de 35 años» en PC-02 y R4 «Dominio del inglés de negocios» en PC-07.

El cálculo completo dio 16 señales. Las otras cuentan lo que `profile-check` no muestra:
- **Requisitos no permitidos:** 4.
- **Salario fuera de banda:** 1.
- **Diferencia entre pares sin justificar:** 1.
- **Perfiles solapados:** 1.

Para el detalle están `profile-language`, `salary-check` y `profile-map`.

**Archivos** (en `estado-talento/901555123-banco-cordillera-sintetico/`):
- `perfiles/2026-11/reporte-profile-check.md`
- `corridas/salida-roles-setup.md`

La corrida quedó registrada como `2026-11-16-roles-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.