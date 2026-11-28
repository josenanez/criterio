# /criterio-campaigns:campaigns-setup mercadeo/33123456000190-lojas-paulistas-sinteticas

Soy Próspero. Pongo cada campaña al lado de su presupuesto, su factura y su resultado en la plataforma; no apruebo presupuestos ni juzgo campañas.

**Carpeta:** 1. `mercadeo/33123456000190-lojas-paulistas-sinteticas`. Ya tiene la marca `_CRITERIO_MERCADEO.txt` (Lojas Paulistas Sintéticas · CNPJ 33.123.456/0001-90) y las subcarpetas de 00-politica/ a 50-campanas/. Es la única candidata, así que la tomo.

**Inventario:** 27 documentos y ninguno ilegible. El motor propone mover 16 archivos a otra carpeta (por ejemplo, las piezas y las facturas de pauta a 20-soportes/). Es solo una sugerencia y no muevo nada.

**Respuestas, tomadas de los documentos y del setup de Lucía:**
- **Entidad:** Lojas Paulistas Sintéticas · CNPJ 33123456000190 · Brasil · BRL.
- **Periodo:** 2026-10, el del informe de resultados.
- **Tolerancias:** 5 % sobre el presupuesto y 2 % de diferencia con la plataforma. Las dos vienen de `00-politica/politica_de_publicidade.pdf`.
- **Rostrum:** se publica, porque la política no dice lo contrario.
- **Estado:** `estado-mercadeo/33123456000190-lojas-paulistas-sinteticas`.
- **Términos 1.6:** mostré el texto corto tal cual y quedaron aceptados por José Francisco Ñáñez el 2026-11-25. El comprobante está en `.criterio/terminos/aceptacion-criterio-campaigns-1.2.0-2026-11-25.md` y `.pdf`.
- **Marca:** la carpeta ya estaba marcada, así que no hizo falta otra.

**Configuración:** `.criterio/campanas/33123456000190/config.json`.

**Primera ficha:** procesé `relatorio_de_resultados_2026-10.pdf` y pasé a la ficha sus 3 resultados (C-01, C-03 y C-04), con corte al 2026-10-31.

---

# Cada campaña contra su presupuesto · Lojas Paulistas Sintéticas · periodo 2026-10

**Entidad:** Lojas Paulistas Sintéticas (33123456000190) · **Fecha de corte:** 2026-11-25 · **Procesado:** 2026-11-25 · **Agente:** Próspero, versión 1.2.0 · **Comando:** `budget-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | La pauta facturada de una campaña supera su presupuesto más la tolerancia de la política (`campaign_over_budget`) | C-01 · Temporada de fim de ano: la pauta facturada suma 1,080,000 y el presupuesto es 1,000,000; la política tolera un 5 % más | 80.000,00 | — | — | `50-campanas/plano_de_marketing.xlsx` fila 2 |
| 2 | La pauta facturada de una campaña supera su presupuesto más la tolerancia de la política (`campaign_over_budget`) | C-32 · Dia da família: la pauta facturada suma 230,000 y el presupuesto es 200,000; la política tolera un 5 % más | 30.000,00 | — | — | `50-campanas/plano_de_marketing.xlsx` fila 8 |
| 3 | Hay pauta facturada después de la fecha de fin de la campaña (`campaign_ran_past_end`) | C-03 · Lançamento da coleção: terminaba el 2026-10-15 y hay pauta facturada hasta el 2026-10-31 (F-104) | 250.000,00 | — | 16 | `50-campanas/plano_de_marketing.xlsx` fila 4 · `50-campanas/notas_fiscais_de_midia.xlsx` fila 5 |
| 4 | Hay pauta facturada después de la fecha de fin de la campaña (`campaign_ran_past_end`) | C-42 · Verão: terminaba el 2026-09-30 y hay pauta facturada hasta el 2026-10-20 (F-42) | 90.000,00 | — | 20 | `50-campanas/plano_de_marketing.xlsx` fila 9 · `50-campanas/notas_fiscais_de_midia.xlsx` fila 9 |
| 5 | Una campaña no tiene meta ni indicador de medición (`campaign_without_goal`) | C-02 · Clientes recorrentes: el plan no le fija meta ni indicador | — | — | — | `50-campanas/plano_de_marketing.xlsx` fila 3 |
| 6 | Una campaña no tiene meta ni indicador de medición (`campaign_without_goal`) | C-22 · Aniversário da rede: el plan no le fija meta ni indicador | — | — | — | `50-campanas/plano_de_marketing.xlsx` fila 7 |

## El resultado

**Tolerancia de la política sobre el presupuesto:** 5 %.

| Campaña | Presupuesto | Facturado | Inicio | Fin | Meta | Indicador |
|---|---|---|---|---|---|---|
| C-01 · Temporada de fim de ano | 1,000,000 | 1,080,000 | 2026-09-01 | 2026-10-31 | 5000 vendas | Vendas atribuídas |
| C-02 · Clientes recorrentes | 400,000 | 180,000 | 2026-09-15 | 2026-11-30 | — | — |
| C-03 · Lançamento da coleção | 600,000 | 250,000 | 2026-09-01 | 2026-10-15 | 3000 visitas à loja | Visitas à loja |
| C-04 · Marca | 300,000 | 0 | 2026-08-01 | 2026-12-31 | 2 milhões de impressões | Impressões |
| C-12 · Reativação | 150,000 | 0 | 2026-10-01 | 2026-11-30 | 800 clientes reativados | Clientes reativados |
| C-22 · Aniversário da rede | 250,000 | 0 | 2026-10-01 | 2026-11-15 | — | — |
| C-32 · Dia da família | 200,000 | 230,000 | 2026-09-01 | 2026-10-31 | 900 vendas | Vendas atribuídas |
| C-42 · Verão | 180,000 | 90,000 | 2026-08-01 | 2026-09-30 | 1000 visitas à loja | Visitas à loja |

Si se amplía un presupuesto o se cierra una campaña lo decide el área: aquí se dice cuál se pasó.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `50-campanas/notas_fiscais_de_midia.xlsx`
- `50-campanas/plano_de_marketing.xlsx`
- Fuentes técnicas: F-02 (families/criterio-cmo/FUENTES.es.md)

---

**Cuándo vuelvo:** sin reloj, porque en esta sesión nadie dio un sí explícito a la tarea programada. Para correrlo a mano: `/criterio-campaigns:campaigns-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

---

**Sobre la prueba:**
- **Registro:** la corrida quedó registrada como `2026-11-25-campaigns-setup-1`.
- **Señales:** el motor encontró 10 en total. Este reporte muestra las 6 de presupuesto. Las 4 restantes, 2 facturas sin campaña y 2 resultados que no coinciden con la plataforma, saldrán en `invoice-check` y `result-check`.
- **Formato de las cifras:** el reporte mezcla dos formatos. La columna «Monto» usa `80.000,00` y el texto y las tablas usan `1,080,000`.
- **Carpetas sugeridas:** el motor propone mover a 20-soportes/ archivos que ya están en su carpeta correcta, como las piezas, los reglamentos y las facturas.
- **Registro de errores:** `.criterio/rastro-errores.log` ya tenía dos `KeyError('piezas')` de una corrida anterior de Lucía.