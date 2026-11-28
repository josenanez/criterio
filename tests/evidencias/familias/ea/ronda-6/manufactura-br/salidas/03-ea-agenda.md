# /criterio-assistant:ea-agenda 

La agenda del 2026-10-26 trae cruces, una sesión sin material y una sin acta; el detalle va abajo, tal cual lo calculó el motor.

Los términos 1.6 ya estaban vigentes y aceptados en la 1.6.0, así que no registré ninguna aceptación nueva. Nadie contestó preguntas en esta corrida, y el motor tampoco hizo ninguna.

# La semana · Metalúrgica Bandeirantes · al 2026-10-26 · oficina de Presidência

**Entidad:** Metalúrgica Bandeirantes · **Fecha de corte:** 2026-10-26 · **Procesado:** 2026-10-26 · **Agente:** Ofelia, versión 1.6.0 · **Comando:** `ea-agenda`

## Lo que hay que atender

| # | Señal | Qué | Días | Cita |
|---|---|---|---|---|
| 1 | Cruce de reuniones | 2026-10-29: «Reunião do conselho» (14:00–17:00) con «Visita do regulador» (15:30–16:30) | — | `10-agenda/agenda-2026-10-25.ics` |
| 2 | Cruce de reuniones | 2026-11-04: «Reunião com a firma de auditoria 1» (15:00–16:00) con «Visita do cliente 1» (15:30–16:30) | — | `10-agenda/agenda-2026-10-25.ics` |
| 3 | Cruce de reuniones | 2026-11-05: «Reunião com a firma de auditoria 2» (15:00–16:00) con «Visita do cliente 2» (15:30–16:30) | — | `10-agenda/agenda-2026-10-25.ics` |
| 4 | Cruce de reuniones | 2026-11-06: «Reunião com a firma de auditoria 3» (15:00–16:00) con «Visita do cliente 3» (15:30–16:30) | — | `10-agenda/agenda-2026-10-25.ics` |
| 5 | Reunión durante un vuelo | «Jantar com fornecedores» (2026-11-04 18:30) cae durante el vuelo G3 1027, que sale a las 18:00 y llega a las 19:05 | — | `30-viajes/SDU-itinerario-rio-de-janeiro.md, línea 9` |
| 6 | Reunión presencial con el ejecutivo de viaje | «Comitê de operações» (2026-11-03 10:00) es presencial en São Paulo y ese día el viaje a Rio de Janeiro sigue | — | `10-agenda/agenda-2026-10-25.ics` · `30-viajes/SDU-itinerario-rio-de-janeiro.md` |
| 7 | Sesión sin acta firmada | diretoria-executiva del 2026-09-21: pasaron 35 días y su acta firmada no está en 40-acta/ (lo que hay es un borrador) | 35 | `organos/diretoria-executiva/2026-09-21/40-acta/` |
| 8 | Sesión sin material | conselho-de-administracao del 2026-10-29: faltan 3 días y su material no está en 20-material/ | 3 | `organos/conselho-de-administracao/2026-10-29/20-material/` |
| 9 | Vuelo que no está en la agenda | el vuelo G3 1020 (São Paulo → Rio de Janeiro) sale el 2026-11-03 07:00 y no está en la agenda: ese tiempo se ve libre | — | `30-viajes/SDU-itinerario-rio-de-janeiro.md, línea 8` |

## El resultado

Agenda exportada el 2026-10-25, del 2026-10-26 al 2026-11-09, con 18 eventos (el reporte completo con la tabla de eventos, de sesiones y de vuelos está en `estado-direccion/presidencia/reporte-ea-agenda.md`).

| Órgano | Sesión | Días | Material | Acta |
|---|---|---|---|---|
| conselho-de-administracao | 2026-09-24 | -32 | 2 | sí |
| conselho-de-administracao | 2026-10-29 | 3 | no | no |
| diretoria-executiva | 2026-09-21 | -35 | 1 | no |
| diretoria-executiva | 2026-10-05 | -21 | 3 | sí |
| diretoria-executiva | 2026-10-19 | -7 | 1 | no |

## Lo que no se pudo procesar

- `organos/diretoria-executiva/2026-09-21/40-acta/ata-RASCUNHO.md`: un borrador en 40-acta/ no es el acta: el acta es la que se firma.
- `90-borradores/LEIAME.txt`: un archivo en 90-borradores/ sin «BORRADOR» en el nombre.

Carpetas excluidas, que no se procesaron: `20-correspondencia/personal`. No se publica en Rostrum, porque así lo dice la configuración.

## Fuentes

`10-agenda/agenda-2026-10-25.ics`, `30-viajes/SDU-itinerario-rio-de-janeiro.md` (líneas 8 y 9), `organos/conselho-de-administracao/2026-10-29/20-material/` y `organos/diretoria-executiva/2026-09-21/40-acta/`.

La corrida quedó registrada como `2026-10-26-ea-agenda-1` con 39 hallazgos. Esa cifra cuenta todas las señales del motor, no solo las de la agenda.

Dos cosas sobre lo que te mostré arriba:
- Resumí las tablas de eventos y de vuelos de este mensaje.
- El archivo `corridas/salida-ea-agenda.md` lleva el reporte completo del motor, con esas dos tablas.