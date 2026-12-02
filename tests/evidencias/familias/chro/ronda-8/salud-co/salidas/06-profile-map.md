# /criterio-roles:profile-map 

Los términos (versión 1.6) ya estaban vigentes, así que no registré ninguna aceptación nueva. Los perfiles PS-01 y PS-02 se solapan, y el reporte no lista ocupaciones afines sin perfil.

# El mapa de los perfiles · Clínica Altos del Valle Sintética · periodo 2026-11

**Entidad:** Clínica Altos del Valle Sintética (900888321) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.4.0 · **Comando:** `profile-map`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Dos perfiles comparten la ocupación y la mayor parte de sus requisitos (`profiles_overlap`) | PS-01 · Enfermero jefe de hospitalización y PS-02 · Enfermero de urgencias: la misma ocupación 22211 y 75 % de los requisitos en común | — | — | — | `10-perfiles/PS-01_enfermero-jefe-de-hospitalizacion.docx` · `10-perfiles/PS-02_enfermero-de-urgencias.docx` |

## El resultado

| Perfil | Ocupación |
|---|---|
| PS-01 · Enfermero jefe de hospitalización | 22211 · Profesionales de enfermería sintéticos |
| PS-02 · Enfermero de urgencias | 22211 · Profesionales de enfermería sintéticos |
| PS-03 · Auxiliar de enfermería | 32211 · Auxiliares de enfermería sintéticos |
| PS-04 · Médico general de consulta externa | 22110 · Médicos generales sintéticos |
| PS-05 · Camillero | 32999 |
| PS-06 · Coordinador de citas | — |
| PS-07 · Director médico | 13421 · Directores de servicios de salud sintéticos |

| Se solapan | Ocupación | En común |
|---|---|---|
| PS-01 y PS-02 | 22211 | 75 % |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

Las respondió el motor desde los documentos, porque la sesión no tenía interfaz:

- ¿Entidad, identificación fiscal y país? → Clínica Altos del Valle Sintética, NIT 900888321, Colombia.
- ¿Periodo? → 2026-11.
- ¿Estándar de ocupaciones y su descarga? → CUOC, `00-referencia/estandar/PerfilesOcupacionales-Excel-CUOC-2026-sintetico.xlsx`.
- ¿Equivalencia de los niveles de estudio con la CINE? → Bachiller = CINE 3, Profesional = CINE 6.
- ¿Cada cuántos meses se revisa un perfil? → 12, según `00-referencia/politica-de-seleccion.pdf`.
- ¿Qué prohíbe pedir la política? → edad, sexo, estado civil, fotografía.
- ¿Dónde se guarda el estado? → `estado-talento/900888321-clinica-altos-del-valle-sintetica`.
- ¿Se deja la marca `_CRITERIO_TALENTO.txt`? → No: ningún documento la autoriza.

## Fuentes

- `10-perfiles/PS-01_enfermero-jefe-de-hospitalizacion.docx`
- `10-perfiles/PS-02_enfermero-de-urgencias.docx`
- Fuentes técnicas: F-03, F-10 (`families/criterio-chro/FUENTES.es.md`)

La corrida quedó registrada como `2026-11-16-profile-map-1`. El motor reportó 15 hallazgos en ella; ese conteo es el del registro de la corrida, no el de este reporte. La salida completa está en `corridas/salida-profile-map.md` y el reporte en `perfiles/2026-11/reporte-profile-map.md`, ambos dentro de la carpeta de estado.