# /criterio-talent:talent-search 

# Búsqueda de la vacante VAC-A1

Los términos ya estaban aceptados (versión 1.4.0, a nombre de José Francisco Ñáñez), así que no hubo que registrarlos otra vez. Como no se indicó vacante, tomé **VAC-A1**, la primera del registro. Corresponde al perfil **PV-01** y a la ocupación **24211** en el estándar de ocupaciones colombiano (CUOC).

## Cadena para el buscador de quien recluta

- **Nombres del cargo en el estándar:** Consultor de procesos · Consultor de gestión · Consultora de gestión
- **Requisitos esenciales del perfil:** Análisis de necesidades del cliente · Análisis y rediseño de procesos · Certificación vigente en gestión de procesos

```
("Consultor de procesos" OR "Consultor de gestión" OR "Consultora de gestión") AND ("Análisis de necesidades del cliente" OR "Análisis y rediseño de procesos" OR "Certificación vigente en gestión de procesos")
```

## Personas de la base interna (ordenadas por su identificador)

| Persona | Ocupación | ¿Misma ocupación de la vacante? | Cargo | Fuente |
|---|---|---|---|---|
| P-01 | 24211 | Sí | Cargo interno sintético | `50-ats/base-interna.csv`, fila 2 |
| P-02 | 41101 | No (afín) | Cargo interno sintético | `50-ats/base-interna.csv`, fila 3 |

No quedó ningún registro sin procesar.

Quien recluta corre la cadena en su propio buscador. Yo no entré a ninguna red ni busqué a nadie fuera de lo que entregó la organización. Las dos personas no están ordenadas por ningún número: quien recluta decide a quién contactar.

**Registro:** la salida quedó guardada en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/corridas/salida-talent-search.md`. La corrida se registró como `2026-11-16-talent-search-1`, con fecha de prueba 2026-11-16. El registro marca 15 hallazgos, pero no explica a qué corresponden.