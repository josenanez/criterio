# /criterio-assistant:ea-setup direccion/presidencia

Ofelia quedó instalada en la oficina de Presidência de Metalúrgica Bandeirantes. Al cruzar la agenda contra las sesiones de los dos órganos salieron 7 señales.

- **Configuración:** está en `.criterio/direccion/presidencia/config.json` y es válida. Las 9 respuestas salen de `00-referencia/oficina.md`, `00-referencia/organos.csv` y los umbrales por omisión de `config.example.json`.
- **Términos:** registré la aceptación de la versión 1.6 a nombre de José Francisco Ñáñez, con fecha 2026-10-26. El comprobante está en `.criterio/terminos/aceptacion-criterio-assistant-1.6.0-2026-10-26.md` y en `.pdf`.
- **Marca y reloj:** no dejé la marca `_CRITERIO_DIRECCION.txt` ni creé la tarea diaria, porque las dos necesitan un sí explícito de una persona. A mano se corre `/criterio-assistant:ea-wake`. Cuándo vuelvo: sin reloj.
- **Pendiente:** las 5 sesiones y los 8 correos que se procesan (fuera de `personal/`) todavía no tienen ficha. Salen con `/criterio-assistant:ea-scan`.

# La semana · Metalúrgica Bandeirantes · al 2026-10-26 · oficina de Presidência

**Entidad:** Metalúrgica Bandeirantes · **Fecha de corte:** 2026-10-26 · **Procesado:** 2026-10-26 · **Agente:** Ofelia, versión 1.6.0 · **Comando:** `ea-agenda`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Dos reuniones del ejecutivo se cruzan en la agenda exportada (`meeting_conflict`) | 2026-10-29: «Reunião do conselho» (14:00–17:00) se cruza con «Visita do regulador» (15:30–16:30) | — | — | — | `10-agenda/agenda-2026-10-25.ics` · `10-agenda/agenda-2026-10-25.ics` |
| 2 | Dos reuniones del ejecutivo se cruzan en la agenda exportada (`meeting_conflict`) | 2026-11-04: «Reunião com a firma de auditoria 1» (15:00–16:00) se cruza con «Visita do cliente 1» (15:30–16:30) | — | — | — | `10-agenda/agenda-2026-10-25.ics` · `10-agenda/agenda-2026-10-25.ics` |
| 3 | Dos reuniones del ejecutivo se cruzan en la agenda exportada (`meeting_conflict`) | 2026-11-04: «Voo G3 1027 Rio de Janeiro–São Paulo» (18:00–19:05) se cruza con «Jantar com fornecedores» (18:30–20:00) | — | — | — | `10-agenda/agenda-2026-10-25.ics` · `10-agenda/agenda-2026-10-25.ics` |
| 4 | Dos reuniones del ejecutivo se cruzan en la agenda exportada (`meeting_conflict`) | 2026-11-05: «Reunião com a firma de auditoria 2» (15:00–16:00) se cruza con «Visita do cliente 2» (15:30–16:30) | — | — | — | `10-agenda/agenda-2026-10-25.ics` · `10-agenda/agenda-2026-10-25.ics` |
| 5 | Dos reuniones del ejecutivo se cruzan en la agenda exportada (`meeting_conflict`) | 2026-11-06: «Reunião com a firma de auditoria 3» (15:00–16:00) se cruza con «Visita do cliente 3» (15:30–16:30) | — | — | — | `10-agenda/agenda-2026-10-25.ics` · `10-agenda/agenda-2026-10-25.ics` |
| 6 | Pasados los días configurados de una sesión, su acta firmada no está (`meeting_without_minutes`) | diretoria-executiva del 2026-09-21: pasaron 35 días y su acta firmada no está en 40-acta/ (lo que hay es un borrador) | — | — | 35 | `organos/diretoria-executiva/2026-09-21/40-acta/` |
| 7 | A los días configurados de una sesión de un órgano, su material no está en la carpeta (`meeting_without_material`) | conselho-de-administracao del 2026-10-29: faltan 3 días y su material no está en 20-material/ | — | — | 3 | `organos/conselho-de-administracao/2026-10-29/20-material/` |

## El resultado

Agenda exportada el 2026-10-25 (`10-agenda/agenda-2026-10-25.ics`), del 2026-10-26 al 2026-11-09.

| Inicio | Fin | Reunión |
|---|---|---|
| 2026-10-26 08:00 | 09:30 | Comitê da presidência |
| 2026-10-27 08:00 | 12:00 | Bloco de concentração (libre) |
| 2026-10-29 14:00 | 17:00 | Reunião do conselho |
| 2026-10-29 15:30 | 16:30 | Visita do regulador |
| 2026-10-30 12:30 | 14:00 | Almoço com o comitê de auditoria |
| 2026-11-02 | todo el día | Dia sem reuniões |
| 2026-11-02 08:00 | 09:30 | Comitê da presidência |
| 2026-11-03 10:00 | 11:00 | Comitê de operações |
| 2026-11-03 13:00 | 15:00 | Visita à fábrica de Duque de Caxias |
| 2026-11-04 08:00 | 09:00 | Comitê de segurança do trabalho |
| 2026-11-04 15:00 | 16:00 | Reunião com a firma de auditoria 1 |
| 2026-11-04 15:30 | 16:30 | Visita do cliente 1 |
| 2026-11-04 18:00 | 19:05 | Voo G3 1027 Rio de Janeiro–São Paulo |
| 2026-11-04 18:30 | 20:00 | Jantar com fornecedores |
| 2026-11-05 15:00 | 16:00 | Reunião com a firma de auditoria 2 |
| 2026-11-05 15:30 | 16:30 | Visita do cliente 2 |
| 2026-11-06 15:00 | 16:00 | Reunião com a firma de auditoria 3 |
| 2026-11-06 15:30 | 16:30 | Visita do cliente 3 |

| Órgano | Sesión | Días | Material | Acta |
|---|---|---|---|---|
| conselho-de-administracao | 2026-09-24 | -32 | 2 | sí |
| conselho-de-administracao | 2026-10-29 | 3 | no | no |
| diretoria-executiva | 2026-09-21 | -35 | 1 | no |
| diretoria-executiva | 2026-10-05 | -21 | 3 | sí |
| diretoria-executiva | 2026-10-19 | -7 | 1 | no |

Carpetas excluidas, que no se procesaron: `20-correspondencia/personal`.
No se publica en Rostrum: así lo dice la configuración.

## Lo que no se pudo procesar

- `organos/conselho-de-administracao/2026-09-24/`: conselho-de-administracao:2026-09-24 no tiene ficha: corre ea-scan
- `organos/diretoria-executiva/2026-09-21/40-acta/ata-RASCUNHO.md`: un borrador en 40-acta/ no es el acta: el acta es la que se firma
- `organos/diretoria-executiva/2026-09-21/`: diretoria-executiva:2026-09-21 no tiene ficha: corre ea-scan
- `organos/diretoria-executiva/2026-10-05/`: diretoria-executiva:2026-10-05 no tiene ficha: corre ea-scan
- `organos/diretoria-executiva/2026-10-19/`: diretoria-executiva:2026-10-19 no tiene ficha: corre ea-scan
- `20-correspondencia/2026-10-08-regulador.msg`: el correo no tiene ficha: corre ea-scan
- `20-correspondencia/2026-10-12-cliente.msg`: el correo no tiene ficha: corre ea-scan
- `20-correspondencia/2026-10-14-solicitacao-1.msg`: el correo no tiene ficha: corre ea-scan
- `20-correspondencia/2026-10-15-solicitacao-2.msg`: el correo no tiene ficha: corre ea-scan
- `20-correspondencia/2026-10-16-solicitacao-3.msg`: el correo no tiene ficha: corre ea-scan
- `20-correspondencia/2026-10-17-solicitacao-4.msg`: el correo no tiene ficha: corre ea-scan
- `20-correspondencia/2026-10-21-boletim.msg`: el correo no tiene ficha: corre ea-scan
- `90-borradores/LEIAME.txt`: un archivo en 90-borradores/ sin «BORRADOR» en el nombre

## Las preguntas que hizo

Ninguna en esta corrida.

## Fuentes

- `10-agenda/agenda-2026-10-25.ics`
- `organos/conselho-de-administracao/2026-10-29/20-material/`
- `organos/diretoria-executiva/2026-09-21/40-acta/`

---

La corrida quedó registrada como `2026-10-26-ea-setup-1`. El reporte está en `estado-direccion/presidencia/reporte-ea-agenda.md`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.