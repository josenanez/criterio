# /criterio-talent:talent-search 

# Búsqueda de la vacante VAC-A1

Esta búsqueda es para Consultores Asociados del Café Sintéticos (901777654), con fecha de prueba 2026-11-16. Los términos están vigentes: los aceptó José Francisco Ñáñez el 2026-11-16, versión 1.6.

Como el argumento no traía vacante, tomé **VAC-A1**: es la primera vacante abierta por identificador en `20-vacantes/registro-vacantes.xlsx`. Las vacantes abiertas son VAC-A1, VAC-A2 y VAC-A4.

- **Perfil:** PV-01
- **Ocupación (CUOC):** 24211

## Denominaciones de la ocupación en el estándar
- Consultor de procesos
- Consultor de gestión
- Consultora de gestión

## Requisitos esenciales del perfil
- Análisis de necesidades del cliente
- Análisis y rediseño de procesos
- Certificación vigente en gestión de procesos

## Cadena de búsqueda
```
("Consultor de procesos" OR "Consultor de gestión" OR "Consultora de gestión") AND ("Análisis de necesidades del cliente" OR "Análisis y rediseño de procesos" OR "Certificación vigente en gestión de procesos")
```
Esta cadena la corre quien recluta, en su propio buscador. Yo no entro a ninguna red ni busco a nadie fuera de lo que entrega la organización.

## Base interna (en el orden de su identificador)

| Persona | Ocupación | ¿Misma ocupación? | Cargo | Cita |
|---|---|---|---|---|
| P-01 | 24211 | Sí, la misma | Cargo interno sintético | `50-ats/base-interna.csv`, fila 2 |
| P-02 | 41101 | No, afín | Cargo interno sintético | `50-ats/base-interna.csv`, fila 3 |

Estas personas no están ordenadas por ningún número: quien recluta decide a quién contactar. No quedaron filas sin procesar.

---
Guardé esta salida en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/corridas/salida-talent-search.md` y registré la corrida como `2026-11-16-talent-search-1`.