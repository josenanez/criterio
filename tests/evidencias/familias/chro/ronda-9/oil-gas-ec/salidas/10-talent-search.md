# /criterio-talent:talent-search 

La búsqueda de VAC-B1 está lista. Los términos ya estaban aceptados, así que no hubo que registrarlos de nuevo.

El argumento no traía vacante. Tomé **VAC-B1** como la sugerida porque es la primera abierta del registro (`20-vacantes/registro-vacantes.xlsx` fila 2).

# La búsqueda de VAC-B1 · Operadora Petrolera del Oriente (sintética) · periodo 2026-11

**Vacante:** VAC-B1 · **Perfil:** PO-01 · **Ocupación (O*NET):** 47-5071.00 · **Fecha de corte:** 2026-11-16

## La cadena de búsqueda

Sale de los nombres de la ocupación en el estándar y de los requisitos esenciales del perfil:

```
("Operador de patio de pozos" OR "Roustabouts, Oil and Gas (synthetic)") AND ("Monitoreo de la operación del pozo" OR "Mantenimiento de los equipos de perforación")
```

- **Nombres de la ocupación:** Operador de patio de pozos · Roustabouts, Oil and Gas (synthetic)
- **Requisitos esenciales:** Monitoreo de la operación del pozo · Mantenimiento de los equipos de perforación

La cadena la corre quien recluta, en su buscador. El agente no entra a ninguna red ni busca a nadie fuera de lo que entrega la organización.

## Personas de la base interna con la misma ocupación o una afín

Van en el orden de su identificador, sin puntaje:

| Persona | Ocupación | Relación | Cargo | Cita |
|---|---|---|---|---|
| P-01 | 47-5071.00 | Misma ocupación | Cargo interno sintético | `50-ats/base-interna.csv` fila 2 |

Quien recluta decide a quién contactar.

## Lo que no se pudo procesar

Nada.

---

La salida quedó en `estado-talento/1792876543001-operadora-petrolera-del-oriente-sintetica/corridas/salida-talent-search.md`. La corrida quedó registrada como `2026-11-16-talent-search-1`.