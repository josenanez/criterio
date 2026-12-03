# /criterio-data-governance:catalog-check 

Los términos de la versión 1.6 ya estaban aceptados y vigentes. No hizo falta registrar la aceptación de José Francisco Ñáñez. Un conjunto del catálogo no tiene dueño de negocio.

# Cada conjunto con su dueño · Banco do Brasil Sul (sintetizado) · periodo 2026-10

**Entidad:** Banco do Brasil Sul (sintetizado) (00000000000272) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Custodia, versión 1.6.0 · **Comando:** `catalog-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un conjunto de datos del catálogo no tiene un dueño de negocio (`dataset_without_owner`) | DS-015 · Carteira Crédito Imobiliário: el catálogo no le asigna un dueño de negocio | — | — | — | `10-catalogo/catalogo_2026-09-30.xlsx` fila 3 |

## El resultado

| Conjunto | Dueño | Clasificación | Tipo | Datos personales |
|---|---|---|---|---|
| DS-014 · Clientes PF Ativos | Diretoria de Varejo | Confidencial | Cadastro de cliente | sí |
| DS-015 · Carteira Crédito Imobiliário | — | Confidencial | Histórico de transações | sí |
| DS-016 · Biometria Facial Onboarding | Diretoria Digital | Restrita | Cadastro de cliente | sí |
| DS-017 · Logs Autenticação App | Segurança Cibernética | Interna | Logs de acesso digital | sí |

El dueño y la clasificación los asigna el área: aquí se dice cuál falta.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-catalogo/catalogo_2026-09-30.xlsx`
- Fuentes técnicas: F-01 (families/criterio-cdo/FUENTES.es.md)

La corrida quedó registrada como `2026-10-15-catalog-check-1`. La salida está en `corridas/salida-catalog-check.md`, dentro de la carpeta de estado de la entidad.