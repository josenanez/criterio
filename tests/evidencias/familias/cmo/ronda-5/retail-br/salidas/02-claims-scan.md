# /criterio-claims:claims-scan 

Los términos estaban vigentes y la ficha del periodo ya existía. La revisé contra las piezas, los soportes y los reglamentos de las promociones, coincide y no la cambié.
El inventario marca como «fuera de lugar» las piezas, los reglamentos y algunos archivos de campañas, pero ya están en la carpeta que recomienda la estructura. No moví nada.

# Qué cambió en las piezas · Lojas Paulistas Sintéticas · periodo 2026-10

**Entidad:** Lojas Paulistas Sintéticas (33123456000190) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Lucía, versión 1.2.0 · **Comando:** `claims-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una pieza se publicó sin la aprobación que pide la política, o antes de ella (`piece_published_unapproved`) | P-05 · Feito em casa: se publicó el 2026-10-12 y se aprobó el 2026-10-15, después | — | — | 3 | `10-piezas/registro_de_pecas.xlsx` fila 6 |
| 2 | Una pieza se publicó sin la aprobación que pide la política, o antes de ella (`piece_published_unapproved`) | P-42 · Devoluções: se publicó el 2026-10-14 y se aprobó el 2026-10-16, después | — | — | 2 | `10-piezas/registro_de_pecas.xlsx` fila 11 |
| 3 | Una afirmación de una pieza aprobada no tiene un soporte en la carpeta de soportes (`claim_without_substantiation`) | P-03: «9 em cada 10 clientes nos recomendam.» no tiene un soporte en la carpeta de soportes | — | — | — | `10-piezas/peca_P-03.pdf` |
| 4 | Una afirmación de una pieza aprobada no tiene un soporte en la carpeta de soportes (`claim_without_substantiation`) | P-12: «Atendimento em menos de 5 minutos em todas as lojas.» no tiene un soporte en la carpeta de soportes | — | — | — | `10-piezas/peca_P-12.pdf` |
| 5 | Una base de contactos usada en una campaña no tiene autorización para mercadeo (`contact_base_without_consent`) | B-02: la usa la campaña C-02 y el registro de bases no le da autorización para mercadeo | — | — | — | `50-campanas/plano_de_marketing.xlsx` fila 3 · `40-bases/registro_de_bases_de_contatos.xlsx` fila 3 |
| 6 | Una base de contactos usada en una campaña no tiene autorización para mercadeo (`contact_base_without_consent`) | B-12: la usa la campaña C-12 y el registro de bases no le da autorización para mercadeo | — | — | — | `50-campanas/plano_de_marketing.xlsx` fila 6 · `40-bases/registro_de_bases_de_contatos.xlsx` fila 5 |
| 7 | Una afirmación comparativa no cita su fuente ni su fecha (`comparative_claim_without_source`) | P-02: «O menor preço do mercado na cesta básica.» compara con la competencia y la pieza no dice su fuente ni su fecha | — | — | — | `10-piezas/peca_P-02.pdf` |
| 8 | Una afirmación comparativa no cita su fuente ni su fecha (`comparative_claim_without_source`) | P-22: «Mais barato que qualquer outra rede em material escolar.» compara con la competencia y la pieza no dice su fuente ni su fecha | — | — | — | `10-piezas/peca_P-22.pdf` |
| 9 | Una promoción no publica su vigencia o sus condiciones de modo y lugar (`promotion_terms_missing`) | Aniversário: sus bases no publican el fin | — | — | — | `30-promociones/regulamento_promocao_aniversario.pdf` |
| 10 | Una promoción no publica su vigencia o sus condiciones de modo y lugar (`promotion_terms_missing`) | Pontos em dobro: sus bases no publican el fin | — | — | — | `30-promociones/regulamento_promocao_pontos_em_dobro.pdf` |
| 11 | Una pieza pagada a un influenciador no se identifica como publicidad (`sponsored_content_unidentified`) | P-04 · Resenha de uma criadora: es una pieza pagada a @criadora_sintetica y no se identifica como publicidad | — | — | — | `10-piezas/registro_de_pecas.xlsx` fila 5 |
| 12 | Una pieza pagada a un influenciador no se identifica como publicidad (`sponsored_content_unidentified`) | P-32 · Visita de um criador: es una pieza pagada a @criador_convidado_sintetico y no se identifica como publicidad | — | — | — | `10-piezas/registro_de_pecas.xlsx` fila 10 |

## El resultado

**Piezas en el registro:** 10 · **Afirmaciones en la ficha:** 10 · **Promociones:** 3 · **Bases de contactos en uso:** 3.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-piezas/peca_P-02.pdf`
- `10-piezas/peca_P-03.pdf`
- `10-piezas/peca_P-12.pdf`
- `10-piezas/peca_P-22.pdf`
- `10-piezas/registro_de_pecas.xlsx`
- `30-promociones/regulamento_promocao_aniversario.pdf`
- `30-promociones/regulamento_promocao_pontos_em_dobro.pdf`
- `40-bases/registro_de_bases_de_contatos.xlsx`
- `50-campanas/plano_de_marketing.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cmo/FUENTES.es.md)