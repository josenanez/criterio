# /criterio-claims:approval-check 

La aprobación y la autorización: hay 6 señales abiertas. Dos piezas se publicaron antes de su aprobación, dos bases de contactos no tienen autorización para mercadeo y dos piezas pagadas a influenciadores no se identifican como publicidad. Los términos 1.6 ya estaban vigentes y aceptados, así que no hizo falta pedir una aceptación nueva.

# La aprobación y la autorización · Lojas Paulistas Sintéticas · periodo 2026-11

**Entidad:** Lojas Paulistas Sintéticas (33123456000190) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Lucía, versión 1.2.0 · **Comando:** `approval-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una pieza se publicó sin la aprobación que pide la política, o antes de ella (`piece_published_unapproved`) | P-05 · Feito em casa: se publicó el 2026-10-12 y se aprobó el 2026-10-15, después | — | — | 3 | `10-piezas/registro_de_pecas.xlsx` fila 6 |
| 2 | Una pieza se publicó sin la aprobación que pide la política, o antes de ella (`piece_published_unapproved`) | P-42 · Devoluções: se publicó el 2026-10-14 y se aprobó el 2026-10-16, después | — | — | 2 | `10-piezas/registro_de_pecas.xlsx` fila 11 |
| 3 | Una base de contactos usada en una campaña no tiene autorización para mercadeo (`contact_base_without_consent`) | B-02: la usa la campaña C-02 y el registro de bases no le da autorización para mercadeo | — | — | — | `50-campanas/plano_de_marketing.xlsx` fila 3 · `40-bases/registro_de_bases_de_contatos.xlsx` fila 3 |
| 4 | Una base de contactos usada en una campaña no tiene autorización para mercadeo (`contact_base_without_consent`) | B-12: la usa la campaña C-12 y el registro de bases no le da autorización para mercadeo | — | — | — | `50-campanas/plano_de_marketing.xlsx` fila 6 · `40-bases/registro_de_bases_de_contatos.xlsx` fila 5 |
| 5 | Una pieza pagada a un influenciador no se identifica como publicidad (`sponsored_content_unidentified`) | P-04 · Resenha de uma criadora: es una pieza pagada a @criadora_sintetica y no se identifica como publicidad | — | — | — | `10-piezas/registro_de_pecas.xlsx` fila 5 |
| 6 | Una pieza pagada a un influenciador no se identifica como publicidad (`sponsored_content_unidentified`) | P-32 · Visita de um criador: es una pieza pagada a @criador_convidado_sintetico y no se identifica como publicidad | — | — | — | `10-piezas/registro_de_pecas.xlsx` fila 10 |

## El resultado

| Pieza | Canal | Publicada | Aprobada | Aprobó | Pagada a un influenciador | Identificada |
|---|---|---|---|---|---|---|
| P-01 · Entrega em um dia | Televisão | 2026-10-03 | 2026-09-28 | Jurídico | no | — |
| P-02 · Preço baixo | Imprensa | 2026-10-06 | 2026-10-02 | Jurídico | no | — |
| P-03 · Recomendação | Redes sociais | 2026-10-08 | 2026-10-07 | Jurídico | no | — |
| P-04 · Resenha de uma criadora | Instagram | 2026-10-10 | 2026-10-09 | Jurídico | sí | no |
| P-05 · Feito em casa | Mídia exterior | 2026-10-12 | 2026-10-15 | Jurídico | no | — |
| P-06 · A nova coleção | TikTok | 2026-10-20 | 2026-10-18 | Jurídico | no | — |
| P-12 · Atendimento rápido | Rádio | 2026-10-05 | 2026-10-01 | Jurídico | no | — |
| P-22 · Material escolar | Imprensa | 2026-10-07 | 2026-10-03 | Jurídico | no | — |
| P-32 · Visita de um criador | Instagram | 2026-10-14 | 2026-10-13 | Jurídico | sí | no |
| P-42 · Devoluções | Redes sociais | 2026-10-14 | 2026-10-16 | Jurídico | no | — |

| Base de contactos | Campaña | En el registro | Autorización para mercadeo |
|---|---|---|---|
| B-01 | C-01 | sí | sí |
| B-02 | C-02 | sí | no |
| B-12 | C-12 | sí | no |

Quién aprueba cada pieza lo fija la política de publicidad de la organización.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-piezas/registro_de_pecas.xlsx`
- `40-bases/registro_de_bases_de_contatos.xlsx`
- `50-campanas/plano_de_marketing.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cmo/FUENTES.es.md)

La corrida quedó registrada como `2026-11-25-approval-check-1`. El texto mostrado está en `corridas/salida-approval-check.md`, dentro de la carpeta de estado de la entidad.