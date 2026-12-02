# /criterio-talent:talent-search 

# Búsqueda de la vacante VAC-91

Esto es para Clínica Altos del Valle Sintética (900888321), con fecha de prueba 2026-11-16. Los términos estaban aceptados desde la versión 1.4.0, así que no hubo que registrarlos de nuevo.

El argumento no traía la vacante. Tomé **VAC-91**, que es la primera abierta en `20-vacantes/registro-vacantes.xlsx`. Las otras abiertas son VAC-92 y VAC-94.

- **Perfil:** PS-01
- **Ocupación CUOC:** 22211

## Cadena de búsqueda

Sale de las denominaciones de la ocupación en el estándar y de los requisitos esenciales del perfil:

```
("Enfermero jefe de hospitalización" OR "Enfermero" OR "Enfermera") AND ("Cuidado de pacientes hospitalizados" OR "Conocimientos clínicos de enfermería" OR "Tarjeta profesional de enfermería inscrita en el ReTHUS")
```

- **Denominaciones:** Enfermero jefe de hospitalización · Enfermero · Enfermera
- **Requisitos esenciales:** Cuidado de pacientes hospitalizados · Conocimientos clínicos de enfermería · Tarjeta profesional de enfermería inscrita en el ReTHUS

La cadena la corre quien recluta en su buscador. Yo no entro a ninguna red ni busco a nadie fuera de lo que entrega la organización.

## Base interna

Van en el orden de su identificador, sin puntaje ni orden por número:

| Persona | Ocupación | Relación con 22211 | Cargo | Cita |
|---|---|---|---|---|
| P-01 | 22211 | Misma ocupación | Cargo interno sintético | `50-ats/base-interna.csv`, fila 2 |
| P-02 | 32211 | Afín | Cargo interno sintético | `50-ats/base-interna.csv`, fila 3 |

Quien recluta decide a quién contactar. No quedó ningún archivo sin procesar.

La corrida quedó registrada como `2026-11-16-talent-search-1`. Lo que se muestra arriba está guardado en `estado-talento/900888321-clinica-altos-del-valle-sintetica/corridas/salida-talent-search.md`.