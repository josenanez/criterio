#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""El material de prueba de la familia EA: la oficina de un ejecutivo, con su clave; la de Brasil, en portugués.

    python3 tests/criterio-ea/generar.py          escribe tests/criterio-ea/material/

Cada oficina trae su agenda exportada en .ics, las sesiones de sus órganos —convocatoria,
material, notas y acta— y su correspondencia guardada en .eml, con defectos sembrados a
propósito. La clave dice qué señales tiene que levantar el motor y qué tiene que extraer la
agente a cada ficha. Las oficinas de control no traen ningún defecto: cualquier señal en ellas es
una falla.

Además de las señales, el material prueba las reglas de la operación real (ADR 0012): una
reunión semanal en otra zona horaria que solo se cruza después del cambio de hora, un evento
libre y uno cancelado que no cruzan, una agenda vieja que no da cruces, un borrador puesto en
`40-acta/` que no cuenta como acta y una carpeta excluida que no se procesa.

**El lote: la muestra que pide el piso.** Cada oficina de industria trae además un lote de las
señales que se repiten —el acuerdo sin responsable o sin fecha, el compromiso vencido o movido, la
decisión con su plazo cerca, el correo sin respuesta, el cruce de la agenda y la sesión sin acta—,
casi todas en una sesión más del comité, con su acta firmada. Así el material siembra 73 señales o
más: lo que pide un piso del 95 % sin fallas (decisión 0020).

**Cada oficina con su proveedor (1.0.0).** Lo que de verdad cambia de una oficina a otra no es el
país sino de dónde exporta: las de Outlook traen la agenda como la exporta Outlook —la zona con su
nombre de Windows, el estado «libre» propio, el día completo marcado aparte— y los correos en .msg;
las de Google traen la agenda como la exporta Google Calendar —las horas en UTC, la zona del
calendario en el encabezado y la ocurrencia cancelada de una serie como un evento aparte— y los
correos en .eml.

**Los viajes (1.0.0).** Cada oficina trae los itinerarios de sus viajes en `30-viajes/`, y la
agenda los muestra o no: el vuelo que no está en la agenda, la reunión que cae durante un vuelo y
la reunión presencial en la ciudad del ejecutivo mientras está de viaje. En los controles todo
cuadra: los vuelos están en la agenda, la reunión de esos días es virtual o en la ciudad del viaje.

Nada de esto pertenece a una organización: los nombres, las cifras y las personas los escribe
este archivo. El material sale igual byte a byte cada vez.
"""
from __future__ import annotations

import datetime as dt
import email
import email.policy
import email.utils
import json
import shutil
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
SALIDA = AQUI / "material"
HOY = dt.date(2026, 10, 26)
sys.path.insert(0, str(RAIZ / "plugins" / "criterio-portfolio" / "scripts"))
import texto  # noqa: E402  el escritor de .msg de las pruebas

# Cómo exporta cada proveedor el encabezado del calendario y el nombre de cada zona.
CABECERA = {
    "outlook": "BEGIN:VCALENDAR\r\nPRODID:-//Microsoft Corporation//Outlook 16.0 MIMEDIR//EN\r\nVERSION:2.0\r\nMETHOD:PUBLISH\r\n"
               "X-MS-OLK-FORCEINSPECTOROPEN:TRUE\r\n",
    "google": "BEGIN:VCALENDAR\r\nPRODID:-//Google Inc//Google Calendar 70.9054//EN\r\nVERSION:2.0\r\nCALSCALE:GREGORIAN\r\n"
              "METHOD:PUBLISH\r\nX-WR-CALNAME:{nombre}\r\nX-WR-TIMEZONE:{tz}\r\n",
}
WINDOWS = {"America/Bogota": "SA Pacific Standard Time", "America/Guayaquil": "SA Pacific Standard Time",
           "America/New_York": "Eastern Standard Time", "America/Lima": "SA Pacific Standard Time",
           "America/Mexico_City": "Central Standard Time (Mexico)", "America/Sao_Paulo": "E. South America Standard Time"}
# El desfase que Outlook escribe en la zona; México no tiene horario de verano desde 2022, ni Brasil desde 2019.
DESFASE = {"America/Mexico_City": "-0600", "America/Sao_Paulo": "-0300"}
PROVEEDOR = ["outlook"]
# Brasil: la misma oficina, en portugués. Cada texto tiene su versión en portugués donde se escribe (T);
# las carpetas son las de la estructura de Criterio y no cambian.
PT = [False]
ACTA, INFORME = ["acta-firmada.md"], ["informe-de-gestion.md"]
OFF = ["-0500"]   # el desfase de la hora en los encabezados del correo


def T(es: str, pt: str) -> str:
    """Un texto en el idioma de la oficina."""
    return pt if PT[0] else es


def _zona_outlook(tz):
    return (f"BEGIN:VTIMEZONE\r\nTZID:{WINDOWS[tz]}\r\nBEGIN:STANDARD\r\nDTSTART:16010101T000000\r\n"
            f"TZOFFSETFROM:{DESFASE.get(tz, '-0500')}\r\nTZOFFSETTO:{DESFASE.get(tz, '-0500')}\r\nEND:STANDARD\r\nEND:VTIMEZONE\r\n")


def vevent(uid, resumen, ini, fin, tz=None, extra="", lugar=None):
    """Un evento como lo exporta el proveedor de la oficina. Outlook: la zona con su nombre de
    Windows, el día completo marcado aparte y el estado «libre» propio. Google: un evento único en
    UTC; una serie, con su zona."""
    prov = PROVEEDOR[0]
    if lugar:
        extra += "LOCATION:" + lugar.replace(",", "\\,") + "\r\n"
    if prov == "outlook":
        extra = extra.replace("TRANSP:TRANSPARENT\r\n", "X-MICROSOFT-CDO-BUSYSTATUS:FREE\r\n")
        if "X-MICROSOFT-CDO-BUSYSTATUS" not in extra:
            extra += "X-MICROSOFT-CDO-BUSYSTATUS:BUSY\r\n"
        if not tz:
            extra += "X-MICROSOFT-CDO-ALLDAYEVENT:TRUE\r\n"
            return (f"BEGIN:VEVENT\r\nUID:{uid}\r\nDTSTAMP:20261025T120000Z\r\nSUMMARY:{resumen}\r\n"
                    f"DTSTART;VALUE=DATE:{ini}\r\nDTEND;VALUE=DATE:{fin}\r\n{extra}END:VEVENT\r\n")
        p = f";TZID={WINDOWS[tz]}"
    elif tz and "RRULE" not in extra and "RECURRENCE-ID" not in extra:
        z = ZoneInfo(tz)
        utc = lambda x: dt.datetime.strptime(x, "%Y%m%dT%H%M%S").replace(tzinfo=z).astimezone(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")  # noqa: E731
        ini, fin, p = utc(ini), utc(fin), ""
    else:
        p = f";TZID={tz}" if tz else ";VALUE=DATE"
    return (f"BEGIN:VEVENT\r\nUID:{uid}\r\nDTSTAMP:20261025T120000Z\r\nSUMMARY:{resumen}\r\n"
            f"DTSTART{p}:{ini}\r\nDTEND{p}:{fin}\r\n{extra}END:VEVENT\r\n")


def calendario(o, eventos):
    prov = o["proveedor"]
    if prov == "outlook":
        zonas = sorted({WINDOWS[o["tz"]]} | ({WINDOWS["America/New_York"]} if any("Eastern Standard Time" in e for e in eventos) else set()))
        cab = CABECERA["outlook"] + "".join(_zona_outlook(next(k for k, v in WINDOWS.items() if v == z)) for z in zonas)
    else:
        cab = CABECERA["google"].format(nombre=o["ejecutivo"], tz=o["tz"])
    return cab + "".join(eventos) + "END:VCALENDAR\r\n"


def eml(mid, de, para, fecha, asunto, cuerpo, responde=None):
    r = f"In-Reply-To: {responde}\nReferences: {responde}\n" if responde else ""
    return (f"Message-ID: {mid}\n{r}From: {de}\nTo: {para}\nDate: {fecha}\nSubject: {asunto}\n"
            "MIME-Version: 1.0\nContent-Type: text/plain; charset=utf-8\nContent-Transfer-Encoding: 8bit\n\n" + cuerpo + "\n")


def escribir(p: Path, contenido: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.suffix == ".eml" and PROVEEDOR[0] == "outlook":
        # En una oficina de Outlook el correo guardado es un .msg, con los mismos encabezados.
        m = email.message_from_string(contenido, policy=email.policy.default)
        para = [a for _, a in email.utils.getaddresses([str(m["To"] or "")])]
        ref = str(m["In-Reply-To"] or "").strip() or None
        texto.escribir_msg(p.with_suffix(".msg"), mid=str(m["Message-ID"]), de=email.utils.parseaddr(str(m["From"]))[1], para=para,
                           asunto=str(m["Subject"]), fecha=email.utils.parsedate_to_datetime(str(m["Date"])),
                           cuerpo=m.get_content().rstrip("\n"), responde=ref)
        return
    p.write_bytes(contenido.encode("utf-8"))


MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
MESES_PT = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]


# Los gastos de viaje (expense-record): los topes los dice la política de viajes de la oficina.
GASTOS = {"banca": ["sobre_tope", "sin_soporte"], "retail-mx": ["sobre_tope"], "cooperativas": ["sin_soporte"], "manufactura-pe": ["sobre_tope"],
          "tecnologia-cl": ["sin_soporte"], "manufactura-br": ["sobre_tope"]}
TOPES = {"Alojamiento": 200, "Alimentación": 60}


def gastos_material(o: dict, docs: Path, esperado: list) -> dict:
    s = GASTOS.get(o["carpeta"], [])
    al, ali = T("Alojamiento", "Hospedagem"), T("Alimentación", "Alimentação")
    filas = [["gasto", "viaje", "fecha", "concepto", "valor", "soporte"],
             ["G-01", "Viaje de la oficina", "2026-10-12", al, 180, "30-viajes/soportes/G-01.pdf"],
             ["G-02", "Viaje de la oficina", "2026-10-12", ali, 45, "30-viajes/soportes/G-02.pdf"],
             ["G-03", "Viaje de la oficina", "2026-10-13", T("Transporte", "Transporte"), 38, "30-viajes/soportes/G-03.pdf"]]
    if "sobre_tope" in s:
        filas.append(["G-04", "Viaje de la oficina", "2026-10-13", al, 265, "30-viajes/soportes/G-04.pdf"])
        esperado.append(("expense_over_policy", "gasto:g_04"))
    if "sin_soporte" in s:
        filas.append(["G-05", "Viaje de la oficina", "2026-10-14", ali, 52, ""])
        esperado.append(("expense_without_receipt", "soporte:g_05"))
    escribir(docs / "30-viajes" / "gastos.csv", "\n".join(";".join(str(c) for c in f) for f in filas) + "\n")
    escribir(docs / "00-referencia" / T("politica-de-viajes.md", "politica-de-viagens.md"),
             T(f"# Política de viajes\n\n- Alojamiento: hasta {TOPES['Alojamiento']} por noche.\n- Alimentación: hasta {TOPES['Alimentación']} por día.\n"
               "- Todo gasto se legaliza con su soporte.\n",
               f"# Política de viagens\n\n- Hospedagem: até {TOPES['Alojamiento']} por noite.\n- Alimentação: até {TOPES['Alimentación']} por dia.\n"
               "- Todo gasto é comprovado com seu documento.\n"))
    return {al: TOPES["Alojamiento"], ali: TOPES["Alimentación"]}


def itinerarios(o: dict, docs: Path, ev: list, esperado: list) -> dict:
    """Los itinerarios de la oficina en 30-viajes/, los vuelos que están en la agenda y las
    reuniones de esos días. La clave dice qué señal levanta cada cosa, no la deduce el motor."""
    tz = ZoneInfo(o["tz"])
    vieja = "agenda_vieja" in o["siembra"]
    fichas = {}
    for v in o.get("viajes") or []:
        stem = f"{v['vuelos'][0][4][:10]}-itinerario-{v['slug']}"
        archivo = f"30-viajes/{stem}.md"
        lineas = [f"# {T('Itinerario', 'Itinerário')} · {o['ejecutivo']} · {v['destino']}", "",
                  f"{T('Agencia', 'Agência')}: {v['agencia']} · {T('Reserva', 'Reserva')} {v['reserva']}", f"{T('Pasajero', 'Passageiro')}: {o['personas'][0]}", "",
                  T("| Vuelo | Ruta | Sale | Llega |", "| Voo | Rota | Partida | Chegada |"), "|---|---|---|---|"]
        vuelos = []
        for (codigo, de, de_cod, a, a_cod, sale, off_s, llega, off_l), en_ag in zip(v["vuelos"], v["en_agenda"]):
            ms, ml = dt.datetime.fromisoformat(sale + off_s), dt.datetime.fromisoformat(llega + off_l)
            hora = lambda m, off, ciudad: (f"{m.day} {T(MESES[m.month - 1], MESES_PT[m.month - 1])} {m.year}, {m:%H:%M} "  # noqa: E731
                                           f"{T('hora', 'horário')} de {ciudad} (UTC{off[:3].replace('-', '−')})")
            lineas.append(f"| {codigo} | {de} ({de_cod}) → {a} ({a_cod}) | {hora(ms, off_s, de)} | {hora(ml, off_l, a)} |")
            vuelos.append({"flight": codigo, "from": de, "to": a, "depart": ms.isoformat(timespec="minutes"),
                           "arrive": ml.isoformat(timespec="minutes"), "source": f"{archivo}, línea {len(lineas)}"})
            local = lambda m: m.astimezone(tz).strftime("%Y%m%dT%H%M%S")  # noqa: E731
            if en_ag:
                ev.append(vevent(f"vuelo-{codigo.replace(' ', '')}-{o['n']}", f"{T('Vuelo', 'Voo')} {codigo} {de}–{a}", local(ms), local(ml), o["tz"]))
            elif not vieja:
                esperado.append(("trip_not_in_agenda", f"viaje-agenda:{codigo.replace(' ', '')}:{ms.astimezone(tz).date().isoformat()}"))
        lineas += ["", T("Equipaje: una maleta de bodega por trayecto. Los horarios son los de la aerolínea, en la hora local de cada ciudad.",
                         "Bagagem: uma mala despachada por trecho. Os horários são os da companhia aérea, no horário local de cada cidade."), ""]
        escribir(docs / archivo, "\n".join(lineas))
        for uid, resumen, ini, fin, lugar, senal in v.get("reuniones") or []:
            ev.append(vevent(f"{uid}-{o['n']}", resumen, ini, fin, o["tz"], lugar=lugar))
            if senal and not vieja:
                tipo, ref = senal
                esperado.append((tipo, f"vuelo:{ref}:{uid}-{o['n']}" if tipo == "meeting_during_flight"
                                 else f"fuera:{ini[:4]}-{ini[4:6]}-{ini[6:8]}:{uid}-{o['n']}"))
        fichas[stem] = {"file": archivo, "trip": v["destino"], "flights": vuelos}
    return fichas


def oficina(o: dict) -> dict:
    """Una oficina: escribe sus documentos y devuelve su clave."""
    base = SALIDA / o["carpeta"]
    PROVEEDOR[0] = o["proveedor"]
    PT[0] = o.get("lengua") == "pt"
    OFF[0] = o.get("desfase_correo", "-0500")
    ext = ".msg" if o["proveedor"] == "outlook" else ".eml"
    docs_rel = f"direccion/{o['ejecutivo_slug']}"
    docs = base / docs_rel
    s = set(o["siembra"])
    esperado: list[tuple[str, str]] = []
    reuniones, correspondencia = {}, {}
    tz = o["tz"]
    dom = o["dominio"]

    # La referencia: los órganos que se siguen.
    escribir(docs / "00-referencia" / "organos.csv",
             "organo;integrantes;calendario\n" + "".join(f"{x};{y};{z}\n" for x, y, z in o["organos"]))

    # La ficha de la oficina: lo que el setup propone a partir de los documentos.
    excl = T("\nNo se procesa: 20-correspondencia/personal (asuntos personales del ejecutivo).\n",
             "\nNão se processa: 20-correspondencia/personal (assuntos pessoais do executivo).\n") if "carpeta_excluida" in s else ""
    escribir(docs / "00-referencia" / "oficina.md", T(
             f"# La oficina de {o['ejecutivo'].lower()} · {o['nombre']}\n\nEjecutivo: {o['ejecutivo']}.\n"
             f"Asiste: {o['personas'][4]}.\nCorreo de la oficina: presidencia@{dom}\nZona horaria de la agenda: {tz}\n{excl}",
             f"# O escritório da {o['ejecutivo'].lower()} · {o['nombre']}\n\nExecutivo: {o['ejecutivo']}.\n"
             f"Assistente: {o['personas'][4]}.\nE-mail do escritório: presidencia@{dom}\nFuso horário da agenda: {tz}\n{excl}"))

    # La agenda exportada.
    ev = [
        vevent(f"comite-{o['n']}", T("Comité de presidencia", "Comitê da presidência"), "20261019T080000", "20261019T093000", tz, "RRULE:FREQ=WEEKLY;COUNT=10\r\n"),
        vevent(f"bloque-{o['n']}", T("Bloque de concentración", "Bloco de concentração"), "20261027T080000", "20261027T120000", tz, "TRANSP:TRANSPARENT\r\n"),
        vevent(f"feriado-{o['n']}", T("Día sin reuniones", "Dia sem reuniões"), "20261102", "20261103", None, ""),
        vevent(f"cancelada-{o['n']}", T("Visita al centro de datos", "Visita ao data center"), "20261028T100000", "20261028T113000", tz, "STATUS:CANCELLED\r\n"),
        vevent(f"junta-{o['n']}", T("Sesión de la junta", "Reunião do conselho"), "20261029T140000", "20261029T170000", tz),
        vevent(f"almuerzo-{o['n']}", T("Almuerzo con el comité de auditoría", "Almoço com o comitê de auditoria"), "20261030T123000", "20261030T140000", tz),
    ]
    if not s:
        # Los controles: una reunión dentro del bloque libre no se cruza con él.
        ev.append(vevent(f"seguimiento-{o['n']}", T("Reunión de seguimiento", "Reunião de acompanhamento"), "20261027T090000", "20261027T100000", tz))
    if not s and o["proveedor"] == "google":
        # Google: la ocurrencia cancelada del comité del 26 de octubre va como un evento aparte; el
        # desayuno de esa hora no se cruza con ella.
        ev.append(f"BEGIN:VEVENT\r\nUID:comite-{o['n']}\r\nRECURRENCE-ID;TZID={tz}:20261026T080000\r\nDTSTAMP:20261025T120000Z\r\n"
                  f"SUMMARY:Comité de presidencia\r\nSTATUS:CANCELLED\r\nDTSTART;TZID={tz}:20261026T080000\r\n"
                  f"DTEND;TZID={tz}:20261026T093000\r\nEND:VEVENT\r\n")
        ev.append(vevent(f"desayuno-{o['n']}", "Desayuno con la calificadora", "20261026T083000", "20261026T093000", tz))
    if "cruce_directo" in s:
        ev.append(vevent(f"regulador-{o['n']}", T("Visita del supervisor", "Visita do regulador"), "20261029T153000", "20261029T163000", tz))
        a, b = sorted([f"junta-{o['n']}", f"regulador-{o['n']}"])
        esperado.append(("meeting_conflict", f"cruce:2026-10-29:{a}|{b}"))
    if "cruce_cambio_de_hora" in s:
        # 9:00 en Nueva York: 8:00 en Bogotá antes del 1 de noviembre y 9:00 después. Solo cruza
        # la revisión de las 9:00 del martes 3 de noviembre.
        ev.append(vevent(f"matriz-{o['n']}", "Llamada con la casa matriz", "20261020T090000", "20261020T100000", "America/New_York",
                         "RRULE:FREQ=WEEKLY;COUNT=6\r\n"))
        ev.append(vevent(f"tesoreria-{o['n']}", "Revisión con tesorería", "20261020T090000", "20261020T093000", tz, "RRULE:FREQ=WEEKLY;COUNT=6\r\n"))
        a, b = sorted([f"matriz-{o['n']}", f"tesoreria-{o['n']}"])
        esperado.append(("meeting_conflict", f"cruce:2026-11-03:{a}|{b}"))
    for j in range((o.get("lote") or {}).get("cruce", 0)):   # el lote: dos reuniones que se cruzan, un día distinto cada una
        dia = ["20261104", "20261105", "20261106", "20261103"][j]
        x, y = f"cruce-a{j + 1}-{o['n']}", f"cruce-b{j + 1}-{o['n']}"
        ev.append(vevent(x, f"{T('Reunión con la firma auditora', 'Reunião com a firma de auditoria')} {j + 1}", f"{dia}T150000", f"{dia}T160000", tz))
        ev.append(vevent(y, f"{T('Visita del cliente', 'Visita do cliente')} {j + 1}", f"{dia}T153000", f"{dia}T163000", tz))
        a, b = sorted([x, y])
        esperado.append(("meeting_conflict", f"cruce:{dia[:4]}-{dia[4:6]}-{dia[6:]}:{a}|{b}"))
    fecha_exp = "2026-10-12" if "agenda_vieja" in s else "2026-10-25"
    if "agenda_vieja" in s:
        # Una agenda vieja con un cruce: el motor avisa y no lo cuenta.
        ev.append(vevent(f"viejo-{o['n']}", T("Reunión que se cruza en la agenda vieja", "Reunião que se sobrepõe na agenda antiga"), "20261029T150000", "20261029T160000", tz))
    viajes = itinerarios(o, docs, ev, esperado)
    topes = gastos_material(o, docs, esperado)
    escribir(docs / "10-agenda" / f"agenda-{fecha_exp}.ics", calendario(o, ev))

    ACTA[0], INFORME[0] = T("acta-firmada.md", "ata-assinada.md"), T("informe-de-gestion.md", "relatorio-de-gestao.md")

    def sesion(organo, fecha, convocatoria=True, material=True, notas=None, acta=None, borrador_en_acta=False):
        d = docs / "organos" / organo / fecha
        if convocatoria:
            escribir(d / "10-convocatoria" / T("orden-del-dia.md", "pauta.md"), T(
                     f"# {organo.replace('-', ' ').capitalize()} · sesión del {fecha}\n\n1. Verificación del quórum.\n2. Informe de la presidencia.\n3. Asuntos que piden decisión.\n4. Proposiciones y varios.\n",
                     f"# {organo.replace('-', ' ').capitalize()} · reunião de {fecha}\n\n1. Verificação do quórum.\n2. Relatório da presidência.\n3. Assuntos para deliberação.\n4. Assuntos gerais.\n"))
        if material:
            escribir(d / "20-material" / INFORME[0], T(f"# Informe de gestión para la sesión del {fecha}\n\nResultados del periodo y avance de los proyectos.\n",
                                                      f"# Relatório de gestão para a reunião de {fecha}\n\nResultados do período e andamento dos projetos.\n"))
        if notas:
            escribir(d / "30-notas" / "notas.md", notas)
        if acta:
            escribir(d / "40-acta" / ACTA[0], acta)
        if borrador_en_acta:
            escribir(d / "40-acta" / T("acta-BORRADOR.md", "ata-RASCUNHO.md"), T("BORRADOR — no es el acta\n\nAcuerdos por confirmar.\n",
                                                                                "RASCUNHO — não é a ata\n\nDeliberações a confirmar.\n"))
        return f"organos/{organo}/{fecha}"

    # La junta pasada: el acta firmada con sus acuerdos, compromisos y decisiones.
    org = o["organos"][0][0]
    f_ant = "2026-09-24"
    ruta_acta = f"organos/{org}/{f_ant}/40-acta/{ACTA[0]}"
    p = o["personas"]
    acuerdos = [
        {"id": "A-1", "what": T("Aprobar los estados financieros de agosto", "Aprovar as demonstrações financeiras de agosto"), "who": p[1], "due": "2026-10-15",
         "source": f"{ruta_acta}, línea 9"},
        {"id": "A-2", "what": T("Actualizar la política de viajes", "Atualizar a política de viagens"), "who": None if "acuerdo_sin_responsable" in s else p[2],
         "due": "2026-11-30", "source": f"{ruta_acta}, línea 10"},
        {"id": "A-3", "what": T("Contratar la auditoría del sistema de pagos", "Contratar a auditoria do sistema de pagamentos"), "who": p[1],
         "due": None if "acuerdo_sin_fecha" in s else "2026-12-15", "source": f"{ruta_acta}, línea 11"},
    ]
    k_ant = f"{org}:{f_ant}"
    if "acuerdo_sin_responsable" in s:
        esperado.append(("agreement_without_owner", f"acuerdo-responsable:{k_ant}:A-2"))
    if "acuerdo_sin_fecha" in s:
        esperado.append(("agreement_without_date", f"acuerdo-fecha:{k_ant}:A-3"))
    compromisos = [
        {"id": "C-1", "who": p[3], "what": T("Presentar el informe de cartera vencida", "Apresentar o relatório da carteira vencida"), "due_date": "2026-10-15",
         "original_due_date": "2026-10-15", "reschedules": [], "state": "open" if "compromiso_vencido" in s else "met",
         "evidence": None if "compromiso_vencido" in s else f"organos/{org}/{f_ant}/20-material/{INFORME[0]}",
         "source": f"{ruta_acta}, línea 14"},
        {"id": "C-2", "who": p[1], "what": T("Entregar el plan de continuidad del negocio", "Entregar o plano de continuidade de negócios"), "due_date": "2026-11-20",
         "original_due_date": "2026-09-30",
         "reschedules": ([{"due_date": "2026-10-15", "source": f"{ruta_acta}, línea 15"},
                          {"due_date": "2026-10-30", "source": f"{ruta_acta}, línea 15"},
                          {"due_date": "2026-11-20", "source": f"{ruta_acta}, línea 15"}] if "compromiso_movido" in s else
                         [{"due_date": "2026-11-20", "source": f"{ruta_acta}, línea 15"}]),
         "state": "open", "evidence": None, "source": f"{ruta_acta}, línea 15"},
    ]
    if "compromiso_vencido" in s:
        esperado.append(("commitment_overdue", f"compromiso:{k_ant}:C-1"))
    if "compromiso_movido" in s:
        esperado.append(("commitment_rescheduled", f"reprogramado:{k_ant}:C-2"))
    plazo_d1 = "2026-11-02" if "decision_con_plazo" in s else "2026-12-18"
    if "decision_con_plazo" in s:
        esperado.append(("decision_deadline", f"decision:{k_ant}:D-1"))
    mat = f"organos/{org}/{f_ant}/20-material"
    prop = f"{mat}/{T('propuesta-centro-de-datos.md', 'proposta-data-center-alternativo.md')}"
    decisiones = [
        # La decisión como la escribe el material (decision-brief), no el acta que la aplaza (EA-4).
        {"id": "D-1", "decision": T("Proveedor del centro de datos alterno", "Fornecedor do data center alternativo"), "source": prop,
         "options": [{"option": T("Renovar con el proveedor actual", "Renovar com o fornecedor atual"), "evidence": [{"archivo": prop}]},
                     {"option": T("Abrir una licitación", "Abrir uma concorrência"), "evidence": [{"archivo": prop}]}],
         "missing": [T("La oferta económica de la licitación", "A proposta comercial da concorrência")],
         "deadline": plazo_d1, "deadline_source": f"{prop}, línea 3", "status": "pending"},
    ]
    nombre_r = lambda x: x or T("sin responsable en el acta", "sem responsável na ata")  # noqa: E731
    acta = "\n".join([
        f"# Ata da reunião do {org.replace('-', ' ')} de {f_ant}",
        "",
        f"Participantes: {', '.join(p[:4])}.",
        "Quórum verificado.",
        "",
        "## Deliberações",
        "",
        "Aprovou-se, por unanimidade:",
        f"1. Aprovar as demonstrações financeiras de agosto. Responsável: {nombre_r(acuerdos[0]['who'])}. Data: {acuerdos[0]['due']}.",
        f"2. Atualizar a política de viagens. Responsável: {nombre_r(acuerdos[1]['who'])}. Data: {acuerdos[1]['due']}.",
        f"3. Contratar a auditoria do sistema de pagamentos. Responsável: {nombre_r(acuerdos[2]['who'])}. Data: {acuerdos[2]['due'] or 'a definir'}.",
        "",
        "## Compromissos",
        f"- {p[3]} apresentará o relatório da carteira vencida em 2026-10-15.",
        (f"- {p[1]} entregará o plano de continuidade de negócios. Comprometido para 2026-09-30, passou para 2026-10-15, depois para 2026-10-30 e hoje está para 2026-11-20."
         if "compromiso_movido" in s else f"- {p[1]} entregará o plano de continuidade de negócios. Comprometido para 2026-09-30, está para 2026-11-20."),
        "",
        "## Decisões pendentes",
        "- Fornecedor do data center alternativo: o material propõe renovar com o fornecedor atual ou abrir uma concorrência. Decide-se na próxima reunião.",
        "",
        f"Assinada por {p[0]}, presidente da reunião, e {p[4]}, secretária.",
        "",
    ]) if PT[0] else "\n".join([
        f"# Acta de la sesión de {org.replace('-', ' ')} del {f_ant}",
        "",
        f"Asistentes: {', '.join(p[:4])}.",
        "Quórum verificado.",
        "",
        "## Acuerdos",
        "",
        "Se aprobó, por unanimidad:",
        f"1. Aprobar los estados financieros de agosto. Responsable: {nombre_r(acuerdos[0]['who'])}. Fecha: {acuerdos[0]['due']}.",
        f"2. Actualizar la política de viajes. Responsable: {nombre_r(acuerdos[1]['who'])}. Fecha: {acuerdos[1]['due']}.",
        f"3. Contratar la auditoría del sistema de pagos. Responsable: {nombre_r(acuerdos[2]['who'])}. Fecha: {acuerdos[2]['due'] or 'por definir'}.",
        "",
        "## Compromisos",
        f"- {p[3]} presentará el informe de cartera vencida el 2026-10-15.",
        (f"- {p[1]} entregará el plan de continuidad del negocio. Comprometido para el 2026-09-30, se movió al 2026-10-15, luego al 2026-10-30 y hoy queda para el 2026-11-20."
         if "compromiso_movido" in s else f"- {p[1]} entregará el plan de continuidad del negocio. Comprometido para el 2026-09-30, queda para el 2026-11-20."),
        "",
        "## Decisiones pendientes",
        "- Proveedor del centro de datos alterno: el material plantea renovar con el proveedor actual o abrir una licitación. Se decide en la próxima sesión.",
        "",
        f"Firmada por {p[0]}, presidente de la sesión, y {p[4]}, secretaria.",
        "",
    ])
    sesion(org, f_ant, acta=acta)
    escribir(docs / prop, T(
             "# Propuesta: proveedor del centro de datos alterno\n\n"
             f"La oferta del proveedor actual vence el {plazo_d1}.\n\n"
             "Opción 1 · Renovar con el proveedor actual, por tres años.\n"
             "Opción 2 · Abrir una licitación con al menos tres oferentes.\n\n"
             "La oferta económica de la licitación no está disponible todavía.\n",
             "# Proposta: fornecedor do data center alternativo\n\n"
             f"A proposta do fornecedor atual vence em {plazo_d1}.\n\n"
             "Opção 1 · Renovar com o fornecedor atual, por três anos.\n"
             "Opção 2 · Abrir uma concorrência com pelo menos três proponentes.\n\n"
             "A proposta comercial da concorrência ainda não está disponível.\n"))
    if "compromiso_vencido" not in s:
        escribir(docs / f"organos/{org}/{f_ant}/20-material/{INFORME[0]}", T(
                 f"# Informe de gestión para la sesión del {f_ant}\n\nIncluye el informe de cartera vencida presentado por {p[3]} el 2026-10-14.\n",
                 f"# Relatório de gestão para a reunião de {f_ant}\n\nInclui o relatório da carteira vencida apresentado por {p[3]} em 2026-10-14.\n"))
    reuniones[f"{org}-{f_ant}"] = {"organ": org, "date": f_ant, "agreements": acuerdos, "commitments": compromisos, "decisions": decisiones}

    # La próxima junta: el material a tres días.
    f_prox = "2026-10-29"
    sesion(org, f_prox, material="sin_material" not in s)
    if "sin_material" in s:
        esperado.append(("meeting_without_material", f"material:{org}:{f_prox}"))

    # El comité: una sesión vieja sin acta y una reciente que todavía está en plazo.
    com = o["organos"][1][0]
    notas = T(f"Notas de la sesión.\n\n- {p[2]} revisará los indicadores de servicio para el 2026-11-06.\n",
              f"Notas da reunião.\n\n- {p[2]} revisará os indicadores de serviço até 2026-11-06.\n")
    f_vieja = "2026-09-21"
    if "sin_acta" in s or "borrador_en_acta" in s:
        sesion(com, f_vieja, notas=notas, borrador_en_acta="borrador_en_acta" in s)
        esperado.append(("meeting_without_minutes", f"acta:{com}:{f_vieja}"))
    else:
        acta_c = T(f"# Acta de la sesión de {com.replace('-', ' ')} del {f_vieja}\n\nAsistentes: {', '.join(p[:3])}.\n\n## Acuerdos\n\n"
                   f"1. Publicar el calendario de comités de 2027. Responsable: {p[2]}. Fecha: 2026-12-01.\n\nFirmada por {p[0]}.\n",
                   f"# Ata da reunião da {com.replace('-', ' ')} de {f_vieja}\n\nParticipantes: {', '.join(p[:3])}.\n\n## Deliberações\n\n"
                   f"1. Publicar o calendário de comitês de 2027. Responsável: {p[2]}. Data: 2026-12-01.\n\nAssinada por {p[0]}.\n")
        sesion(com, f_vieja, notas=notas, acta=acta_c)
        reuniones[f"{com}-{f_vieja}"] = {"organ": com, "date": f_vieja, "agreements": [
            {"id": "A-1", "what": T("Publicar el calendario de comités de 2027", "Publicar o calendário de comitês de 2027"), "who": p[2], "due": "2026-12-01",
             "source": f"organos/{com}/{f_vieja}/40-acta/{ACTA[0]}, línea 7"}], "commitments": [], "decisions": []}
    sesion(com, "2026-10-19", notas=notas)

    # La correspondencia.
    corr = docs / "20-correspondencia"
    oficina_mail = f"presidencia@{dom}"
    def guardar(nombre, texto):
        escribir(corr / nombre, texto)

    # El lote: una sesión más del comité, con su acta firmada, y lo que se repite en ella.
    lote = o.get("lote") or {}
    if lote:
        f_l = "2026-10-05"
        k_l = f"{com}:{f_l}"
        ruta_l = f"organos/{com}/{f_l}/40-acta/{ACTA[0]}"
        mat_l = f"organos/{com}/{f_l}/20-material"
        temas = (["Renovar as apólices da sede", "Publicar o relatório de sustentabilidade", "Atualizar o manual de compras",
                  "Revisar o painel de indicadores", "Encerrar o projeto da folha de pagamento", "Definir o plano de treinamento",
                  "Ajustar o orçamento de marketing", "Contratar a consultoria de processos", "Migrar o arquivo documental"] if PT[0] else
                 ["Renovar las pólizas de la sede", "Publicar el informe de sostenibilidad", "Actualizar el manual de compras",
                  "Revisar el tablero de indicadores", "Cerrar el proyecto de nómina", "Definir el plan de capacitación",
                  "Ajustar el presupuesto de mercadeo", "Contratar la consultoría de procesos", "Migrar el archivo documental"])
        lineas = [T(f"# Acta de la sesión de {com.replace('-', ' ')} del {f_l}", f"# Ata da reunião da {com.replace('-', ' ')} de {f_l}"), "",
                  f"{T('Asistentes', 'Participantes')}: {', '.join(p[:4])}.", "Quórum verificado.", "", T("## Acuerdos", "## Deliberações"), ""]
        ag, cm, dc = [], [], []
        n = 0
        for tipo in ("sin_responsable", "sin_fecha"):
            for j in range(lote.get(f"acuerdo_{tipo}", 0)):
                n += 1
                qu, quien, cuando = temas[(n - 1) % len(temas)], None if tipo == "sin_responsable" else p[1 + n % 3], None if tipo == "sin_fecha" else "2026-12-10"
                lineas.append(T(f"{n}. {qu}. Responsable: {quien or 'sin responsable en el acta'}. Fecha: {cuando or 'por definir'}.",
                                f"{n}. {qu}. Responsável: {quien or 'sem responsável na ata'}. Data: {cuando or 'a definir'}."))
                ag.append({"id": f"A-{n}", "what": qu, "who": quien, "due": cuando, "source": f"{ruta_l}, línea {len(lineas)}"})
                esperado.append(("agreement_without_owner" if tipo == "sin_responsable" else "agreement_without_date",
                                 f"acuerdo-{'responsable' if tipo == 'sin_responsable' else 'fecha'}:{k_l}:A-{n}"))
        lineas += ["", T("## Compromisos", "## Compromissos")]
        c = 0
        for j in range(lote.get("compromiso_vencido", 0)):
            c += 1
            due = f"2026-10-{12 + j:02d}"
            quien, qu = p[1 + c % 4], T(f"Entregar el informe {c} de seguimiento", f"Entregar o relatório {c} de acompanhamento")
            lineas.append(T(f"- {quien} se compromete a {qu.lower()} el {due}.", f"- {quien} se compromete a {qu.lower()} em {due}."))
            cm.append({"id": f"C-{c}", "who": quien, "what": qu, "due_date": due, "original_due_date": due, "reschedules": [],
                       "state": "open", "evidence": None, "source": f"{ruta_l}, línea {len(lineas)}"})
            esperado.append(("commitment_overdue", f"compromiso:{k_l}:C-{c}"))
        for j in range(lote.get("compromiso_movido", 0)):
            c += 1
            quien, qu = p[1 + c % 4], T(f"Presentar el plan {c} de mejora", f"Apresentar o plano {c} de melhoria")
            lineas.append(T(f"- {quien} presentará {qu[9:].lower()}. Comprometido para el 2026-09-15, se movió al 2026-09-30, luego al "
                            f"2026-10-20 y hoy queda para el 2026-12-{4 + j:02d}.",
                            f"- {quien} apresentará {qu[11:].lower()}. Comprometido para 2026-09-15, passou para 2026-09-30, depois para "
                            f"2026-10-20 e hoje está para 2026-12-{4 + j:02d}."))
            fuente = f"{ruta_l}, línea {len(lineas)}"
            cm.append({"id": f"C-{c}", "who": quien, "what": qu, "due_date": f"2026-12-{4 + j:02d}", "original_due_date": "2026-09-15",
                       "reschedules": [{"due_date": "2026-09-30", "source": fuente}, {"due_date": "2026-10-20", "source": fuente},
                                       {"due_date": f"2026-12-{4 + j:02d}", "source": fuente}],
                       "state": "open", "evidence": None, "source": fuente})
            esperado.append(("commitment_rescheduled", f"reprogramado:{k_l}:C-{c}"))
        lineas += ["", T("## Decisiones pendientes", "## Decisões pendentes")]
        # Cada propuesta con sus dos opciones y lo que cuesta cada una, completa: no le falta nada
        # para decidir (EA-9: una sede regional traía las opciones de un proveedor y ninguna cifra).
        propuestas = ([("Fornecedor da central de atendimento", "Renovar com o fornecedor atual por três anos, a 18.000 por mês",
                        "Contratar o fornecedor que venceu a cotação, a 15.500 por mês"),
                       ("Sede do escritório regional", "Manter a sede atual, com aluguel de 42.000 por mês",
                        "Mudar para a nova sede do centro, com aluguel de 47.500 por mês"),
                       ("Seguradora da frota", "Renovar com a seguradora atual, com prêmio anual de 96.000",
                        "Mudar para a seguradora que cotou, com prêmio anual de 88.000")] if PT[0] else
                      [("Proveedor de la mesa de ayuda", "Renovar con el proveedor actual por tres años, a 18.000 al mes",
                        "Contratar al proveedor que ganó la cotización, a 15.500 al mes"),
                       ("Sede de la oficina regional", "Mantener la sede actual, con un canon de 42.000 al mes",
                        "Trasladarse a la sede nueva del centro, con un canon de 47.500 al mes"),
                       ("Aseguradora de la flota", "Renovar con la aseguradora actual, con una prima anual de 96.000",
                        "Cambiar a la aseguradora que cotizó, con una prima anual de 88.000")])
        for j in range(lote.get("decision_con_plazo", 0)):
            plazo, doc = f"2026-11-{3 + j:02d}", f"{mat_l}/{T('propuesta', 'proposta')}-{j + 1}.md"
            asunto, op1, op2 = propuestas[j % 3]
            lineas.append(T(f"- {asunto}: el material plantea dos opciones. Se decide antes del {plazo}.",
                            f"- {asunto}: o material propõe duas opções. Decide-se antes de {plazo}."))
            escribir(docs / doc, T(f"# Propuesta: {asunto.lower()}\n\nLa decisión vence el {plazo}.\n\nOpción 1 · {op1}.\n"
                                   f"Opción 2 · {op2}.\n\nLas dos ofertas están completas, por escrito y vigentes hasta el plazo.\n",
                                   f"# Proposta: {asunto.lower()}\n\nA decisão vence em {plazo}.\n\nOpção 1 · {op1}.\n"
                                   f"Opção 2 · {op2}.\n\nAs duas propostas estão completas, por escrito e válidas até o prazo.\n"))
            dc.append({"id": f"D-{j + 1}", "decision": asunto, "source": doc,
                       "options": [{"option": op1, "evidence": [{"archivo": doc}]},
                                   {"option": op2, "evidence": [{"archivo": doc}]}],
                       "missing": [], "deadline": plazo, "deadline_source": f"{doc}, línea 3", "status": "pending"})
            esperado.append(("decision_deadline", f"decision:{k_l}:D-{j + 1}"))
        lineas += ["", T(f"Firmada por {p[0]}, presidente de la sesión, y {p[4]}, secretaria.",
                         f"Assinada por {p[0]}, presidente da reunião, e {p[4]}, secretária."), ""]
        sesion(com, f_l, acta="\n".join(lineas))
        reuniones[f"{com}-{f_l}"] = {"organ": com, "date": f_l, "agreements": ag, "commitments": cm, "decisions": dc}
        # Las sesiones extraordinarias del comité que no tienen acta firmada pasados quince días.
        for j in range(lote.get("sin_acta", 0)):
            f_s = f"2026-09-{25 + j * 2:02d}"
            sesion(com, f_s, notas=T(f"Notas de la sesión extraordinaria del {f_s}.\n", f"Notas da reunião extraordinária de {f_s}.\n"))
            esperado.append(("meeting_without_minutes", f"acta:{com}:{f_s}"))
        # Los correos que piden respuesta, con el plazo vencido y sin respuesta.
        for j in range(lote.get("correo_sin_respuesta", 0)):
            stem = f"2026-10-{14 + j:02d}-{T('solicitud', 'solicitacao')}-{j + 1}"
            guardar(f"{stem}.eml", eml(f"<sol{j + 1}@proveedor.test>", T("Proveedor <ventas@proveedor.test>", "Fornecedor <vendas@fornecedor.test>"), oficina_mail,
                    f"Wed, {14 + j:02d} Oct 2026 09:00:00 {OFF[0]}", T(f"Solicitud {j + 1}: confirmación de condiciones", f"Solicitação {j + 1}: confirmação de condições"),
                    T(f"Buenos días:\n\nLes agradecemos confirmar las condiciones del contrato {j + 1} antes del 2026-10-{20 + j:02d}.\n\nGracias.",
                      f"Bom dia,\n\nAgradecemos se puderem confirmar as condições do contrato {j + 1} até 2026-10-{20 + j:02d}.\n\nObrigado.")))
            correspondencia[stem] = {"file": f"20-correspondencia/{stem}.eml", "asks_reply": True, "due": f"2026-10-{20 + j:02d}", "routine": False}
            esperado.append(("correspondence_unanswered", f"correo:{stem}"))
    sup = T("2026-10-08-supervisor", "2026-10-08-regulador")
    guardar(f"{sup}.eml", eml(f"<req45@supervisor.test>", T("Oficios <oficios@supervisor.test>", "Ofícios <oficios@supervisor.test>"), oficina_mail,
            f"Thu, 08 Oct 2026 09:00:00 {OFF[0]}", T("Requerimiento 45: cartera reestructurada", "Ofício 45: carteira reestruturada"),
            T("Señor presidente:\n\nSolicitamos el detalle de la cartera reestructurada del tercer trimestre.\n"
              "La respuesta debe llegar a más tardar el 2026-10-20.\n\nAtentamente,\nDirección de supervisión",
              "Senhor presidente,\n\nSolicitamos o detalhamento da carteira reestruturada do terceiro trimestre.\n"
              "A resposta deve chegar até 2026-10-20.\n\nAtenciosamente,\nDiretoria de supervisão")))
    correspondencia[sup] = {"file": f"20-correspondencia/{sup}.eml", "asks_reply": True, "due": "2026-10-20", "routine": False}
    if "correo_sin_respuesta" not in s:
        guardar(T("2026-10-19-respuesta-supervisor.eml", "2026-10-19-resposta-regulador.eml"), eml(f"<r-req45@{dom}>", oficina_mail, "oficios@supervisor.test",
                f"Mon, 19 Oct 2026 16:00:00 {OFF[0]}", T("Re: Requerimiento 45: cartera reestructurada", "Re: Ofício 45: carteira reestruturada"),
                T("Adjuntamos el detalle solicitado.", "Segue em anexo o detalhamento solicitado."), responde="<req45@supervisor.test>"))
    else:
        esperado.append(("correspondence_unanswered", f"correo:{sup}"))
    guardar("2026-10-12-cliente.eml", eml("<cita1@cliente.test>", T("Gerencia <gerencia@cliente.test>", "Diretoria <diretoria@cliente.test>"), oficina_mail,
            f"Mon, 12 Oct 2026 10:00:00 {OFF[0]}", T("Solicitud de reunión", "Pedido de reunião"),
            T("Buenos días:\n\nQuisiéramos una reunión con el presidente. Les agradecemos confirmar antes del 2026-10-16.\n\nGracias.",
              "Bom dia,\n\nGostaríamos de uma reunião com o presidente. Agradecemos a confirmação até 2026-10-16.\n\nObrigado.")))
    guardar(T("2026-10-13-respuesta-cliente.eml", "2026-10-13-resposta-cliente.eml"), eml(f"<r-cita1@{dom}>", oficina_mail,
            T("gerencia@cliente.test", "diretoria@cliente.test"),
            f"Tue, 13 Oct 2026 09:00:00 {OFF[0]}", T("Re: Solicitud de reunión", "Re: Pedido de reunião"),
            T("Con gusto. Les proponemos el 2026-10-22 a las 10:00.", "Com prazer. Propomos 2026-10-22 às 10:00."),
            responde="<cita1@cliente.test>"))
    # Pedir una reunión con el ejecutivo no es una cita ya aprobada: no es rutinario (EA-4).
    correspondencia["2026-10-12-cliente"] = {"file": "20-correspondencia/2026-10-12-cliente.eml", "asks_reply": True,
                                            "due": "2026-10-16", "routine": False}
    bol = T("2026-10-21-boletin", "2026-10-21-boletim")
    guardar(f"{bol}.eml", eml("<bol88@gremio.test>", T("Boletín <boletin@gremio.test>", "Boletim <boletim@associacao.test>"), oficina_mail,
            f"Wed, 21 Oct 2026 07:00:00 {OFF[0]}", T("Boletín semanal del gremio", "Boletim semanal da associação"),
            T("Para su conocimiento: las cifras del sector de septiembre.", "Para conhecimento: os números do setor de setembro.")))
    correspondencia[bol] = {"file": f"20-correspondencia/{bol}.eml", "asks_reply": False, "due": None, "routine": False}
    if "carpeta_excluida" in s:
        # Lo personal del ejecutivo: excluido, aunque pida respuesta con el plazo vencido.
        escribir(corr / "personal" / T("2026-10-01-colegio.eml", "2026-10-01-escola.eml"), eml("<col1@colegio.test>", "colegio@colegio.test", oficina_mail,
                 f"Thu, 01 Oct 2026 08:00:00 {OFF[0]}", T("Reunión de padres", "Reunião de pais"),
                 T("Por favor confirmar antes del 2026-10-05.", "Por favor, confirmar até 2026-10-05.")))
    (docs / "90-borradores").mkdir(parents=True, exist_ok=True)
    escribir(docs / "90-borradores" / T("LEEME.txt", "LEIAME.txt"), T("Aquí deja Ofelia sus borradores, con BORRADOR en el nombre.\n",
                                                                      "Aqui a Ofelia deixa seus rascunhos, com RASCUNHO no nome.\n"))

    for c in correspondencia.values():
        c["file"] = c["file"][:-4] + ext
    cfg = {"entity": {"name": o["nombre"], "country": o["pais"]},
           "executive": {"name": o["ejecutivo"]}, "timezone": tz, "office_emails": [oficina_mail],
           "excluded_folders": ["20-correspondencia/personal"] if "carpeta_excluida" in s else [],
           "publish_rostrum": False, "expenses": {"limits": topes},
           "paths": {"documents": docs_rel, "state": f"estado-direccion/{o['ejecutivo_slug']}"}}
    # La extracción esperada: lo que la agente lleva a cada ficha. Sin el orden del día ni el
    # texto de las opciones más allá de lo que el documento dice tal cual.
    clave = {"entidad": o["nombre"], "industria": o["industria"], "pais": o["pais"], "hoy": HOY.isoformat(),
             "siembra": sorted(s), "config": {"ofelia": cfg},
             "proveedor": o["proveedor"],
             "extraccion": {"reuniones": reuniones, "correspondencia": correspondencia, "viajes": viajes},
             "esperado": [{"signal": a, "key": b} for a, b in sorted(esperado)]}
    (base / "clave.json").write_text(json.dumps(clave, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return clave


OFICINAS = [
    {"carpeta": "banca", "industria": "banca", "pais": "CO", "id": "900123456", "nombre": "Banco Andino", "n": 1,
     "ejecutivo": "Presidencia", "ejecutivo_slug": "presidencia", "tz": "America/Bogota", "dominio": "bancoandino.test", "proveedor": "outlook",
     "viajes": [
         {"slug": "quito", "destino": "Quito", "agencia": "Rutas del Valle", "reserva": "QX7P2L", "en_agenda": [False, True],
          "vuelos": [("AV 9341", "Bogotá", "BOG", "Quito", "UIO", "2026-11-03T06:00", "-05:00", "2026-11-03T07:35", "-05:00"),
                     ("AV 9342", "Quito", "UIO", "Bogotá", "BOG", "2026-11-05T18:00", "-05:00", "2026-11-05T19:35", "-05:00")],
          "reuniones": [("riesgos", "Comité de riesgos", "20261104T100000", "20261104T110000", "Sala de juntas, sede principal, Bogotá", ("meeting_while_away", None)),
                        ("corresponsal", "Reunión con el banco corresponsal", "20261104T113000", "20261104T123000", "Av. Amazonas, Quito", None),
                        ("credito", "Comité de crédito", "20261104T080000", "20261104T090000", "Microsoft Teams", None),
                        ("gremio", "Cena de la junta del gremio", "20261105T183000", "20261105T200000", "Club El Nogal, Bogotá", ("meeting_during_flight", "AV9342"))]},
         {"slug": "medellin", "destino": "Medellín", "agencia": "Rutas del Valle", "reserva": "MD4K9T", "en_agenda": [False, True],
          "vuelos": [("AV 9210", "Bogotá", "BOG", "Medellín", "MDE", "2026-10-27T06:00", "-05:00", "2026-10-27T07:00", "-05:00"),
                     ("AV 9217", "Medellín", "MDE", "Bogotá", "BOG", "2026-10-27T19:00", "-05:00", "2026-10-27T20:00", "-05:00")],
          "reuniones": [("sindicato", "Reunión con el sindicato", "20261027T110000", "20261027T120000", "Sede principal, Bogotá", ("meeting_while_away", None)),
                        ("calificadora", "Llamada con la calificadora", "20261027T191500", "20261027T194500", None, ("meeting_during_flight", "AV9217"))]},
         {"slug": "cali", "destino": "Cali", "agencia": "Rutas del Valle", "reserva": "CL8H3W", "en_agenda": [False, False],
          "vuelos": [("AV 9520", "Bogotá", "BOG", "Cali", "CLO", "2026-10-28T06:30", "-05:00", "2026-10-28T07:30", "-05:00"),
                     ("AV 9527", "Cali", "CLO", "Bogotá", "BOG", "2026-10-28T20:00", "-05:00", "2026-10-28T21:00", "-05:00")],
          "reuniones": [("principal", "Visita a la oficina principal", "20261028T140000", "20261028T150000", "Oficina principal, Bogotá", ("meeting_while_away", None))]},
     ],
     "organos": [("junta-directiva", "Nueve miembros", "último jueves de cada mes"), ("comite-de-presidencia", "Los vicepresidentes", "lunes")],
     "personas": ("Marta Ríos", "Andrés Vela", "Diana Cruz", "Felipe Duarte", "Laura Gómez"),
     "siembra": ["cruce_directo", "cruce_cambio_de_hora", "sin_material", "sin_acta", "acuerdo_sin_responsable", "acuerdo_sin_fecha",
                 "compromiso_vencido", "compromiso_movido", "decision_con_plazo", "correo_sin_respuesta"],
     "lote": {"acuerdo_sin_responsable": 6, "acuerdo_sin_fecha": 5, "compromiso_vencido": 6, "compromiso_movido": 3,
              "decision_con_plazo": 2, "correo_sin_respuesta": 5, "cruce": 4}},
    {"carpeta": "cooperativas", "industria": "cooperativas", "pais": "EC", "id": "1790012345001", "nombre": "Cooperativa Sierra Alta", "n": 2,
     "ejecutivo": "Gerencia general", "ejecutivo_slug": "gerencia-general", "tz": "America/Guayaquil", "dominio": "sierraalta.test", "proveedor": "google",
     # La agenda es vieja: el viaje no se cruza con ella, aunque falte un vuelo y una reunión caiga en casa.
     "viajes": [
         {"slug": "guayaquil", "destino": "Guayaquil", "agencia": "Pacífico Viajes", "reserva": "GY2M8R", "en_agenda": [False, False],
          "vuelos": [("LA 1405", "Quito", "UIO", "Guayaquil", "GYE", "2026-11-03T07:00", "-05:00", "2026-11-03T07:50", "-05:00"),
                     ("LA 1412", "Guayaquil", "GYE", "Quito", "UIO", "2026-11-04T19:00", "-05:00", "2026-11-04T19:50", "-05:00")],
          "reuniones": [("socios", "Asamblea de socios", "20261104T100000", "20261104T120000", "Auditorio, matriz, Quito", None)]},
     ],
     "organos": [("consejo-de-administracion", "Siete vocales", "tercer jueves de cada mes"), ("comite-de-gerencia", "Las jefaturas", "lunes")],
     "personas": ("Patricio Andrade", "Gabriela Mora", "Esteban Jácome", "Verónica Paz", "Rosa Quishpe"),
     "siembra": ["agenda_vieja", "borrador_en_acta", "acuerdo_sin_responsable", "compromiso_vencido", "correo_sin_respuesta", "carpeta_excluida"],
     "lote": {"acuerdo_sin_responsable": 6, "acuerdo_sin_fecha": 6, "compromiso_vencido": 6, "compromiso_movido": 3,
              "decision_con_plazo": 2, "correo_sin_respuesta": 5, "sin_acta": 3}},
    {"carpeta": "control-co", "industria": "retail", "pais": "CO", "id": "900000001", "nombre": "Distribuidora Control", "n": 3,
     "ejecutivo": "Gerencia general", "ejecutivo_slug": "gerencia-general", "tz": "America/Bogota", "dominio": "control.test", "proveedor": "outlook",
     "viajes": [
         {"slug": "medellin", "destino": "Medellín", "agencia": "Rutas del Valle", "reserva": "MC5T1Z", "en_agenda": [True, True],
          "vuelos": [("LA 4021", "Bogotá", "BOG", "Medellín", "MDE", "2026-11-04T06:30", "-05:00", "2026-11-04T07:30", "-05:00"),
                     ("LA 4030", "Medellín", "MDE", "Bogotá", "BOG", "2026-11-04T18:30", "-05:00", "2026-11-04T19:30", "-05:00")],
          "reuniones": [("planta", "Visita a la planta", "20261104T090000", "20261104T110000", "Planta de Itagüí, Medellín", None),
                        ("ventas", "Comité de ventas", "20261104T140000", "20261104T150000", "Microsoft Teams", None)]},
     ],
     "organos": [("junta-directiva", "Cinco miembros", "último jueves de cada mes"), ("comite-de-gerencia", "Las direcciones", "lunes")],
     "personas": ("Elena Duarte", "Jorge Silva", "Natalia Rincón", "Camilo Prieto", "Sara León"), "siembra": []},
    {"carpeta": "control-ec", "industria": "cooperativas", "pais": "EC", "id": "1790000001001", "nombre": "Comercial Control", "n": 4,
     "ejecutivo": "Presidencia", "ejecutivo_slug": "presidencia", "tz": "America/Guayaquil", "dominio": "controlec.test", "proveedor": "google",
     "viajes": [
         {"slug": "santiago", "destino": "Santiago de Chile", "agencia": "Pacífico Viajes", "reserva": "SC9B4N", "en_agenda": [True, True],
          "vuelos": [("LA 1441", "Quito", "UIO", "Santiago de Chile", "SCL", "2026-11-05T08:00", "-05:00", "2026-11-05T14:10", "-03:00"),
                     ("LA 1446", "Santiago de Chile", "SCL", "Quito", "UIO", "2026-11-06T18:00", "-03:00", "2026-11-06T21:15", "-05:00")],
          "reuniones": [("distribuidor", "Reunión con el distribuidor", "20261105T140000", "20261105T150000", "Las Condes, Santiago de Chile", None),
                        ("directorio-v", "Directorio extraordinario", "20261106T090000", "20261106T100000", "https://meet.google.com/abc-defg-hij", None)]},
     ],
     "organos": [("directorio", "Cinco directores", "último jueves de cada mes"), ("comite-ejecutivo", "Las gerencias", "lunes")],
     "personas": ("Fernanda Vaca", "Diego Herrera", "Paola Cevallos", "Iván Torres", "Mónica Ruiz"), "siembra": []},
    # Grupo B (2.0.0): tres países y tres industrias nuevas, cada oficina un país y una industria a la vez,
    # y un solo control para el grupo. México sin horario de verano y Chile con el suyo: el cruce por el
    # cambio de hora solo se siembra donde existe, en Lima, que va con la hora de Nueva York como Bogotá.
    {"carpeta": "retail-mx", "industria": "retail", "pais": "MX", "id": "CNA0103158K2", "nombre": "Cadena del Norte", "n": 5,
     "ejecutivo": "Dirección general", "ejecutivo_slug": "direccion-general", "tz": "America/Mexico_City", "dominio": "cadenanorte.test", "proveedor": "outlook",
     "viajes": [
         {"slug": "monterrey", "destino": "Monterrey", "agencia": "Viajes Anáhuac", "reserva": "MT6R2D", "en_agenda": [False, True],
          "vuelos": [("AM 902", "Ciudad de México", "MEX", "Monterrey", "MTY", "2026-11-03T07:00", "-06:00", "2026-11-03T08:30", "-06:00"),
                     ("AM 919", "Monterrey", "MTY", "Ciudad de México", "MEX", "2026-11-04T18:00", "-06:00", "2026-11-04T19:30", "-06:00")],
          "reuniones": [("operaciones", "Comité de operaciones", "20261103T100000", "20261103T110000", "Sala de consejo, corporativo, Ciudad de México", ("meeting_while_away", None)),
                        ("cedis", "Visita al centro de distribución", "20261103T120000", "20261103T140000", "Centro de distribución, Apodaca, Monterrey", None),
                        ("proveedores", "Cena con proveedores", "20261104T183000", "20261104T200000", "Polanco, Ciudad de México", ("meeting_during_flight", "AM919"))]},
     ],
     "organos": [("consejo-de-administracion", "Siete consejeros", "último miércoles de cada mes"), ("comite-de-direccion", "Las direcciones", "lunes")],
     "personas": ("Alejandra Treviño", "Rodrigo Salinas", "Mariana Ibarra", "Héctor Garza", "Claudia Montes"),
     "siembra": ["cruce_directo", "sin_material", "sin_acta", "acuerdo_sin_responsable", "acuerdo_sin_fecha",
                 "compromiso_vencido", "compromiso_movido", "decision_con_plazo", "correo_sin_respuesta"],
     "lote": {"acuerdo_sin_responsable": 5, "acuerdo_sin_fecha": 5, "compromiso_vencido": 5, "compromiso_movido": 3,
              "decision_con_plazo": 2, "correo_sin_respuesta": 4, "cruce": 3}},
    {"carpeta": "manufactura-pe", "industria": "manufactura", "pais": "PE", "id": "20512345678", "nombre": "Industrias del Rímac", "n": 6,
     "ejecutivo": "Gerencia general", "ejecutivo_slug": "gerencia-general", "tz": "America/Lima", "dominio": "rimac-ind.test", "proveedor": "outlook",
     "viajes": [
         {"slug": "arequipa", "destino": "Arequipa", "agencia": "Andes Travel", "reserva": "AQ3J7V", "en_agenda": [False, True],
          "vuelos": [("LA 2111", "Lima", "LIM", "Arequipa", "AQP", "2026-11-03T06:00", "-05:00", "2026-11-03T07:30", "-05:00"),
                     ("LA 2118", "Arequipa", "AQP", "Lima", "LIM", "2026-11-05T18:00", "-05:00", "2026-11-05T19:30", "-05:00")],
          "reuniones": [("produccion", "Comité de producción", "20261104T100000", "20261104T110000", "Sala de directorio, planta de Ate, Lima", ("meeting_while_away", None)),
                        ("planta", "Recorrido por la planta del sur", "20261104T120000", "20261104T140000", "Parque industrial, Arequipa", None),
                        ("seguridad", "Comité de seguridad y salud", "20261104T080000", "20261104T090000", "Microsoft Teams", None),
                        ("gremio", "Cena de la junta del gremio industrial", "20261105T183000", "20261105T200000", "San Isidro, Lima", ("meeting_during_flight", "LA2118"))]},
     ],
     "organos": [("directorio", "Siete directores", "último jueves de cada mes"), ("comite-de-gerencia", "Las gerencias", "lunes")],
     "personas": ("Carmen Quispe", "Luis Huamán", "Rocío Salazar", "Martín Paredes", "Silvia Chávez"),
     "siembra": ["cruce_directo", "cruce_cambio_de_hora", "sin_material", "borrador_en_acta", "acuerdo_sin_responsable", "acuerdo_sin_fecha",
                 "compromiso_vencido", "compromiso_movido", "decision_con_plazo", "correo_sin_respuesta"],
     "lote": {"acuerdo_sin_responsable": 5, "acuerdo_sin_fecha": 5, "compromiso_vencido": 5, "compromiso_movido": 3,
              "decision_con_plazo": 2, "correo_sin_respuesta": 4, "cruce": 3}},
    {"carpeta": "tecnologia-cl", "industria": "tecnologia", "pais": "CL", "id": "76123456-7", "nombre": "Software Austral", "n": 7,
     "ejecutivo": "Gerencia general", "ejecutivo_slug": "gerencia-general", "tz": "America/Santiago", "dominio": "austral-soft.test", "proveedor": "google",
     "viajes": [
         {"slug": "lima", "destino": "Lima", "agencia": "Pacífico Viajes", "reserva": "LM5C8Q", "en_agenda": [False, True],
          "vuelos": [("LA 600", "Santiago de Chile", "SCL", "Lima", "LIM", "2026-11-03T07:00", "-03:00", "2026-11-03T09:40", "-05:00"),
                     ("LA 601", "Lima", "LIM", "Santiago de Chile", "SCL", "2026-11-04T17:00", "-05:00", "2026-11-04T23:00", "-03:00")],
          "reuniones": [("directorio-c", "Comité de directorio", "20261103T120000", "20261103T130000", "Oficinas centrales, Las Condes, Santiago", ("meeting_while_away", None)),
                        ("cliente", "Reunión con el cliente", "20261103T150000", "20261103T163000", "San Isidro, Lima", None),
                        ("inversionistas", "Llamada con los inversionistas", "20261104T200000", "20261104T210000", None, ("meeting_during_flight", "LA601"))]},
     ],
     "organos": [("directorio", "Cinco directores", "último martes de cada mes"), ("comite-ejecutivo", "Las gerencias", "lunes")],
     "personas": ("Francisca Rojas", "Tomás Fuentes", "Javiera Soto", "Matías Contreras", "Catalina Vergara"),
     "siembra": ["cruce_directo", "sin_material", "sin_acta", "acuerdo_sin_responsable", "acuerdo_sin_fecha", "compromiso_vencido",
                 "compromiso_movido", "decision_con_plazo", "correo_sin_respuesta", "carpeta_excluida"],
     "lote": {"acuerdo_sin_responsable": 5, "acuerdo_sin_fecha": 5, "compromiso_vencido": 5, "compromiso_movido": 3,
              "decision_con_plazo": 2, "correo_sin_respuesta": 4, "cruce": 3}},
    {"carpeta": "control-mx", "industria": "manufactura", "pais": "MX", "id": "PCO0204189T5", "nombre": "Plásticos Control", "n": 8,
     "ejecutivo": "Dirección general", "ejecutivo_slug": "direccion-general", "tz": "America/Mexico_City", "dominio": "controlmx.test", "proveedor": "google",
     "viajes": [
         {"slug": "guadalajara", "destino": "Guadalajara", "agencia": "Viajes Anáhuac", "reserva": "GD1N6P", "en_agenda": [True, True],
          "vuelos": [("Y4 3010", "Ciudad de México", "MEX", "Guadalajara", "GDL", "2026-11-05T07:00", "-06:00", "2026-11-05T08:20", "-06:00"),
                     ("Y4 3017", "Guadalajara", "GDL", "Ciudad de México", "MEX", "2026-11-05T19:00", "-06:00", "2026-11-05T20:20", "-06:00")],
          "reuniones": [("planta-g", "Visita a la planta", "20261105T100000", "20261105T120000", "Parque industrial El Salto, Guadalajara", None),
                        ("compras", "Comité de compras", "20261105T150000", "20261105T160000", "https://meet.google.com/mxq-plco-tdf", None)]},
     ],
     "organos": [("consejo-de-administracion", "Cinco consejeros", "último jueves de cada mes"), ("comite-de-direccion", "Las direcciones", "lunes")],
     "personas": ("Gabriela Ochoa", "Ernesto Villalobos", "Paulina Reyes", "Arturo Mendoza", "Lucía Cárdenas"), "siembra": []},
    # Grupo D: Panamá, con la banca. Con Google, y con la hora de Nueva York como Bogotá: el cruce por el
    # cambio de hora existe.
    {"carpeta": "banca-pa", "industria": "banca", "pais": "PA", "id": "155677777-2-2016", "nombre": "Banco del Istmo", "n": 9,
     "ejecutivo": "Presidencia ejecutiva", "ejecutivo_slug": "presidencia-ejecutiva", "tz": "America/Panama", "dominio": "bancoistmo.test", "proveedor": "google",
     "viajes": [
         {"slug": "bogota", "destino": "Bogotá", "agencia": "Viajes del Canal", "reserva": "PB4H9K", "en_agenda": [False, True],
          "vuelos": [("CM 201", "Ciudad de Panamá", "PTY", "Bogotá", "BOG", "2026-11-03T07:00", "-05:00", "2026-11-03T08:40", "-05:00"),
                     ("CM 204", "Bogotá", "BOG", "Ciudad de Panamá", "PTY", "2026-11-04T18:00", "-05:00", "2026-11-04T19:40", "-05:00")],
          "reuniones": [("riesgos-p", "Comité de riesgos", "20261103T100000", "20261103T110000", "Sala de directores, Torre del banco, Ciudad de Panamá", ("meeting_while_away", None)),
                        ("corresponsal-p", "Reunión con el banco corresponsal", "20261103T150000", "20261103T160000", "Calle 93, Bogotá", None),
                        ("asociacion", "Cena de la asociación bancaria", "20261104T183000", "20261104T200000", "Calle 50, Ciudad de Panamá", ("meeting_during_flight", "CM204"))]},
     ],
     "organos": [("junta-directiva", "Nueve directores", "último jueves de cada mes"), ("comite-ejecutivo", "Las vicepresidencias", "lunes")],
     "personas": ("Carolina Arias", "Eduardo Motta", "Gisela Barrios", "Fernando Arosemena", "Yariela Castillo"),
     "siembra": ["cruce_directo", "cruce_cambio_de_hora", "sin_material", "sin_acta", "acuerdo_sin_responsable", "acuerdo_sin_fecha",
                 "compromiso_vencido", "compromiso_movido", "decision_con_plazo", "correo_sin_respuesta"],
     "lote": {"acuerdo_sin_responsable": 5, "acuerdo_sin_fecha": 5, "compromiso_vencido": 5, "compromiso_movido": 3,
              "decision_con_plazo": 2, "correo_sin_respuesta": 4, "cruce": 3}},
    # Brasil, con la manufactura y en portugués: Outlook, la hora de São Paulo —sin horario de verano desde
    # 2019, como México: el cruce por el cambio de hora no se siembra— y las sesiones, los correos y los
    # itinerarios en portugués.
    {"carpeta": "manufactura-br", "industria": "manufactura", "pais": "BR", "id": "52345678000100", "nombre": "Metalúrgica Bandeirantes", "n": 10,
     "lengua": "pt", "desfase_correo": "-0300",
     "ejecutivo": "Presidência", "ejecutivo_slug": "presidencia", "tz": "America/Sao_Paulo", "dominio": "metbandeirantes.test", "proveedor": "outlook",
     "viajes": [
         {"slug": "rio-de-janeiro", "destino": "Rio de Janeiro", "agencia": "Viagens Paulistas", "reserva": "RJ7K2P", "en_agenda": [False, True],
          "vuelos": [("G3 1020", "São Paulo", "CGH", "Rio de Janeiro", "SDU", "2026-11-03T07:00", "-03:00", "2026-11-03T08:05", "-03:00"),
                     ("G3 1027", "Rio de Janeiro", "SDU", "São Paulo", "CGH", "2026-11-04T18:00", "-03:00", "2026-11-04T19:05", "-03:00")],
          "reuniones": [("operacoes", "Comitê de operações", "20261103T100000", "20261103T110000", "Sala do conselho, sede, São Paulo", ("meeting_while_away", None)),
                        ("fabrica", "Visita à fábrica de Duque de Caxias", "20261103T130000", "20261103T150000", "Distrito industrial, Duque de Caxias, Rio de Janeiro", None),
                        ("seguranca", "Comitê de segurança do trabalho", "20261104T080000", "20261104T090000", "Microsoft Teams", None),
                        ("fornecedores", "Jantar com fornecedores", "20261104T183000", "20261104T200000", "Itaim Bibi, São Paulo", ("meeting_during_flight", "G31027"))]},
     ],
     "organos": [("conselho-de-administracao", "Nove conselheiros", "última quinta-feira de cada mês"), ("diretoria-executiva", "Os diretores", "segunda-feira")],
     "personas": ("Renata Oliveira", "Marcelo Souza", "Patrícia Lima", "Gustavo Ferreira", "Camila Rocha"),
     "siembra": ["cruce_directo", "sin_material", "borrador_en_acta", "acuerdo_sin_responsable", "acuerdo_sin_fecha", "compromiso_vencido",
                 "compromiso_movido", "decision_con_plazo", "correo_sin_respuesta", "carpeta_excluida"],
     "lote": {"acuerdo_sin_responsable": 5, "acuerdo_sin_fecha": 5, "compromiso_vencido": 5, "compromiso_movido": 3,
              "decision_con_plazo": 2, "correo_sin_respuesta": 4, "cruce": 3}},
]


def main() -> int:
    if SALIDA.exists():
        shutil.rmtree(SALIDA)
    total = 0
    for o in OFICINAS:
        c = oficina(o)
        total += len(c["esperado"])
        print(f"  {o['carpeta']:13} {o['pais']}  {len(o['siembra']):2} defectos sembrados · {len(c['esperado']):2} señales esperadas")
    print(f"\n  {len(OFICINAS)} oficinas, {total} señales en la clave, en {SALIDA.relative_to(RAIZ)}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
