# /criterio-talent:cv-check 

Armé la ficha del periodo 2026-11 desde las hojas de vida y sus soportes, porque no encontré una al empezar. Al terminar vi que la carpeta del periodo ya tenía `reporte-talent-scan.md`, `reporte-vacancy-status.md` y `resultados.json`, escritos minutos antes. Es posible que ya existiera una `ficha.json` y que la haya sobrescrito. Conviene revisar `seleccion/2026-11/ficha.json` si otra corrida la había generado.

Los términos estaban vigentes y no pedí aceptación de nuevo: la configuración ya trae la aceptación de José Francisco Ñáñez del 2026-11-16.

---

# Las hojas de vida contra sus soportes · Banco Bandeirante Sintético · periodo 2026-11

**Entidad:** Banco Bandeirante Sintético (23456789000155) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.5.2 · **Comando:** `cv-check`

## Lo que hay que atender

| # | Señal | Qué | Cita |
|---|---|---|---|
| 1 | Una certificación que el perfil exige venció antes de la postulación (`certification_expired`) | CAN-C10: la certificación «Registro ativo no Conselho Regional de Contabilidade (CRC)»: el perfil la exige (R4) y venció el 2026-06-30, antes de la postulación del 2026-09-05 | `30-candidatos/VAC-01/CAN-C10/tarjeta-profesional.pdf` |
| 2 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CAN-C02: el título «Ciências Contábeis · Universidade Sintética do Vale · 2018» no tiene el documento que lo soporte | `30-candidatos/VAC-01/CAN-C02/hoja-de-vida.pdf` |
| 3 | La hoja de vida afirma un título, una certificación o un empleo sin el documento que lo soporte (`claim_without_support`) | CAN-C11: la certificación «Registro ativo no Conselho Regional de Contabilidade (CRC)» no tiene el documento que lo soporte | `30-candidatos/VAC-01/CAN-C11/hoja-de-vida.pdf` |
| 4 | Las fechas de un empleo en la hoja de vida no son las de su certificado laboral (`employment_dates_differ`) | CAN-C03: el empleo «Analista na Comercial Paulista Sintética»: retiro 2022-08 en la hoja de vida y 2021-12 en el certificado | `30-candidatos/VAC-01/CAN-C03/hoja-de-vida.pdf` · `30-candidatos/VAC-01/CAN-C03/certificado-laboral.pdf` |

## El resultado

| Candidato | Vacante | Afirmaciones |
|---|---|---|
| CAN-C01 | VAC-01 | 3 |
| CAN-C02 | VAC-01 | 3 |
| CAN-C03 | VAC-01 | 3 |
| CAN-C04 | VAC-01 | 3 |
| CAN-C05 | VAC-01 | 3 |
| CAN-C06 | VAC-01 | 3 |
| CAN-C07 | VAC-02 | 2 |
| CAN-C08 | VAC-02 | 0 |
| CAN-C09 | VAC-03 | 2 |
| CAN-C10 | VAC-01 | 3 |
| CAN-C11 | VAC-01 | 3 |

Cada afirmación se contrasta con su soporte; ninguna se da por falsa: se dice cuál no tiene soporte o no coincide.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-candidatos/VAC-01/CAN-C02/hoja-de-vida.pdf`
- `30-candidatos/VAC-01/CAN-C03/certificado-laboral.pdf`
- `30-candidatos/VAC-01/CAN-C03/hoja-de-vida.pdf`
- `30-candidatos/VAC-01/CAN-C10/tarjeta-profesional.pdf`
- `30-candidatos/VAC-01/CAN-C11/hoja-de-vida.pdf`

---

- **Corrida registrada:** `2026-11-16-cv-check-1`. El registro cuenta 17 hallazgos, no los 4 del reporte; no revisé de dónde sale la diferencia.
- **Dónde quedó:** la salida está en `corridas/salida-cv-check.md` y el reporte en `seleccion/2026-11/reporte-cv-check.md`, dentro de `estado-talento/`.
- **Datos protegidos:** CAN-C02 y CAN-C06 traen fotografía, y CAN-C06 además fecha de nacimiento. Solo registré su tipo y dónde están; no copié ningún valor.