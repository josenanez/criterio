# /criterio-roles:profile-map 

Corrí el mapa de perfiles del periodo 2026-11 con fecha 2026-11-16. Los términos 1.6 ya estaban vigentes. Hay un solapamiento entre perfiles. Sobre las ocupaciones afines sin perfil, el reporte no trae nada.

# El mapa de los perfiles · Consultores Asociados del Café Sintéticos · periodo 2026-11

**Entidad:** Consultores Asociados del Café Sintéticos (901777654) · **Fecha de corte:** 2026-11-16 · **Procesado:** 2026-11-16 · **Agente:** Norma, versión 1.4.0 · **Comando:** `profile-map`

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

## Las preguntas que hizo

- Equivalencia de los niveles de estudio con la CINE → Bachiller → CINE 3, Profesional → CINE 6 (propuesta desde los perfiles; sesión de prueba)
- PV-06 no trae código de ocupación → Se deja vacío; no se propuso uno porque no hubo quien lo confirmara

## Fuentes

- `10-perfiles/PV-01_consultor-de-procesos.docx`
- `10-perfiles/PV-02_consultor-de-mejora-continua.docx`
- Fuentes técnicas: F-03, F-10 (families/criterio-chro/FUENTES.es.md)

Dos cosas del reporte conviene tenerlas presentes:
- **PV-06 · Coordinador de cuentas** no tiene ocupación en el estándar. Quedó vacía porque nadie en esta sesión de prueba podía confirmar un código.
- **PV-05 · Mensajero** trae el código 96299 sin nombre de ocupación.

La corrida quedó registrada como `2026-11-16-profile-map-1`. El texto mostrado está en `estado-talento/901777654-consultores-asociados-del-cafe-sinteticos/corridas/salida-profile-map.md`.