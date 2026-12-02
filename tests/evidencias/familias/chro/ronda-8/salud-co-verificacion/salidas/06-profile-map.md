# /criterio-roles:profile-map 

Los términos 1.6 están vigentes y quedaron aceptados a nombre de José Francisco Ñáñez el 2026-11-16. El reporte salió de una sola señal: dos perfiles se solapan.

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

Se tomaron las respuestas sugeridas de los documentos, sin consultar a nadie:
- Carpeta de talento: `talento/900888321-clinica-altos-del-valle-sintetica`, la única candidata.
- Entidad: Clínica Altos del Valle Sintética, NIT 900888321, CO.
- Periodo: 2026-11.
- Estándar: CUOC, `00-referencia/estandar/PerfilesOcupacionales-Excel-CUOC-2026-sintetico.xlsx`.
- Equivalencia con la CINE: Bachiller = 3, Profesional = 6.
- Revisión de un perfil: cada 12 meses, según la política de selección.
- Lo que la política prohíbe pedir: edad, sexo, estado civil y fotografía.
- Carpeta de estado: `estado-talento/900888321-clinica-altos-del-valle-sintetica`.
- Términos 1.6: aceptados por José Francisco Ñáñez, 2026-11-16.
- Marca `_CRITERIO_TALENTO.txt`: sí se deja.

## Fuentes

- `10-perfiles/PS-01_enfermero-jefe-de-hospitalizacion.docx`
- `10-perfiles/PS-02_enfermero-de-urgencias.docx`
- Fuentes técnicas: F-03, F-10 (`families/criterio-chro/FUENTES.es.md`)

---
El reporte completo está en `perfiles/2026-11/reporte-profile-map.md`, dentro de la carpeta de estado. Dejé la salida en `corridas/salida-profile-map.md` y registré la corrida con el id `2026-11-16-profile-map-1`. Después de ese registro, el motor reportó 14 hallazgos.

El reporte no trae ninguna ocupación afín sin perfil. Tampoco dice por qué PS-06 y PS-05 aparecen sin nombre de ocupación. PS-06 no tiene ocupación asignada y PS-05 solo tiene el código 32999. No añadí nada fuera de lo que entregó el motor.