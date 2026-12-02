# /criterio-talent:talent-search 

# Búsqueda de la vacante VAC-91 en la Clínica Altos del Valle Sintética (900888321)

Los términos están vigentes: José Francisco Ñáñez los aceptó el 2026-11-16, así que no hubo que registrarlos de nuevo. No se indicó la vacante, así que tomé la sugerida por el registro de vacantes: **VAC-91** (perfil PS-01), la primera abierta y la que más tiempo lleva pasada de plazo.

**Perfil:** PS-01 · **Ocupación según la CUOC (clasificación de ocupaciones del DANE):** 22211

## Cadena para el buscador
- **Nombres de la ocupación:** Enfermero jefe de hospitalización · Enfermero · Enfermera
- **Requisitos esenciales del perfil:** Cuidado de pacientes hospitalizados · Conocimientos clínicos de enfermería · Tarjeta profesional de enfermería inscrita en el ReTHUS

```
("Enfermero jefe de hospitalización" OR "Enfermero" OR "Enfermera") AND ("Cuidado de pacientes hospitalizados" OR "Conocimientos clínicos de enfermería" OR "Tarjeta profesional de enfermería inscrita en el ReTHUS")
```

Esta cadena la usa quien recluta en su propio buscador. Yo no entré a ninguna red ni busqué a nadie fuera de lo que entregó la organización.

## Personas de la base interna
Van en el orden de su identificador, sin puntaje.

| Persona | Ocupación | Relación con 22211 | Cargo | Fuente |
|---|---|---|---|---|
| P-01 | 22211 | Misma ocupación | Cargo interno sintético | `50-ats/base-interna.csv` fila 2 |
| P-02 | 32211 | Ocupación afín | Cargo interno sintético | `50-ats/base-interna.csv` fila 3 |

Quien recluta decide a quién contactar. Todos los archivos se procesaron.

---
La salida quedó en `estado-talento/900888321-clinica-altos-del-valle-sintetica/corridas/salida-talent-search.md` y la corrida quedó registrada como `2026-11-16-talent-search-1`. Al registrarla, el programa contó 15 hallazgos; esa cifra no sale de esta búsqueda.