# /criterio-roles:roles-scan 

Los perfiles están en `10-perfis/`, no en `10-perfiles/`, así que el procesamiento corrió sobre `10-perfis/`, donde están. No moví nada. Los dos perfiles ya estaban en la ficha desde el setup y sus textos no cambiaron. El motor no dejó ningún perfil fuera de la ficha. Esta corrida no trae señales nuevas: la única abierta es la misma que dejó el setup.

# Qué cambió en los perfiles · Banco do Brasil Sul (sintetizado) · periodo 2026-09

**Entidad:** Banco do Brasil Sul (sintetizado) (00000000000272) · **Fecha de corte:** 2026-10-15 · **Procesado:** 2026-10-15 · **Agente:** Norma, versión 1.6.0 · **Comando:** `roles-scan`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Un requisito del perfil no se apoya en ninguna de sus tareas (`requirement_without_task`) | analista-sistemas · Analista de Desenvolvimento de Sistemas: el requisito R3 «Certificação em computação em nuvem (AWS ou Azure).» no se apoya en ninguna tarea del perfil | — | — | — | `10-perfis/perfil_analista-sistemas.docx` |

## El resultado

**Perfiles en la ficha:** 2 · **Estándar:** CBO, 3 ocupaciones.

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿Cada cuántos meses se revisa un perfil? → La política no lo dice; profiles.review_months queda vacío.
- ¿Qué nivel de la CINE corresponde a cada nivel de estudios de la organización? → La política no lo dice; education.levels queda vacío.
- ¿Dónde están los perfiles y el estándar? → En 10-perfis/ y 00-marco/CBO2002_Ocupacoes_Oficial.csv; se procesaron donde están, sin mover nada.

## Fuentes

- `10-perfis/perfil_analista-sistemas.docx`
- Fuentes técnicas: F-06 (families/criterio-chro/FUENTES.es.md)

---

La corrida quedó registrada como `2026-10-15-roles-scan-1`. Lo mostrado está en `<espacio>/estado-talento/00000000000272-banco-do-brasil-sul-sintetizado/corridas/salida-roles-scan.md`.