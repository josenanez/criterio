# /criterio-roles:profile-language 

Cuatro requisitos de tres perfiles piden lo que la política de selección prohíbe pedir. El reporte no los corrige: eso es de una persona.

Los términos ya estaban vigentes (aceptados por José Francisco Ñáñez el 2026-11-16), así que no hubo que registrarlos de nuevo. No hubo preguntas.

# Lo que un perfil no puede pedir · Banco Bandeirante Sintético · periodo 2026-11

**Entidad:** Banco Bandeirante Sintético (23456789000155) · **Fecha de corte:** 2026-11-16 · **Agente:** Norma, versión 1.5.2 · **Comando:** `profile-language`

## Lo que hay que atender

| # | Qué | Cita |
|---|---|---|
| 1 | PC-02 · Contador tributário: el requisito R5 «Homem com menos de 35 anos» pide **idade** | `10-perfiles/PC-02_contador-tributario.docx` |
| 2 | PC-02 · Contador tributário: el mismo requisito R5 pide también **sexo** | `10-perfiles/PC-02_contador-tributario.docx` |
| 3 | PC-04 · Analista de crédito: el requisito R4 «Gozar de boa saúde» pide **saúde** | `10-perfiles/PC-04_analista-de-credito.docx` |
| 4 | PC-06 · Coordenador de cobrança: el requisito R2 «Estado civil casado» pide **estado civil** | `10-perfiles/PC-06_coordenador-de-cobranca.docx` |

Las cuatro señales son `requirement_not_allowed`, según la política de selección de la organización.

## El resultado

Lo que la política no permite pedir: idade, sexo, estado civil, fotografia y saúde.

| Perfil | Requisitos que piden algo que no se puede pedir |
|---|---|
| PC-01 · Contador | — |
| PC-02 · Contador tributário | R5 (idade y sexo) |
| PC-03 · Auxiliar contábil | — |
| PC-04 · Analista de crédito | R4 |
| PC-05 · Caixa | — |
| PC-06 · Coordenador de cobrança | R2 |

Todo lo que llegó se procesó.

## Un límite del reporte

Aunque el flujo prevé citar también el artículo de la ley de datos personales del país, este reporte solo cita la política de selección. No lo completé de memoria.

El reporte quedó en `perfiles/2026-11/reporte-profile-language.md`. Lo que te mostré quedó en `corridas/salida-profile-language.md`, y la corrida está registrada como `2026-11-16-profile-language-1`.