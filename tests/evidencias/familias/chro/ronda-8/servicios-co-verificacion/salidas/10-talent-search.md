# /criterio-talent:talent-search 

# Búsqueda de la vacante VAC-A1

Ya estaban aceptados los términos (versión 1.6, el 2026-11-16, por José Francisco Ñáñez), así que no hubo que registrarlos otra vez. El argumento no decía qué vacante buscar y tomé **VAC-A1**, la primera del registro que tiene candidatos.

La vacante usa el perfil **PV-01**, con la ocupación CUOC **24211**.

## Cadena de búsqueda

Esta cadena la corre quien recluta, en su propio buscador:

```
("Consultor de procesos" OR "Consultor de gestión" OR "Consultora de gestión") AND ("Análisis de necesidades del cliente" OR "Análisis y rediseño de procesos" OR "Certificación vigente en gestión de procesos")
```

- **Nombres de la ocupación en el estándar:** Consultor de procesos · Consultor de gestión · Consultora de gestión
- **Requisitos esenciales del perfil:** Análisis de necesidades del cliente · Análisis y rediseño de procesos · Certificación vigente en gestión de procesos

## Personas de la base interna

Van en el orden de su identificador y sin puntaje.

| Persona | Ocupación | ¿Misma ocupación? | Cargo | Cita |
|---|---|---|---|---|
| P-01 | 24211 | Sí | Cargo interno sintético | 50-ats/base-interna.csv, fila 2 |
| P-02 | 41101 | No, es afín | Cargo interno sintético | 50-ats/base-interna.csv, fila 3 |

El motor procesó todo. Quien recluta decide a quién contactar. Yo no busqué a nadie fuera de lo que la organización entregó.

La corrida quedó registrada como `2026-11-16-talent-search-1` y lo mostrado aquí está guardado en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/corridas/salida-talent-search.md`.