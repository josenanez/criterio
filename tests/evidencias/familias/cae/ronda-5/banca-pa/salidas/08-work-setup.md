# /criterio-audit-work:work-setup auditoria/155687654-2-2015-banco-interoceanico-sintetico

Justo quedó instalado sobre el Banco Interoceánico Sintético, y la primera revisión encontró dos problemas en el hallazgo H-01 del trabajo TR-01 (crédito).

**Configuración:** las respuestas salieron de la metodología, del estatuto y de la configuración que ya había dejado Prudencia para esta entidad. Nadie respondió preguntas, porque es una sesión de prueba.
- **Entidad:** Banco Interoceánico Sintético, RUC 155687654-2-2015, Panamá, en dólares.
- **Periodo:** 2026-11.
- **Escala de prioridad:** alta desde 15, media desde 8 y baja desde 1 (impacto por probabilidad).
- **Aprobaciones:** el plan lo aprueba el comité de auditoría; los programas, la jefa de auditoría.
- **Rostrum:** lo que encuentro no se publica.
- **Archivos:** la configuración está en `.criterio/trabajos/155687654-2-2015/config.json` y lo que encuentro se guarda en `estado-auditoria/155687654-2-2015-banco-interoceanico-sintetico`. Dejé la marca `_CRITERIO_AUDITORIA.txt` en la carpeta de auditoría.
- **Términos 1.6:** quedan aceptados a nombre de José Francisco Ñáñez con fecha 2026-11-24. El comprobante está en `.criterio/terminos/aceptacion-criterio-audit-work-1.2.0-2026-11-24.md` y su `.pdf`.

**Primera ficha:** procesé los 15 documentos de `20-trabajos/`, con dos trabajos y tres hallazgos.

# Cada hallazgo y sus elementos · Banco Interoceánico Sintético · periodo 2026-11

**Entidad:** Banco Interoceánico Sintético (155687654-2-2015) · **Fecha de corte:** 2026-11-24 · **Procesado:** 2026-11-24 · **Agente:** Justo, versión 1.2.0 · **Comando:** `finding-check`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un hallazgo no tiene su criterio, su condición, su efecto o su prioridad, o no tiene su causa raíz ni la razón por la que no se pudo identificar (normas 14.2 y 14.3) (`finding_element_missing`) | TR-01 · H-01: le falta la causa raíz ni la razón por la que no se pudo identificar (normas 14.2 y 14.3) | — | — | — | `20-trabajos/TR-01_credito-comercial/PT-03.pdf` |
| 2 | La prioridad de un hallazgo no es la que da la metodología para su impacto y su probabilidad (norma 14.3) (`rating_inconsistent`) | TR-01 · H-01: prioridad «Media»; con impacto 4 y probabilidad 4 la metodología da «alta» (norma 14.3) | — | — | — | `20-trabajos/TR-01_credito-comercial/PT-03.pdf` |

## El resultado

**Escala de la metodología:** alta desde 15, media desde 8, baja desde 1 (impacto por probabilidad).

| Trabajo | Hallazgo | Prioridad | La de la metodología | Le falta | Papeles |
|---|---|---|---|---|---|
| TR-01 | H-01 | Media | alta | la causa raíz ni la razón por la que no se pudo identificar | PT-03 |
| TR-01 | H-02 | Media | media | — | PT-09 |
| TR-02 | H-03 | Media | media | — | PT-02 |

La prioridad la pone el auditor: aquí se dice cuándo no es la que da la metodología.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `20-trabajos/TR-01_credito-comercial/PT-03.pdf`
- Fuentes técnicas: F-01 (families/criterio-cae/FUENTES.es.md)

---

El motor también encontró problemas que no entran en este reporte. Se ven con `/criterio-audit-work:report-check`, `/criterio-audit-work:workpaper-check` y `/criterio-audit-work:objectivity-check`.

**Cuándo vuelvo:** sin reloj. No creé la tarea programada porque en esta sesión de prueba nadie dio un sí. A mano se corre con `/criterio-audit-work:work-wake`.

La salida quedó guardada en `estado-auditoria/155687654-2-2015-banco-interoceanico-sintetico/corridas/salida-work-setup.md` y la corrida quedó registrada como `2026-11-24-work-setup-1`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.