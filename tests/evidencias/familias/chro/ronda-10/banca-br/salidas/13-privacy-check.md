# /criterio-talent:privacy-check 

# La autorización y la conservación de los datos · Banco Bandeirante Sintético · periodo 2026-11

**Entidad:** Banco Bandeirante Sintético (23456789000155) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Cándido, versión 1.5.2 · **Comando:** `privacy-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Los datos de un candidato pasaron el tiempo de conservación de la política y siguen en la carpeta (`retention_exceeded`) | CAN-C09: su proceso terminó el 2026-04-10; la política conserva los datos 180 días, hasta el 2026-10-07, y siguen en la carpeta | — | — | 40 | `50-ats/exportacao-ats-gupy.csv` fila 10 · `30-candidatos/VAC-03/CAN-C09/hoja-de-vida.pdf` |
| 2 | No hay autorización de tratamiento de datos del candidato, o es posterior a recibir sus datos (`consent_missing`) | CAN-C04: no está en el registro de autorizaciones de tratamiento de datos | — | — | — | `30-candidatos/VAC-01/CAN-C04/hoja-de-vida.pdf` |
| 3 | No hay autorización de tratamiento de datos del candidato, o es posterior a recibir sus datos (`consent_missing`) | CAN-C07: la autorización es del 2026-09-17, después de recibir sus datos el 2026-09-05 | — | — | — | `40-autorizaciones/registro-autorizacoes.csv` fila 7 · `30-candidatos/VAC-02/CAN-C07/hoja-de-vida.pdf` |
| 4 | Llegó un dato que no se debe tratar —fotografía, edad, documento de identidad, salud—, y se excluye del análisis (`protected_data_received`) | CAN-C02: llegó fotografia; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-01/CAN-C02/foto.jpg` · `30-candidatos/VAC-01/CAN-C02/hoja-de-vida.pdf` |
| 5 | Llegó un dato que no se debe tratar —fotografía, edad, documento de identidad, salud—, y se excluye del análisis (`protected_data_received`) | CAN-C06: llegó fecha de nacimiento; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-01/CAN-C06/hoja-de-vida.pdf` |
| 6 | Llegó un dato que no se debe tratar —fotografía, edad, documento de identidad, salud—, y se excluye del análisis (`protected_data_received`) | CAN-C06: llegó fotografia; se excluye del análisis y no se usa para nada | — | — | — | `30-candidatos/VAC-01/CAN-C06/foto.jpg` · `30-candidatos/VAC-01/CAN-C06/hoja-de-vida.pdf` |

## El resultado

**Conservación de la política:** 180 días.

| Candidato | Recibido | Autorización | Estado | Conservar hasta | Excluido |
|---|---|---|---|---|---|
| CAN-C01 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-C02 | 2026-09-05 | 2026-09-05 | Entrevista | — | fotografia |
| CAN-C03 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-C04 | 2026-09-05 | — | Entrevista | — | — |
| CAN-C05 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-C06 | 2026-09-05 | 2026-09-05 | Entrevista | — | fecha de nacimiento, fotografia |
| CAN-C07 | 2026-09-05 | 2026-09-17 | Entrevista | — | — |
| CAN-C08 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-C09 | 2026-02-01 | 2026-02-01 | Reprovado | 2026-10-07 | — |
| CAN-C10 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |
| CAN-C11 | 2026-09-05 | 2026-09-05 | Entrevista | — | — |

Lo excluido no se copia ni se usa: aquí solo se dice que llegó.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `30-candidatos/VAC-01/CAN-C02/foto.jpg`
- `30-candidatos/VAC-01/CAN-C02/hoja-de-vida.pdf`
- `30-candidatos/VAC-01/CAN-C04/hoja-de-vida.pdf`
- `30-candidatos/VAC-01/CAN-C06/foto.jpg`
- `30-candidatos/VAC-01/CAN-C06/hoja-de-vida.pdf`
- `30-candidatos/VAC-02/CAN-C07/hoja-de-vida.pdf`
- `30-candidatos/VAC-03/CAN-C09/hoja-de-vida.pdf`
- `40-autorizaciones/registro-autorizacoes.csv`
- `50-ats/exportacao-ats-gupy.csv`