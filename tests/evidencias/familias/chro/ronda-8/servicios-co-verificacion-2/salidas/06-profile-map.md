# /criterio-roles:profile-map 

Corrí el mapa de los perfiles del periodo 2026-11. Los términos 1.6 ya estaban vigentes, aceptados por José Francisco Ñáñez el 2026-11-16, así que no hubo que registrarlos de nuevo.

# El mapa de los perfiles · Consultores Asociados del Café Sintéticos · periodo 2026-11

**Entidad:** Consultores Asociados del Café Sintéticos (901777654) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.5.1 · **Comando:** `profile-map`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Dos perfiles comparten la ocupación y la mayor parte de sus requisitos (`profiles_overlap`) | PV-01 · Consultor de procesos y PV-02 · Consultor de mejora continua: la misma ocupación 24211 y 75 % de los requisitos en común | — | — | — | `10-perfiles/PV-01_consultor-de-procesos.docx` · `10-perfiles/PV-02_consultor-de-mejora-continua.docx` |

## El resultado

| Perfil | Ocupación |
|---|---|
| PV-01 · Consultor de procesos | 24211 · Consultores de gestión sintéticos |
| PV-02 · Consultor de mejora continua | 24211 · Consultores de gestión sintéticos |
| PV-03 · Auxiliar administrativo | 41101 · Auxiliares administrativos sintéticos |
| PV-04 · Contador de clientes | 24111 · Contadores sintéticos |
| PV-05 · Mensajero | 96299 |
| PV-06 · Coordinador de cuentas | — |
| PV-07 · Director de servicios | 12190 · Directores de servicios a empresas sintéticos |

| Se solapan | Ocupación | En común |
|---|---|---|
| PV-01 y PV-02 | 24211 | 75 % |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Fuentes

- `10-perfiles/PV-01_consultor-de-procesos.docx`
- `10-perfiles/PV-02_consultor-de-mejora-continua.docx`
- Fuentes técnicas: F-03, F-10

Dos cosas que el reporte deja ver y que conviene tener presentes:
- El mapa no trae ocupaciones afines sin perfil, solo la tabla de perfiles y el solape.
- PV-06 no tiene ocupación, y PV-05 tiene el código 96299 sin nombre en el estándar. Decidir si PV-01 y PV-02 se unifican o se diferencian, y asignar ocupación a PV-06, le toca a una persona.

La corrida quedó registrada como `2026-11-16-profile-map-1`. La salida completa está en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/corridas/salida-profile-map.md`.

Copié el reporte del motor tal cual, sin las preguntas que hizo. Por eso esta versión no las incluye.