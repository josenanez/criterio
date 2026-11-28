# /criterio-claims:claims-setup mercadeo/33123456000190-lojas-paulistas-sinteticas

Soy Lucía. Pongo cada afirmación al lado de su soporte y cada pieza al lado de su aprobación; no apruebo piezas ni juzgo la creatividad.

**Carpeta:** apareció una sola carpeta candidata, `mercadeo/33123456000190-lojas-paulistas-sinteticas`, que tiene 00-politica/, 10-piezas/ a 50-campanas/. La tomé con un sí. El inventario sugiere mover las piezas, el registro de piezas, los reglamentos y dos archivos de campañas a otra carpeta. Lo dejo solo como sugerencia: no moví ni renombré nada.

**Respuestas sacadas de los documentos:**
- **Entidad:** Lojas Paulistas Sintéticas, CNPJ 33123456000190, Brasil (BRL).
- **Periodo:** 2026-10, porque es el periodo de los comparativos y del informe de resultados.
- **Publicar en Rostrum:** sí, porque la política no dice otra cosa.
- **Dónde guardo el estado:** `estado-mercadeo/33123456000190-lojas-paulistas-sinteticas`.
- **Tolerancias de la política:** hasta 5 % por encima del presupuesto de una campaña y hasta 2 % de diferencia entre un resultado y la plataforma.
- **Términos 1.6:** se mostraron tal cual. Los aceptó José Francisco Ñáñez el 2026-11-25.
  - El comprobante quedó en `.criterio/terminos/aceptacion-criterio-claims-1.2.0-2026-11-25.md` y en `.pdf`.
- **Marca:** `_CRITERIO_MERCADEO.txt` quedó en la carpeta.
- **Configuración:** `.criterio/piezas/33123456000190/config.json`.

Procesé las piezas, los soportes y los reglamentos, y crucé cada afirmación contra su soporte. El motor también encontró señales sobre aprobaciones, identificación como publicidad, bases de contactos y promociones. Esas las muestran `/criterio-claims:approval-check` y `/criterio-claims:promo-check`. La ley de publicidad de Brasil está por verificar y no sostiene ninguna señal.

# Cada afirmación con su soporte · Lojas Paulistas Sintéticas · periodo 2026-10

**Entidad:** Lojas Paulistas Sintéticas (33123456000190) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Lucía, versión 1.2.0 · **Comando:** `claim-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Una afirmación de una pieza aprobada no tiene un soporte en la carpeta de soportes (`claim_without_substantiation`) | P-03: «9 em cada 10 clientes nos recomendam.» no tiene un soporte en la carpeta de soportes | — | — | — | `10-piezas/peca_P-03.pdf` |
| 2 | Una afirmación de una pieza aprobada no tiene un soporte en la carpeta de soportes (`claim_without_substantiation`) | P-12: «Atendimento em menos de 5 minutos em todas as lojas.» no tiene un soporte en la carpeta de soportes | — | — | — | `10-piezas/peca_P-12.pdf` |
| 3 | Una afirmación comparativa no cita su fuente ni su fecha (`comparative_claim_without_source`) | P-02: «O menor preço do mercado na cesta básica.» compara con la competencia y la pieza no dice su fuente ni su fecha | — | — | — | `10-piezas/peca_P-02.pdf` |
| 4 | Una afirmación comparativa no cita su fuente ni su fecha (`comparative_claim_without_source`) | P-22: «Mais barato que qualquer outra rede em material escolar.» compara con la competencia y la pieza no dice su fuente ni su fecha | — | — | — | `10-piezas/peca_P-22.pdf` |

## El resultado

| Pieza | Afirmación | Soporte | En la carpeta | Comparativa | Fuente citada |
|---|---|---|---|---|---|
| P-01 | Entrega em 24 horas nas cidades principais. | `20-soportes/prazos_de_entrega.xlsx` | sí | no | — |
| P-02 | O menor preço do mercado na cesta básica. | `20-soportes/comparativo_de_precos_2026-10.pdf` | sí | sí | — |
| P-03 | 9 em cada 10 clientes nos recomendam. | — | no | no | — |
| P-04 | Meu pedido chegou no dia seguinte. | `20-soportes/prazos_de_entrega.xlsx` | sí | no | — |
| P-05 | Fabricado no país. | `20-soportes/certificado_de_origem.pdf` | sí | no | — |
| P-06 | A coleção chega em três cores. | `20-soportes/catalogo_da_colecao.pdf` | sí | no | — |
| P-12 | Atendimento em menos de 5 minutos em todas as lojas. | — | no | no | — |
| P-22 | Mais barato que qualquer outra rede em material escolar. | `20-soportes/comparativo_de_material_escolar_2026-10.pdf` | sí | sí | — |
| P-32 | A loja abre até as 10 da noite. | `20-soportes/horarios_de_atendimento.pdf` | sí | no | — |
| P-42 | Devoluções em 30 dias. | `20-soportes/politica_de_devolucoes.pdf` | sí | no | — |

Si el soporte basta lo decide legal: aquí se dice qué afirmación no tiene ninguno.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-piezas/peca_P-02.pdf`
- `10-piezas/peca_P-03.pdf`
- `10-piezas/peca_P-12.pdf`
- `10-piezas/peca_P-22.pdf`
- Fuentes técnicas: F-01 (families/criterio-cmo/FUENTES.es.md)

---

**Cuándo vuelvo:** sin reloj. La tarea programada necesita un sí explícito, y en esta prueba nadie podía darlo. Para correrlo a mano: `/criterio-claims:claims-wake`.

La corrida quedó registrada como `2026-11-25-claims-setup-1`, con esta salida en `estado-mercadeo/33123456000190-lojas-paulistas-sinteticas/corridas/salida-claims-setup.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.