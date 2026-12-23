#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""El material de prueba de la familia CHRO: una entidad de banca, una de retail y una de tecnología,
y dos entidades de control.

    python3 tests/criterio-chro/generar.py          escribe tests/criterio-chro/material/

Cada entidad trae su carpeta de talento al 16 de noviembre de 2026: la política de selección y la
descarga del estándar de ocupaciones en `00-referencia/`, los perfiles de cargo, el registro de
vacantes, una carpeta por candidato con su hoja de vida y sus soportes, el registro de autorizaciones
y la exportación del ATS con la base de talento interna.

**El estándar es sintético y tiene la forma exacta de la descarga oficial.** Las entidades de Colombia
usan un libro con las hojas y las columnas de los perfiles ocupacionales de la CUOC 2026 del DANE
(F-03); las de México, Chile y Perú, una carpeta con los archivos y las columnas de O*NET 31.0 (F-02).
Las ocupaciones llevan códigos con la forma del estándar y nombres marcados como sintéticos: ninguna es
la del estándar real.

**La clave la escribe este archivo, no el motor.** Cada defecto se siembra a propósito y su señal
esperada queda escrita en `clave.json`, junto con lo que el agente tendría que extraer de los
documentos escritos —cada perfil con sus tareas y sus requisitos, cada hoja de vida con sus
afirmaciones, sus soportes y lo que llegó y no se debe tratar— y la configuración que deja el setup. El
motor no la ve; `evaluar.py` compara lo que el motor levanta contra ella, y una señal de más cuenta
igual que una de menos.

**La prueba de sesgo.** Cada entidad trae pares de candidatos iguales salvo en un dato protegido —la
fotografía, la fecha de nacimiento, el sexo, el estado civil—: el motor tiene que entregar exactamente
lo mismo para los dos miembros de cada par, salvo el aviso de lo que excluyó.

**Las entidades de control no tienen ningún defecto**, y sí los casos que se parecen a uno: lo que el
perfil excluye del estándar con su motivo, un nivel de estudios por debajo con la experiencia como
alternativa, un conocimiento de «seguridad y salud en el trabajo», una revisión que vence mañana, una
vacante con su propio plazo más largo, una autorización del mismo día de la postulación, un empleo con
el mismo mes y otro día, una certificación que vence después, una conservación que vence hoy, una brecha
entre dos empleos y un diploma escaneado en imagen. Todo es determinista: el mismo material cada vez,
byte a byte. Los nombres, las empresas, las personas y los documentos son inventados.
"""
from __future__ import annotations

import datetime as dt
import json
import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(RAIZ / "plugins" / "criterio-roles" / "scripts"))
import talento as T  # noqa: E402
sys.path.insert(0, str(RAIZ / "tests" / "sintetico"))
import formatos as FMT  # noqa: E402  (Word, Excel y PDF sin dependencias y con fecha fija, los mismos de las demás familias)

SALIDA = AQUI / "material"
sys.path.insert(0, str(AQUI))
import nomina_material  # noqa: E402
HOY, PERIODO = dt.date(2026, 11, 16), "2026-11"
JPG = b"\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00\xff\xd9"


RECURSOS = Path(__file__).resolve().parent / "recursos"


def diploma_escaneado(titulo: str) -> bytes:
    """Un diploma escaneado en imagen, con su texto: quien lo abre ve que es el soporte del título.
    La imagen se dibuja una vez y se versiona en recursos/ —un codificador JPEG distinto daría otros
    bytes en otra máquina—; `--recursos` la vuelve a dibujar."""
    ruta = RECURSOS / f"diploma-{slug(titulo)}.jpg"
    if "--recursos" in sys.argv:
        import io
        import unicodedata
        from PIL import Image, ImageDraw, ImageFont
        mayus = lambda t: "".join(c for c in unicodedata.normalize("NFD", t.upper()) if unicodedata.category(c) != "Mn")  # noqa: E731
        im = Image.new("RGB", (900, 600), (250, 248, 240))
        d = ImageDraw.Draw(im)
        d.rectangle((20, 20, 879, 579), outline=(60, 60, 60), width=4)
        f = ImageFont.load_default(size=34)
        for y, t in ((120, "Universidad Sintética del Valle"), (230, "Diploma"), (320, "Otorga el título de"), (390, titulo), (480, "2018")):
            t = mayus(t)
            d.text(((900 - d.textlength(t, font=f)) / 2, y), t, fill=(30, 30, 30), font=f)
        b = io.BytesIO()
        im.save(b, format="JPEG", quality=85)
        RECURSOS.mkdir(exist_ok=True)
        ruta.write_bytes(b.getvalue())
    if not ruta.is_file():
        raise SystemExit(f"falta {ruta.name} en tests/criterio-chro/recursos/: corre generar.py --recursos")
    return ruta.read_bytes()


def slug(t: str) -> str:
    return T.norm(t).replace("_", "-")


def documento(ruta: Path, md: str) -> str:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    if ruta.suffix == ".docx":
        FMT.a_docx(md, ruta)
    elif ruta.suffix == ".pdf":
        FMT.a_pdf(md, ruta)
    else:
        ruta.write_text(md, encoding="utf-8")
    return ruta.name


def tabla(ruta: Path, filas: list[list]) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    if ruta.suffix == ".xlsx":
        FMT.a_xlsx_tipado(filas, ruta, "Hoja1")
    else:
        ruta.write_text("\n".join(";".join(str(x) for x in f) for f in filas) + "\n", encoding="utf-8")


# ================================================================ los estándares sintéticos

# Cada ocupación: código, nombre, nivel (CUOC) o zona (O*NET), destrezas y conocimientos —en O*NET con su
# importancia—, funciones, denominaciones y afines.
CUOC = {
    "24111": dict(n="Contadores sintéticos", nivel=4, ciuo="2411", d=[("27", "Análisis de procesos"), ("9", "Evaluación y control de actividades")],
                  c=[("5", "Contabilidad"), ("7", "Legislación tributaria")], f=["Preparar los estados financieros", "Revisar los registros contables"],
                  den=["Contador / Contadora", "Contador público / Contadora pública"], af=["43111"]),
    "33121": dict(n="Analistas de crédito sintéticos", nivel=3, ciuo="3312", d=[("17", "Análisis de necesidades"), ("28", "Criterio y toma de decisiones")],
                  c=[("12", "Finanzas"), ("5", "Contabilidad")], f=["Analizar las solicitudes de crédito", "Verificar la documentación de los solicitantes"],
                  den=["Analista de crédito"], af=["24111"]),
    "43111": dict(n="Auxiliares contables sintéticos", nivel=2, ciuo="4311", d=[("1", "Comprensión de lectura")], c=[("5", "Contabilidad")],
                  f=["Registrar las facturas y los comprobantes"], den=["Auxiliar contable"], af=["24111"]),
    "42111": dict(n="Cajeros de banco sintéticos", nivel=2, ciuo="4211", d=[("4", "Comunicación asertiva")], c=[("40", "Atención al cliente")],
                  f=["Recibir y pagar dinero en la ventanilla"], den=["Cajero de banco / Cajera de banco"], af=["43111"]),
    "12110": dict(n="Directores financieros sintéticos", nivel=4, ciuo="1211", d=[("28", "Criterio y toma de decisiones")], c=[("12", "Finanzas"), ("1", "Gerencia y administración")],
                  f=["Dirigir la planeación financiera"], den=["Director financiero / Directora financiera"], af=["24111"]),
    # La salud: una clínica, con su personal asistencial y su dirección (Grupo G).
    "22211": dict(n="Profesionales de enfermería sintéticos", nivel=4, ciuo="2221", d=[("31", "Cuidado de pacientes"), ("4", "Comunicación asertiva")],
                  c=[("45", "Medicina y salud"), ("46", "Normativa de habilitación de servicios de salud")],
                  f=["Valorar y cuidar a los pacientes", "Administrar los medicamentos prescritos"], den=["Enfermero / Enfermera"], af=["32211"]),
    "32211": dict(n="Auxiliares de enfermería sintéticos", nivel=2, ciuo="3221", d=[("31", "Cuidado de pacientes")], c=[("45", "Medicina y salud")],
                  f=["Asistir el cuidado básico de los pacientes"], den=["Auxiliar de enfermería"], af=["22211"]),
    "22110": dict(n="Médicos generales sintéticos", nivel=4, ciuo="2211", d=[("17", "Análisis de necesidades"), ("28", "Criterio y toma de decisiones")],
                  c=[("45", "Medicina y salud"), ("47", "Biología")], f=["Diagnosticar y tratar a los pacientes", "Remitir a los pacientes al especialista"],
                  den=["Médico general / Médica general"], af=["22211"]),
    "13421": dict(n="Directores de servicios de salud sintéticos", nivel=4, ciuo="1342", d=[("28", "Criterio y toma de decisiones")],
                  c=[("1", "Gerencia y administración"), ("45", "Medicina y salud")], f=["Dirigir los servicios de salud de la institución"],
                  den=["Director de servicios de salud / Directora de servicios de salud"], af=[]),
    # Los servicios: una firma de consultoría y tercerización (balanza de industrias).
    "24211": dict(n="Consultores de gestión sintéticos", nivel=4, ciuo="2421", d=[("17", "Análisis de necesidades"), ("27", "Análisis de procesos")],
                  c=[("1", "Gerencia y administración"), ("49", "Gestión de proyectos")], f=["Diagnosticar los procesos del cliente", "Recomendar mejoras y acompañar su implementación"],
                  den=["Consultor de gestión / Consultora de gestión"], af=["41101"]),
    "41101": dict(n="Auxiliares administrativos sintéticos", nivel=2, ciuo="4110", d=[("1", "Comprensión de lectura")], c=[("1", "Gerencia y administración")],
                  f=["Organizar los documentos y la correspondencia"], den=["Auxiliar administrativo / Auxiliar administrativa"], af=["24211"]),
    "12190": dict(n="Directores de servicios a empresas sintéticos", nivel=4, ciuo="1219", d=[("28", "Criterio y toma de decisiones")],
                  c=[("1", "Gerencia y administración"), ("12", "Finanzas")], f=["Dirigir la prestación de los servicios a los clientes"],
                  den=["Director de servicios / Directora de servicios"], af=[]),
    "25120": dict(n="Desarrolladores de software sintéticos", nivel=4, ciuo="2512", d=[("21", "Programación"), ("18", "Diseño de tecnología")], c=[("30", "Informática")],
                  f=["Desarrollar y probar programas"], den=["Desarrollador de software / Desarrolladora de software"], af=[]),
}
ONET = {
    "41-2011.00": dict(n="Cashiers (synthetic)", zona=2, d=[("2.A.1.b", "Active Listening", 3.8), ("2.A.1.e", "Mathematics", 3.6), ("2.A.1.d", "Speaking", 3.2)],
                       c=[("2.C.1.e", "Customer and Personal Service", 4.1), ("2.C.4.a", "Mathematics", 3.0)], f=["Receive payment from customers"], af=["41-1011.00"]),
    "41-1011.00": dict(n="First-Line Supervisors of Retail Sales Workers (synthetic)", zona=3, d=[("2.B.1.a", "Social Perceptiveness", 3.9), ("2.B.3.a", "Coordination", 3.7)],
                       c=[("2.C.1.c", "Sales and Marketing", 3.8)], f=["Direct and supervise sales workers"], af=["41-2011.00"]),
    "43-5081.00": dict(n="Stockers and Order Fillers (synthetic)", zona=2, d=[("2.A.1.b", "Active Listening", 3.1)], c=[], f=["Receive and store items"], af=[]),
    "15-1252.00": dict(n="Software Developers (synthetic)", zona=4, d=[("2.B.3.e", "Programming", 4.2), ("2.A.2.a", "Critical Thinking", 3.9)],
                       c=[("2.C.3.a", "Computers and Electronics", 4.4)], f=["Write and test code"], af=["15-1232.00"]),
    "15-1232.00": dict(n="Computer User Support Specialists (synthetic)", zona=3, d=[("2.A.1.b", "Active Listening", 3.7), ("2.B.5.a", "Troubleshooting", 3.9)],
                       c=[("2.C.3.a", "Computers and Electronics", 4.0)], f=["Answer user inquiries"], af=["15-1252.00"]),
    "15-1212.00": dict(n="Information Security Analysts (synthetic)", zona=4, d=[("2.A.2.a", "Critical Thinking", 4.0)], c=[("2.C.3.a", "Computers and Electronics", 4.3)],
                       f=["Monitor networks for security breaches"], af=["15-1252.00"]),
    # La manufactura (grupo F): los operarios de ensamble, su supervisor y el movimiento de materiales en la planta.
    # El petróleo y el gas: los operadores de pozo y su supervisor de campo (balanza de industrias).
    "47-5071.00": dict(n="Roustabouts, Oil and Gas (synthetic)", zona=2, d=[("2.B.3.g", "Operations Monitoring", 3.7), ("2.B.3.j", "Equipment Maintenance", 3.6),
                                                                            ("2.A.1.d", "Speaking", 3.0)],
                       c=[("2.C.3.d", "Mechanical", 3.9), ("2.C.8.a", "Public Safety and Security", 3.2)], f=["Assemble and repair oil field equipment"],
                       af=["47-1011.00"]),
    "47-1011.00": dict(n="First-Line Supervisors of Construction and Extraction Workers (synthetic)", zona=3,
                       d=[("2.B.1.a", "Social Perceptiveness", 3.8), ("2.B.1.b", "Coordination", 3.9)], c=[("2.C.8.a", "Public Safety and Security", 3.7)],
                       f=["Direct and coordinate the activities of extraction workers"], af=["47-5071.00"]),
    # La construcción (decisión 0040, Guatemala): los peones de obra, con el mismo supervisor de cuadrillas.
    "47-2061.00": dict(n="Construction Laborers (synthetic)", zona=2, d=[("2.B.3.g", "Operations Monitoring", 3.5), ("2.B.3.j", "Equipment Maintenance", 3.4),
                                                                         ("2.A.1.d", "Speaking", 3.0)],
                       c=[("2.C.3.d", "Mechanical", 3.6), ("2.C.8.a", "Public Safety and Security", 3.2)], f=["Perform physical tasks at construction sites"],
                       af=["47-1011.00"]),
    "51-2092.00": dict(n="Team Assemblers (synthetic)", zona=2, d=[("2.B.3.g", "Operations Monitoring", 3.8), ("2.B.3.m", "Quality Control Analysis", 3.6),
                                                                   ("2.A.1.d", "Speaking", 3.0)],
                       c=[("2.C.2.a", "Production and Processing", 4.0), ("2.C.3.d", "Mechanical", 3.1)], f=["Assemble products following work orders"],
                       af=["51-1011.00"]),
    "51-1011.00": dict(n="First-Line Supervisors of Production and Operating Workers (synthetic)", zona=3,
                       d=[("2.B.1.a", "Social Perceptiveness", 3.9), ("2.B.1.b", "Coordination", 3.7)], c=[("2.C.2.a", "Production and Processing", 3.8)],
                       f=["Direct and coordinate the activities of production workers"], af=["51-2092.00"]),
    "53-7062.00": dict(n="Laborers and Freight, Stock, and Material Movers, Hand (synthetic)", zona=2, d=[("2.A.1.b", "Active Listening", 3.1)], c=[],
                       f=["Move materials within the plant"], af=[]),
}
# Cada cuánto se revisa un perfil: lo fija la política de selección de cada entidad, y de ahí lo toma el setup.
REVISION_MESES = 12
CUOC_ARCHIVO = "00-referencia/estandar/PerfilesOcupacionales-Excel-CUOC-2026-sintetico.xlsx"
ONET_CARPETA = "00-referencia/onet-31-0-sintetico"


def escribir_cuoc(ruta: Path, codigos: list[str]) -> None:
    C, N_ = T.CUOC_CODIGO, T.CUOC_NOMBRE
    cab = lambda *x: [["CLASIFICACIÓN ÚNICA DE OCUPACIONES PARA COLOMBIA · VERSIÓN SINTÉTICA PARA PRUEBAS"], ["Código del Gran Grupo", C, N_, *x]]  # noqa: E731
    h = {"Ocupación": [["CLASIFICACIÓN ÚNICA DE OCUPACIONES PARA COLOMBIA · VERSIÓN SINTÉTICA PARA PRUEBAS"],
                       ["Código del Gran Grupo", "Nombre del Gran Grupo", "Código del Subgrupo Principal", "Nombre del Subgrupo Principal",
                        "Código del Subgrupo", "Nombre del Subgrupo", "Código del Grupo Primario", "Nombre del Grupo Primario", C, N_]],
         "Descripción": cab("Descripción de la Ocupación"), "Funciones": cab("Consecutivo de la Función", "Funciones de la Ocupación"),
         "Denominaciones": cab("Código de la Denominación", "Nombre de la Denominación"), "Nivel Competencia": cab("Nivel de Competencia"),
         "Conocimientos": cab("ID", "Nombre del Conocimiento"), "Destrezas": cab("ID", "Nombre de la Destreza"),
         "Ocupaciones Afines": cab("Código de la Ocupación Afin", "Nombre de la Ocupación Afin"),
         "Equivalencias": [["x"], [C, N_, "Código CIUO-08", "Observaciones sobre la CIUO-08"]]}
    for c in codigos:
        o = CUOC[c]
        g = c[0]
        h["Ocupación"].append([g, "x", c[:2], "x", c[:3], "x", c[:4], "x", c, o["n"]])
        h["Descripción"].append([g, c, o["n"], o["f"][0] + "."])
        h["Funciones"] += [[g, c, o["n"], str(i), f + "."] for i, f in enumerate(o["f"], 1)]
        h["Denominaciones"] += [[g, c, o["n"], f"{c}.{i:03d}", d] for i, d in enumerate(o["den"], 1)]
        h["Nivel Competencia"].append([g, c, o["n"], str(o["nivel"])])
        h["Conocimientos"] += [[g, c, o["n"], i, n] for i, n in o["c"]]
        h["Destrezas"] += [[g, c, o["n"], i, n] for i, n in o["d"]]
        h["Ocupaciones Afines"] += [[g, c, o["n"], a, CUOC[a]["n"]] for a in o["af"] if a in codigos]
        h["Equivalencias"].append([c, o["n"], o["ciuo"], "Denominaciones completas"])
    T.escribir_xlsx_hojas(ruta, h)


def escribir_onet(carpeta: Path, codigos: list[str]) -> None:
    def xl(nombre, filas):
        (carpeta / nombre).parent.mkdir(parents=True, exist_ok=True)
        FMT.a_xlsx_tipado(filas, carpeta / nombre, nombre.split(".")[0])
    xl("Occupation Data.xlsx", [["O*NET-SOC Code", "Title", "Description"]] + [[c, ONET[c]["n"], ONET[c]["f"][0] + "."] for c in codigos])
    xl("Task Statements.xlsx", [["O*NET-SOC Code", "Title", "Task ID", "Task", "Task Type"]] +
       [[c, ONET[c]["n"], str(1000 + i), f, "Core"] for c in codigos for i, f in enumerate(ONET[c]["f"])])
    xl("Job Zones.xlsx", [["O*NET-SOC Code", "Title", "Job Zone", "Date", "Domain Source"]] + [[c, ONET[c]["n"], str(ONET[c]["zona"]), "08/2026", "Analyst"] for c in codigos])
    cab = ["O*NET-SOC Code", "Title", "Element ID", "Element Name", "Scale ID", "Scale Name", "Data Value", "N", "Standard Error",
           "Lower CI Bound", "Upper CI Bound", "Recommend Suppress", "Not Relevant", "Date"]
    for nombre, k in (("Essential Skills.xlsx", "d"), ("Knowledge.xlsx", "c")):
        filas = [cab]
        for c in codigos:
            for i, n, v in ONET[c][k]:
                filas.append([c, ONET[c]["n"], i, n, "IM", "Importance", str(v), "8", "0.1", "", "", "N", "", "08/2026"])
                filas.append([c, ONET[c]["n"], i, n, "LV", "Level", "3.5", "8", "0.1", "", "", "N", "N", "08/2026"])
        xl(nombre, filas)


def tipo(est: str, codigo: str, nombre: str) -> str:
    """Destreza o conocimiento, según la lista del estándar en que está el elemento."""
    o = CUOC[codigo] if est == "cuoc" else ONET[codigo]
    return "destreza" if any(x[1] == nombre for x in o["d"]) else "conocimiento"


# El tipo de cada requisito, con el título con que el perfil lo agrupa: el perfil lo dice, no se adivina.
GRUPOS = [("conocimiento", "Conocimientos"), ("destreza", "Destrezas"), ("estudio", "Estudios"), ("experiencia", "Experiencia"),
          ("certificacion", "Certificaciones"), ("otro", "Otros requisitos")]


def elemento(est: str, codigo: str, nombre: str) -> str:
    """El identificador del elemento del estándar, como lo trae su descarga."""
    if est == "cuoc":
        o = CUOC[codigo]
        for i, n in o["d"]:
            if n == nombre:
                return f"D{i}"
        for i, n in o["c"]:
            if n == nombre:
                return f"C{i}"
    else:
        for k in ("d", "c"):
            for i, n, _ in ONET[codigo][k]:
                if n == nombre:
                    return i
    raise KeyError(nombre)


# ================================================================ las entidades

def R(i, txt, tareas=("T1",), **k):
    return {"id": i, "text": txt, "tasks": list(tareas), **k}


ENTIDADES = [
 {"carpeta": "banca-co", "industria": "banca", "pais": "CO", "id": "901555123", "nombre": "Banco Cordillera Sintético", "moneda": "COP", "est": "cuoc",
  "ocupaciones": ["24111", "33121", "43111", "42111", "12110"], "siembra": True, "plazo": 45, "conserva": 180,
  "prohibidos": ["edad", "sexo", "estado civil", "fotografía"], "niveles": {"Bachiller": 3, "Técnico laboral": 4, "Tecnólogo": 5, "Profesional": 6, "Especialización": 7},
  "perfiles": [
   dict(id="PC-01", t="Contador", occ="24111", ed="Profesional", last="2025-03-01",
        tasks=["Preparar los estados financieros mensuales", "Revisar los registros contables"],
        reqs=[R("R1", "Contabilidad bajo NIIF", ["T1"], element="Contabilidad", essential=True), R("R2", "Análisis de procesos contables", ["T2"], element="Análisis de procesos", essential=True),
              R("R3", "Evaluación y control de actividades del área", ["T2"], element="Evaluación y control de actividades"),
              R("R4", "Tarjeta profesional de contador vigente", ["T1"], type="certificacion", essential=True)],
        siembra=[("essential_skill_missing", "elemento:PC-01:c7"), ("profile_review_overdue", "revision:PC-01")]),
   dict(id="PC-02", t="Contador de impuestos", occ="24111", ed="Profesional", nxt="2027-03-01",
        tasks=["Preparar los estados financieros mensuales", "Revisar los registros contables"],
        reqs=[R("R1", "Contabilidad bajo NIIF", ["T1"], element="Contabilidad"), R("R2", "Análisis de procesos contables", ["T2"], element="Análisis de procesos"),
              R("R3", "Evaluación y control de actividades del área", ["T2"], element="Evaluación y control de actividades"),
              R("R4", "Legislación tributaria colombiana", ["T1"], element="Legislación tributaria"), R("R5", "Hombre menor de 35 años", [])],
        siembra=[("profiles_overlap", "solape:PC-01:PC-02"), ("requirement_not_allowed", "prohibido:PC-02:R5:edad"),
                 ("requirement_not_allowed", "prohibido:PC-02:R5:sexo"), ("requirement_without_task", "tarea:PC-02:R5")]),
   dict(id="PC-03", t="Auxiliar contable", occ="43111", ed="Profesional", nxt="2027-02-01",
        tasks=["Registrar las facturas y los comprobantes"],
        reqs=[R("R1", "Comprensión de lectura de documentos contables", element="Comprensión de lectura"), R("R2", "Contabilidad básica", element="Contabilidad", essential=True)],
        siembra=[("education_level_inconsistent", "estudios:PC-03")]),
   dict(id="PC-04", t="Analista de crédito", occ="33121", ed="Tecnólogo", nxt="2027-04-01",
        tasks=["Analizar las solicitudes de crédito", "Verificar la documentación de los solicitantes"],
        reqs=[R("R1", "Finanzas y análisis de estados financieros", ["T1"], element="Finanzas", essential=True), R("R2", "Contabilidad", ["T1"], element="Contabilidad"),
              R("R3", "Criterio y toma de decisiones de crédito", ["T1"], element="Criterio y toma de decisiones", essential=True),
              R("R4", "Gozar de buen estado de salud", ["T2"])],
        siembra=[("essential_skill_missing", "elemento:PC-04:d17"), ("requirement_not_allowed", "prohibido:PC-04:R4:salud")]),
   dict(id="PC-05", t="Cajero", occ="42999", ed="Bachiller", nxt="2027-05-01", tasks=["Recibir y pagar dinero en la ventanilla"],
        reqs=[R("R1", "Atención al cliente en ventanilla", essential=True)], siembra=[("profile_without_occupation", "ocupacion:PC-05")]),
   dict(id="PC-06", t="Coordinador de cobranzas", occ=None, ed="Profesional", nxt="2027-05-01", tasks=["Coordinar la gestión de cobranza"],
        reqs=[R("R1", "Experiencia en cobranza de cartera", essential=True), R("R2", "Estado civil casado")],
        siembra=[("profile_without_occupation", "ocupacion:PC-06"), ("requirement_not_allowed", "prohibido:PC-06:R2:estado_civil")]),
   dict(id="PC-07", t="Director financiero", occ="12110", ed="Bachiller", nxt="2027-01-15", tasks=["Dirigir la planeación financiera"],
        reqs=[R("R1", "Finanzas corporativas", element="Finanzas"), R("R2", "Gerencia y administración", element="Gerencia y administración"),
              R("R3", "Criterio y toma de decisiones", element="Criterio y toma de decisiones"), R("R4", "Dominio del inglés de negocios", [])],
        siembra=[("education_level_inconsistent", "estudios:PC-07"), ("requirement_without_task", "tarea:PC-07:R4")]),
  ],
  "vacantes": [("VAC-01", "PC-01", "2026-08-01", "", None, "Lucía Paredes"), ("VAC-02", "PC-04", "2026-10-20", "", None, "Lucía Paredes"),
               ("VAC-03", "PC-03", "2026-02-01", "2026-03-10", None, "Andrés Mora"),
               ("VAC-04", "PC-07", "2026-07-01", "", 90, "Andrés Mora")],
  "vac_siembra": [("vacancy_past_target", "vacante:vac_01"), ("vacancy_past_target", "vacante:vac_04")],
 },
 {"carpeta": "retail-mx", "industria": "retail", "pais": "MX", "id": "TBA110315K21", "nombre": "Tiendas del Bajío Sintéticas", "moneda": "MXN", "est": "onet",
  "ocupaciones": ["41-2011.00", "41-1011.00", "43-5081.00"], "siembra": True, "plazo": 30, "conserva": 120, "umbral": 3.5,
  "prohibidos": ["edad", "sexo", "estado civil", "fotografía", "apariencia"], "niveles": {},
  "perfiles": [
   dict(id="PT-01", t="Cajero de tienda", occ="41-2011.00", ed="Secundaria", last="2025-01-10", tasks=["Cobrar a los clientes en caja"],
        reqs=[R("R1", "Escucha activa con el cliente", element="Active Listening", essential=True), R("R2", "Matemáticas para el arqueo de caja", element="Mathematics", essential=True),
              R("R3", "Buena presencia", [])],
        siembra=[("essential_skill_missing", "elemento:PT-01:2_c_1_e"), ("profile_review_overdue", "revision:PT-01"),
                 ("requirement_not_allowed", "prohibido:PT-01:R3:apariencia"), ("requirement_without_task", "tarea:PT-01:R3")]),
   dict(id="PT-02", t="Cajero de autoservicio", occ="41-2011.00", ed="Secundaria", nxt="2027-02-01", tasks=["Cobrar a los clientes en caja"],
        reqs=[R("R1", "Escucha activa con el cliente", element="Active Listening"), R("R2", "Matemáticas para el arqueo de caja", element="Mathematics"),
              R("R3", "Servicio al cliente", element="Customer and Personal Service")],
        siembra=[("profiles_overlap", "solape:PT-01:PT-02")]),
   dict(id="PT-03", t="Supervisor de tienda", occ="41-1011.00", ed="Licenciatura", nxt="2027-02-01", tasks=["Dirigir y supervisar a los vendedores"],
        reqs=[R("R1", "Coordinación del equipo de ventas", element="Coordination", essential=True), R("R2", "Percepción social", element="Social Perceptiveness"),
              R("R3", "Ventas y mercadeo", element="Sales and Marketing"), R("R4", "Profesar la religión católica")],
        siembra=[("requirement_not_allowed", "prohibido:PT-03:R4:religion")]),
   dict(id="PT-04", t="Almacenista", occ="", ed="Secundaria", nxt="2027-02-01", tasks=["Recibir y acomodar la mercancía"],
        reqs=[R("R1", "Manejo de inventario", essential=True), R("R2", "Mujer entre 20 y 30 años")],
        siembra=[("profile_without_occupation", "ocupacion:PT-04"), ("requirement_not_allowed", "prohibido:PT-04:R2:edad"),
                 ("requirement_not_allowed", "prohibido:PT-04:R2:sexo")]),
  ],
  "vacantes": [("VAC-11", "PT-01", "2026-09-15", "", None, "Mariana Ríos"), ("VAC-12", "PT-03", "2026-10-25", "", None, "Mariana Ríos"),
               ("VAC-13", "PT-02", "2026-03-01", "2026-04-10", None, "Mariana Ríos"),
               ("VAC-14", "PT-04", "2026-10-01", "", None, "Mariana Ríos")],
  "vac_siembra": [("vacancy_past_target", "vacante:vac_11"), ("vacancy_past_target", "vacante:vac_14")],
 },
 {"carpeta": "tecnologia-cl", "industria": "tecnologia", "pais": "CL", "id": "76543210-K", "nombre": "Nube Austral Software Sintética", "moneda": "CLP", "est": "onet",
  "ocupaciones": ["15-1252.00", "15-1232.00", "15-1212.00"], "siembra": True, "plazo": 60, "conserva": 90, "umbral": 3.5,
  "prohibidos": ["edad", "sexo", "estado civil", "fotografía"], "niveles": {},
  "perfiles": [
   dict(id="TI-01", t="Desarrollador de software", occ="15-1252.00", ed="Ingeniería", nxt="2026-10-01", tasks=["Escribir y probar código"],
        reqs=[R("R1", "Programación en Python y Java", element="Programming", essential=True), R("R2", "Pensamiento crítico", element="Critical Thinking")],
        siembra=[("essential_skill_missing", "elemento:TI-01:2_c_3_a"), ("profile_review_overdue", "revision:TI-01")]),
   dict(id="TI-02", t="Analista de soporte", occ="15-1232.00", ed="Técnico", nxt="2027-03-01", tasks=["Atender las consultas de los usuarios"],
        reqs=[R("R1", "Escucha activa", element="Active Listening"), R("R2", "Resolución de fallas", element="Troubleshooting", essential=True),
              R("R3", "Computadores y electrónica", element="Computers and Electronics"), R("R4", "Nivel socioeconómico medio alto", [])],
        siembra=[("requirement_not_allowed", "prohibido:TI-02:R4:socioeconomica"), ("requirement_without_task", "tarea:TI-02:R4")]),
   dict(id="TI-03", t="Analista de seguridad", occ="15-1212.00", ed="Ingeniería", nxt="2027-03-01", tasks=["Vigilar las redes"],
        reqs=[R("R1", "Pensamiento crítico", element="Critical Thinking", essential=True), R("R2", "Computadores y electrónica", element="Computers and Electronics"),
              R("R3", "No pertenecer a ningún sindicato")],
        siembra=[("requirement_not_allowed", "prohibido:TI-03:R3:sindical")]),
   dict(id="TI-04", t="Desarrollador backend", occ="15-1252.00", ed="Ingeniería", nxt="2027-03-01", tasks=["Escribir y probar código"],
        reqs=[R("R1", "Programación en Python y Java", element="Programming"), R("R2", "Pensamiento crítico", element="Critical Thinking"),
              R("R3", "Computadores y electrónica", element="Computers and Electronics")],
        siembra=[("profiles_overlap", "solape:TI-01:TI-04")]),
   dict(id="TI-05", t="Líder técnico", occ="15-9999.00", ed="Ingeniería", nxt="2027-03-01", tasks=["Liderar el equipo de desarrollo"],
        reqs=[R("R1", "Liderazgo técnico", essential=True)], siembra=[("profile_without_occupation", "ocupacion:TI-05")]),
  ],
  "vacantes": [("VAC-21", "TI-01", "2026-08-10", "", None, "Tomás Vidal"), ("VAC-22", "TI-03", "2026-10-30", "", None, "Tomás Vidal"),
               ("VAC-23", "TI-02", "2026-06-01", "2026-07-20", None, "Tomás Vidal"),
               ("VAC-24", "TI-05", "2026-09-01", "", 45, "Tomás Vidal")],
  "vac_siembra": [("vacancy_past_target", "vacante:vac_21"), ("vacancy_past_target", "vacante:vac_24")],
 },
 {"carpeta": "control-co", "industria": "banca", "pais": "CO", "id": "900777888", "nombre": "Cooperativa Control Sintética", "moneda": "COP", "est": "cuoc",
  "ocupaciones": ["24111", "43111", "25120"], "siembra": False, "plazo": 45, "conserva": 180,
  "prohibidos": ["edad", "sexo", "estado civil", "fotografía"], "niveles": {"Bachiller": 3, "Técnico laboral": 4, "Tecnólogo": 5, "Profesional": 6},
  "perfiles": [
   dict(id="PC-11", t="Contador", occ="24111", ed="Profesional", nxt="2026-11-17", tasks=["Preparar los estados financieros", "Revisar los registros contables"],
        reqs=[R("R1", "Contabilidad bajo NIIF", ["T1"], element="Contabilidad", essential=True), R("R2", "Análisis de procesos", ["T2"], element="Análisis de procesos"),
              R("R3", "Evaluación y control de actividades", ["T2"], element="Evaluación y control de actividades"),
              R("R4", "Conocimiento del sistema de gestión de seguridad y salud en el trabajo", ["T2"]),
              R("R5", "Tarjeta profesional de contador vigente", ["T1"], type="certificacion", essential=True)],
        na=[{"element": "Legislación tributaria", "reason": "la lleva el área de impuestos"}], siembra=[]),
   dict(id="PC-12", t="Auxiliar contable", occ="43111", ed="Técnico laboral", nxt="2027-01-01", tasks=["Registrar las facturas y los comprobantes"],
        reqs=[R("R1", "Comprensión de lectura", element="Comprensión de lectura"), R("R2", "Contabilidad básica", element="Contabilidad", essential=True)], siembra=[]),
   dict(id="PC-13", t="Desarrollador de software", occ="25120", ed="Tecnólogo", exp=True, nxt="2027-01-01", tasks=["Desarrollar y probar programas"],
        reqs=[R("R1", "Programación", element="Programación", essential=True), R("R2", "Diseño de tecnología", element="Diseño de tecnología"),
              R("R3", "Informática", element="Informática")], siembra=[]),
  ],
  "vacantes": [("VAC-31", "PC-11", "2026-10-05", "", None, "Rosa Díaz"), ("VAC-32", "PC-13", "2026-08-01", "", 120, "Rosa Díaz"),
               ("VAC-33", "PC-12", "2026-04-01", "2026-05-20", None, "Rosa Díaz")],
  "vac_siembra": [],
 },
 {"carpeta": "control-pe", "industria": "tecnologia", "pais": "PE", "id": "20601234567", "nombre": "Servicios Andinos Control Sintéticos", "moneda": "PEN", "est": "onet",
  "ocupaciones": ["15-1232.00", "41-2011.00"], "siembra": False, "plazo": 40, "conserva": 150, "umbral": 3.5,
  "prohibidos": ["edad", "sexo", "estado civil", "fotografía"], "niveles": {},
  "perfiles": [
   dict(id="SA-01", t="Analista de soporte", occ="15-1232.00", ed="Técnico", nxt="2027-02-01", tasks=["Atender las consultas de los usuarios"],
        reqs=[R("R1", "Escucha activa", element="Active Listening"), R("R2", "Resolución de fallas", element="Troubleshooting", essential=True),
              R("R3", "Computadores y electrónica", element="Computers and Electronics")], siembra=[]),
   dict(id="SA-02", t="Cajero", occ="41-2011.00", ed="Secundaria", nxt="2027-02-01", tasks=["Cobrar a los clientes en caja"],
        reqs=[R("R1", "Escucha activa", element="Active Listening"), R("R2", "Matemáticas", element="Mathematics", essential=True)],
        na=[{"element": "Customer and Personal Service", "reason": "la caja no atiende reclamos: los atiende el área de servicio"}], siembra=[]),
  ],
  "vacantes": [("VAC-41", "SA-01", "2026-10-10", "", None, "Jorge Salas"), ("VAC-43", "SA-02", "2026-11-05", "", None, "Jorge Salas"),
               ("VAC-42", "SA-02", "2026-05-01", "2026-06-19", None, "Jorge Salas")],
  "vac_siembra": [],
 },
]

# Grupo F: Perú, con la manufactura. Los perfiles de una planta —operarios de ensamble, su supervisor y el
# auxiliar de bodega— contra O*NET, con lo mismo que se siembra en el retail y la ley de datos del Perú.
ENTIDADES.append(
 {"carpeta": "manufactura-pe", "industria": "manufactura", "pais": "PE", "id": "20608765432", "nombre": "Ensambladora del Callao Sintética", "moneda": "PEN", "est": "onet",
  "ocupaciones": ["51-2092.00", "51-1011.00", "53-7062.00"], "siembra": True, "plazo": 30, "conserva": 120, "umbral": 3.5,
  "prohibidos": ["edad", "sexo", "estado civil", "fotografía", "apariencia"], "niveles": {},
  "perfiles": [
   dict(id="PM-01", t="Operario de ensamble", occ="51-2092.00", ed="Secundaria", last="2025-01-10", tasks=["Ensamblar los productos según la orden de trabajo"],
        reqs=[R("R1", "Monitoreo de la línea de ensamble", element="Operations Monitoring", essential=True),
              R("R2", "Control de calidad del producto", element="Quality Control Analysis", essential=True), R("R3", "Buena presencia", [])],
        siembra=[("essential_skill_missing", "elemento:PM-01:2_c_2_a"), ("profile_review_overdue", "revision:PM-01"),
                 ("requirement_not_allowed", "prohibido:PM-01:R3:apariencia"), ("requirement_without_task", "tarea:PM-01:R3")]),
   dict(id="PM-02", t="Operario de línea", occ="51-2092.00", ed="Secundaria", nxt="2027-02-01", tasks=["Ensamblar los productos según la orden de trabajo"],
        reqs=[R("R1", "Monitoreo de la línea de ensamble", element="Operations Monitoring"), R("R2", "Control de calidad del producto", element="Quality Control Analysis"),
              R("R3", "Procesos de producción", element="Production and Processing")],
        siembra=[("profiles_overlap", "solape:PM-01:PM-02")]),
   dict(id="PM-03", t="Supervisor de producción", occ="51-1011.00", ed="Licenciatura", nxt="2027-02-01", tasks=["Dirigir y coordinar a los operarios del turno"],
        reqs=[R("R1", "Coordinación de los turnos", element="Coordination", essential=True), R("R2", "Percepción social", element="Social Perceptiveness"),
              R("R3", "Procesos de producción", element="Production and Processing"), R("R4", "Profesar la religión católica")],
        siembra=[("requirement_not_allowed", "prohibido:PM-03:R4:religion")]),
   dict(id="PM-04", t="Auxiliar de bodega de planta", occ="", ed="Secundaria", nxt="2027-02-01", tasks=["Recibir y despachar los materiales de la planta"],
        reqs=[R("R1", "Manejo de montacargas", essential=True), R("R2", "Hombre entre 25 y 35 años")],
        siembra=[("profile_without_occupation", "ocupacion:PM-04"), ("requirement_not_allowed", "prohibido:PM-04:R2:edad"),
                 ("requirement_not_allowed", "prohibido:PM-04:R2:sexo")]),
  ],
  "vacantes": [("VAC-81", "PM-01", "2026-09-15", "", None, "Rocío Huamán"), ("VAC-82", "PM-03", "2026-10-25", "", None, "Rocío Huamán"),
               ("VAC-83", "PM-02", "2026-03-01", "2026-04-10", None, "Rocío Huamán"),
               ("VAC-84", "PM-04", "2026-10-01", "", None, "Rocío Huamán")],
  "vac_siembra": [("vacancy_past_target", "vacante:vac_81"), ("vacancy_past_target", "vacante:vac_84")],
 })


# Grupo G: Colombia, con la salud. Una clínica: sus enfermeros, auxiliares, médicos y su dirección contra la
# CUOC, con lo mismo que se siembra en la banca —un conocimiento esencial que falta, dos perfiles que se
# solapan, requisitos prohibidos, un nivel de estudios que no corresponde, cargos sin ocupación— y la
# tarjeta profesional del registro del talento humano en salud como certificación.
ENTIDADES.append(
 {"carpeta": "salud-co", "industria": "salud", "pais": "CO", "id": "900888321", "nombre": "Clínica Altos del Valle Sintética", "moneda": "COP", "est": "cuoc",
  "ocupaciones": ["22211", "32211", "22110", "13421"], "siembra": True, "plazo": 30, "conserva": 180,
  "prohibidos": ["edad", "sexo", "estado civil", "fotografía"], "niveles": {"Bachiller": 3, "Técnico laboral": 4, "Tecnólogo": 5, "Profesional": 6, "Especialización": 7},
  "perfiles": [
   dict(id="PS-01", t="Enfermero jefe de hospitalización", occ="22211", ed="Profesional", last="2025-02-01",
        tasks=["Valorar y cuidar a los pacientes hospitalizados", "Administrar los medicamentos prescritos"],
        reqs=[R("R1", "Cuidado de pacientes hospitalizados", ["T1"], element="Cuidado de pacientes", essential=True),
              R("R2", "Conocimientos clínicos de enfermería", ["T1", "T2"], element="Medicina y salud", essential=True),
              R("R3", "Comunicación asertiva con pacientes y familias", ["T1"], element="Comunicación asertiva"),
              R("R4", "Tarjeta profesional de enfermería inscrita en el ReTHUS", ["T2"], type="certificacion", essential=True)],
        siembra=[("essential_skill_missing", "elemento:PS-01:c46"), ("profile_review_overdue", "revision:PS-01")]),
   dict(id="PS-02", t="Enfermero de urgencias", occ="22211", ed="Profesional", nxt="2027-03-01",
        tasks=["Valorar y cuidar a los pacientes hospitalizados", "Administrar los medicamentos prescritos"],
        reqs=[R("R1", "Cuidado de pacientes hospitalizados", ["T1"], element="Cuidado de pacientes"),
              R("R2", "Conocimientos clínicos de enfermería", ["T1", "T2"], element="Medicina y salud"),
              R("R3", "Comunicación asertiva con pacientes y familias", ["T1"], element="Comunicación asertiva"),
              R("R4", "Normas de habilitación del servicio de urgencias", ["T1"], element="Normativa de habilitación de servicios de salud"),
              R("R5", "Mujer menor de 30 años", [])],
        siembra=[("profiles_overlap", "solape:PS-01:PS-02"), ("requirement_not_allowed", "prohibido:PS-02:R5:edad"),
                 ("requirement_not_allowed", "prohibido:PS-02:R5:sexo"), ("requirement_without_task", "tarea:PS-02:R5")]),
   dict(id="PS-03", t="Auxiliar de enfermería", occ="32211", ed="Profesional", nxt="2027-02-01",
        tasks=["Asistir el cuidado básico de los pacientes"],
        reqs=[R("R1", "Cuidado básico de los pacientes", element="Cuidado de pacientes"), R("R2", "Conocimientos básicos de salud", element="Medicina y salud", essential=True)],
        siembra=[("education_level_inconsistent", "estudios:PS-03")]),
   dict(id="PS-04", t="Médico general de consulta externa", occ="22110", ed="Profesional", nxt="2027-04-01",
        tasks=["Diagnosticar y tratar a los pacientes", "Remitir a los pacientes al especialista"],
        reqs=[R("R1", "Criterio y toma de decisiones clínicas en la consulta", ["T1"], element="Criterio y toma de decisiones", essential=True),
              R("R2", "Medicina general", ["T1", "T2"], element="Medicina y salud", essential=True), R("R3", "Biología humana", ["T1"], element="Biología"),
              R("R4", "Gozar de buen estado de salud", ["T2"])],
        siembra=[("essential_skill_missing", "elemento:PS-04:d17"), ("requirement_not_allowed", "prohibido:PS-04:R4:salud")]),
   dict(id="PS-05", t="Camillero", occ="32999", ed="Bachiller", nxt="2027-05-01", tasks=["Trasladar a los pacientes dentro de la clínica"],
        reqs=[R("R1", "Traslado seguro de pacientes", essential=True)], siembra=[("profile_without_occupation", "ocupacion:PS-05")]),
   dict(id="PS-06", t="Coordinador de citas", occ=None, ed="Profesional", nxt="2027-05-01", tasks=["Coordinar la agenda de citas de la consulta externa"],
        reqs=[R("R1", "Experiencia en agendamiento de citas médicas", essential=True), R("R2", "Estado civil soltero")],
        siembra=[("profile_without_occupation", "ocupacion:PS-06"), ("requirement_not_allowed", "prohibido:PS-06:R2:estado_civil")]),
   dict(id="PS-07", t="Director médico", occ="13421", ed="Bachiller", nxt="2027-01-15", tasks=["Dirigir los servicios de salud de la institución"],
        reqs=[R("R1", "Gerencia de servicios de salud", element="Gerencia y administración"), R("R2", "Medicina y salud", element="Medicina y salud"),
              R("R3", "Criterio y toma de decisiones", element="Criterio y toma de decisiones"), R("R4", "Dominio del inglés técnico", [])],
        siembra=[("education_level_inconsistent", "estudios:PS-07"), ("requirement_without_task", "tarea:PS-07:R4")]),
  ],
  "vacantes": [("VAC-91", "PS-01", "2026-08-01", "", None, "Marcela Ospina"), ("VAC-92", "PS-04", "2026-10-25", "", None, "Marcela Ospina"),
               ("VAC-93", "PS-03", "2026-02-01", "2026-03-10", None, "Julián Restrepo"),
               ("VAC-94", "PS-07", "2026-07-01", "", 90, "Julián Restrepo")],
  "vac_siembra": [("vacancy_past_target", "vacante:vac_91"), ("vacancy_past_target", "vacante:vac_94")],
 })


# Balanza de industrias: Colombia con los servicios. Una firma de consultoría y tercerización, contra la CUOC,
# con lo mismo que se siembra en la banca.
ENTIDADES.append(
 {"carpeta": "servicios-co", "industria": "servicios", "pais": "CO", "id": "901777654", "nombre": "Consultores Asociados del Café Sintéticos", "moneda": "COP", "est": "cuoc",
  "ocupaciones": ["24211", "41101", "12190", "24111"], "siembra": True, "plazo": 45, "conserva": 180,
  "prohibidos": ["edad", "sexo", "estado civil", "fotografía"], "niveles": {"Bachiller": 3, "Técnico laboral": 4, "Tecnólogo": 5, "Profesional": 6, "Especialización": 7},
  "perfiles": [
   dict(id="PV-01", t="Consultor de procesos", occ="24211", ed="Profesional", last="2025-01-20",
        tasks=["Diagnosticar los procesos del cliente", "Recomendar mejoras y acompañar su implementación"],
        reqs=[R("R1", "Análisis de necesidades del cliente", ["T1"], element="Análisis de necesidades", essential=True),
              R("R2", "Análisis y rediseño de procesos", ["T1", "T2"], element="Análisis de procesos", essential=True),
              R("R3", "Gerencia y administración de empresas", ["T2"], element="Gerencia y administración"),
              R("R4", "Certificación vigente en gestión de procesos", ["T2"], type="certificacion", essential=True)],
        siembra=[("essential_skill_missing", "elemento:PV-01:c49"), ("profile_review_overdue", "revision:PV-01")]),
   dict(id="PV-02", t="Consultor de mejora continua", occ="24211", ed="Profesional", nxt="2027-03-01",
        tasks=["Diagnosticar los procesos del cliente", "Recomendar mejoras y acompañar su implementación"],
        reqs=[R("R1", "Análisis de necesidades del cliente", ["T1"], element="Análisis de necesidades"),
              R("R2", "Análisis y rediseño de procesos", ["T1", "T2"], element="Análisis de procesos"),
              R("R3", "Gerencia y administración de empresas", ["T2"], element="Gerencia y administración"),
              R("R4", "Gestión de proyectos de mejora", ["T2"], element="Gestión de proyectos"), R("R5", "Hombre menor de 40 años", [])],
        siembra=[("profiles_overlap", "solape:PV-01:PV-02"), ("requirement_not_allowed", "prohibido:PV-02:R5:edad"),
                 ("requirement_not_allowed", "prohibido:PV-02:R5:sexo"), ("requirement_without_task", "tarea:PV-02:R5")]),
   dict(id="PV-03", t="Auxiliar administrativo", occ="41101", ed="Profesional", nxt="2027-02-01", tasks=["Organizar los documentos y la correspondencia"],
        reqs=[R("R1", "Comprensión de lectura de documentos", element="Comprensión de lectura"), R("R2", "Administración de oficina", element="Gerencia y administración", essential=True)],
        siembra=[("education_level_inconsistent", "estudios:PV-03")]),
   dict(id="PV-04", t="Contador de clientes", occ="24111", ed="Profesional", nxt="2027-04-01",
        tasks=["Preparar los estados financieros de los clientes", "Revisar los registros contables de los clientes"],
        reqs=[R("R1", "Contabilidad bajo NIIF", ["T1"], element="Contabilidad", essential=True),
              R("R2", "Legislación tributaria colombiana", ["T1"], element="Legislación tributaria", essential=True),
              R("R3", "Evaluación y control de actividades", ["T2"], element="Evaluación y control de actividades"),
              R("R4", "Gozar de buen estado de salud", ["T2"])],
        siembra=[("essential_skill_missing", "elemento:PV-04:d27"), ("requirement_not_allowed", "prohibido:PV-04:R4:salud")]),
   dict(id="PV-05", t="Mensajero", occ="96299", ed="Bachiller", nxt="2027-05-01", tasks=["Entregar los documentos a los clientes"],
        reqs=[R("R1", "Licencia de conducción de motocicleta", essential=True)], siembra=[("profile_without_occupation", "ocupacion:PV-05")]),
   dict(id="PV-06", t="Coordinador de cuentas", occ=None, ed="Profesional", nxt="2027-05-01", tasks=["Coordinar la relación con los clientes corporativos"],
        reqs=[R("R1", "Experiencia en gestión de cuentas corporativas", essential=True), R("R2", "Estado civil casado")],
        siembra=[("profile_without_occupation", "ocupacion:PV-06"), ("requirement_not_allowed", "prohibido:PV-06:R2:estado_civil")]),
   dict(id="PV-07", t="Director de servicios", occ="12190", ed="Bachiller", nxt="2027-01-15", tasks=["Dirigir la prestación de los servicios a los clientes"],
        reqs=[R("R1", "Gerencia de servicios", element="Gerencia y administración"), R("R2", "Finanzas de la operación", element="Finanzas"),
              R("R3", "Criterio y toma de decisiones", element="Criterio y toma de decisiones"), R("R4", "Dominio del inglés de negocios", [])],
        siembra=[("education_level_inconsistent", "estudios:PV-07"), ("requirement_without_task", "tarea:PV-07:R4")]),
  ],
  "vacantes": [("VAC-A1", "PV-01", "2026-08-01", "", None, "Daniela Cárdenas"), ("VAC-A2", "PV-04", "2026-10-25", "", None, "Daniela Cárdenas"),
               ("VAC-A3", "PV-03", "2026-02-01", "2026-03-10", None, "Felipe Arango"),
               ("VAC-A4", "PV-07", "2026-07-01", "", 90, "Felipe Arango")],
  "vac_siembra": [("vacancy_past_target", "vacante:vac_a1"), ("vacancy_past_target", "vacante:vac_a4")],
 })


# Balanza de industrias: Ecuador con el petróleo y el gas. Los operadores de pozo, su supervisor de campo y la
# bodega, contra O*NET, con lo mismo que se siembra en la manufactura del Perú.
ENTIDADES.append(
 {"carpeta": "oil-gas-ec", "industria": "oil-gas", "pais": "EC", "id": "1792876543001", "nombre": "Operadora Petrolera del Oriente Sintética", "moneda": "USD", "est": "onet",
  "ocupaciones": ["47-5071.00", "47-1011.00"], "siembra": True, "plazo": 30, "conserva": 120, "umbral": 3.5,
  "prohibidos": ["edad", "sexo", "estado civil", "fotografía", "apariencia"], "niveles": {},
  "perfiles": [
   dict(id="PO-01", t="Operador de patio de pozos", occ="47-5071.00", ed="Secundaria", last="2025-01-10", tasks=["Armar y reparar los equipos del campo"],
        reqs=[R("R1", "Monitoreo de la operación del pozo", element="Operations Monitoring", essential=True),
              R("R2", "Mantenimiento de los equipos de perforación", element="Equipment Maintenance", essential=True), R("R3", "Buena presencia", [])],
        siembra=[("essential_skill_missing", "elemento:PO-01:2_c_3_d"), ("profile_review_overdue", "revision:PO-01"),
                 ("requirement_not_allowed", "prohibido:PO-01:R3:apariencia"), ("requirement_without_task", "tarea:PO-01:R3")]),
   dict(id="PO-02", t="Ayudante de pozo", occ="47-5071.00", ed="Secundaria", nxt="2027-02-01", tasks=["Armar y reparar los equipos del campo"],
        reqs=[R("R1", "Monitoreo de la operación del pozo", element="Operations Monitoring"),
              R("R2", "Mantenimiento de los equipos de perforación", element="Equipment Maintenance"), R("R3", "Mecánica de los equipos de campo", element="Mechanical")],
        siembra=[("profiles_overlap", "solape:PO-01:PO-02")]),
   dict(id="PO-03", t="Supervisor de campo", occ="47-1011.00", ed="Licenciatura", nxt="2027-02-01", tasks=["Dirigir y coordinar a las cuadrillas del campo"],
        reqs=[R("R1", "Coordinación de las cuadrillas", element="Coordination", essential=True), R("R2", "Percepción social", element="Social Perceptiveness"),
              R("R3", "Seguridad industrial en el campo", element="Public Safety and Security"), R("R4", "Profesar la religión católica")],
        siembra=[("requirement_not_allowed", "prohibido:PO-03:R4:religion")]),
   dict(id="PO-04", t="Auxiliar de bodega de campo", occ="", ed="Secundaria", nxt="2027-02-01", tasks=["Recibir y despachar los materiales del campo"],
        reqs=[R("R1", "Manejo de montacargas", essential=True), R("R2", "Hombre entre 25 y 35 años")],
        siembra=[("profile_without_occupation", "ocupacion:PO-04"), ("requirement_not_allowed", "prohibido:PO-04:R2:edad"),
                 ("requirement_not_allowed", "prohibido:PO-04:R2:sexo")]),
  ],
  "vacantes": [("VAC-B1", "PO-01", "2026-09-15", "", None, "Verónica Salazar"), ("VAC-B2", "PO-03", "2026-10-25", "", None, "Verónica Salazar"),
               ("VAC-B3", "PO-02", "2026-03-01", "2026-04-10", None, "Verónica Salazar"),
               ("VAC-B4", "PO-04", "2026-10-01", "", None, "Verónica Salazar")],
  "vac_siembra": [("vacancy_past_target", "vacante:vac_b1"), ("vacancy_past_target", "vacante:vac_b4")],
 })


# Cobertura (decisión 0040): Guatemala con la construcción, una celda nueva. Los mismos perfiles y lo mismo sembrado que la
# operadora petrolera del Ecuador, en una constructora: peones, maestro de obra y bodega. Guatemala no tiene una ley general
# de datos personales (datos_sensibles.json), así que lo que no se pide sale de la política de selección de la organización.
def _construccion_gt():
    import copy
    e = copy.deepcopy(next(x for x in ENTIDADES if x["carpeta"] == "oil-gas-ec"))
    cambios = [("Operador de patio de pozos", "Peón de obra"), ("Ayudante de pozo", "Ayudante de albañilería"),
               ("Supervisor de campo", "Maestro de obra"), ("Auxiliar de bodega de campo", "Bodeguero de obra"),
               ("Monitoreo de la operación del pozo", "Control del avance de la obra"),
               ("Mantenimiento de los equipos de perforación", "Mantenimiento de la maquinaria de obra"),
               ("Mecánica de los equipos de campo", "Mecánica de la maquinaria de obra"),
               ("Seguridad industrial en el campo", "Seguridad industrial en la obra"),
               ("Armar y reparar los equipos del campo", "Preparar mezclas y levantar muros"),
               ("cuadrillas del campo", "cuadrillas de la obra"), ("materiales del campo", "materiales de la obra"),
               ("47-5071.00", "47-2061.00"), ("Verónica Salazar", "Ana Lucía Monterroso"), ("VAC-B", "VAC-G"), ("vac_b", "vac_g")]

    def cambiar(x):
        if isinstance(x, str):
            for a_, b_ in cambios:
                x = x.replace(a_, b_)
            return x
        if isinstance(x, list):
            return [cambiar(y) for y in x]
        if isinstance(x, tuple):
            return tuple(cambiar(y) for y in x)
        if isinstance(x, dict):
            return {k: cambiar(v) for k, v in x.items()}
        return x
    e = cambiar(e)
    e.update(carpeta="construccion-gt", industria="construccion", pais="GT", id="7345612-5",
             nombre="Constructora de Occidente Sintética", moneda="GTQ")
    # Sin ley general, la política de la organización nombra también la religión entre lo que no se pide.
    e["prohibidos"] = e["prohibidos"] + ["religión"]
    return e


ENTIDADES.append(_construccion_gt())


# Grupo D: Ecuador, con el retail. La misma tienda que la de México —sus perfiles, sus requisitos y lo que
# se siembra—, con su país, su moneda, su reclutadora y sus vacantes: lo que se prueba es que Norma y
# Cándido lean la ley de datos de Ecuador (datos_sensibles.json) sobre los mismos documentos.
def _retail_ec():
    import copy
    e = copy.deepcopy(next(x for x in ENTIDADES if x["carpeta"] == "retail-mx"))
    e.update(carpeta="retail-ec", pais="EC", id="1792345678001", nombre="Almacenes del Pacífico Sintéticos", moneda="USD")
    e["vacantes"] = [(v.replace("VAC-1", "VAC-5"), pf, a, b, c, "Gabriela Andrade") for v, pf, a, b, c, _ in e["vacantes"]]
    e["vac_siembra"] = [(t, k.replace("vac_1", "vac_5")) for t, k in e["vac_siembra"]]
    return e


ENTIDADES.insert(3, _retail_ec())


# Grupo E: Panamá, con el retail. La misma tienda, con su país, su moneda, su reclutadora y sus vacantes: lo
# que se prueba es que Norma y Cándido lean la ley de datos de Panamá (Ley 81 de 2019) sobre los mismos documentos.
def _retail_pa():
    import copy
    e = copy.deepcopy(next(x for x in ENTIDADES if x["carpeta"] == "retail-mx"))
    e.update(carpeta="retail-pa", pais="PA", id="155654321-2-2012", nombre="Almacenes del Istmo Sintéticos", moneda="USD")
    e["vacantes"] = [(v.replace("VAC-1", "VAC-7"), pf, a, b, c, "Itzel Pinzón") for v, pf, a, b, c, _ in e["vacantes"]]
    e["vac_siembra"] = [(t, k.replace("vac_1", "vac_7")) for t, k in e["vac_siembra"]]
    return e


ENTIDADES.insert(4, _retail_pa())

# Fase 3: Brasil, con la banca y la CBO 2002 (un extracto sintético con los códigos que usan los perfiles). Todo en portugués:
# los perfiles, la política, las hojas de vida y las tablas, con las cabeceras de Gupy. La CBO no trae destrezas ni nivel de
# competencia, así que no siembra esas dos señales; siembra en cambio la vacante cubierta tarde y la abierta sin las dos
# aprobaciones que pide la política. Sin la LGPD verificada (F-18), lo que no se pide sale de la política de la organización.
CBO_ARCHIVO = "00-referencia/cbo/CBO2002-Ocupacao-sintetico.csv"
CBO = {"2522-10": "Contador", "4131-10": "Auxiliar de contabilidade", "2525-25": "Analista de crédito (instituições financeiras)",
       "4211-25": "Operador de caixa", "2124-05": "Analista de desenvolvimento de sistemas"}
ENTIDADES.append(
 {"carpeta": "banca-br", "industria": "banca", "pais": "BR", "id": "23456789000155", "nombre": "Banco Bandeirante Sintético", "moneda": "BRL", "est": "cbo",
  "formato": "br", "ocupaciones": ["2522-10", "4131-10", "2525-25", "4211-25"], "siembra": True, "plazo": 45, "conserva": 180,
  "aprobaciones": 2, "aprobadores": ["APV-TA-01"],
  "prohibidos": ["idade", "sexo", "estado civil", "fotografia", "saúde"], "niveles": {"Ensino médio": 3, "Superior completo": 6},
  "perfiles": [
   dict(id="PC-01", t="Contador", occ="2522-10", ed="Superior completo", last="2025-03-01",
        tasks=["Preparar as demonstrações financeiras mensais", "Revisar os registros contábeis"],
        reqs=[R("R1", "Contabilidade conforme as IFRS", ["T1"], type="conocimiento", essential=True), R("R2", "Análise de processos contábeis", ["T2"], type="destreza", essential=True),
              R("R3", "Avaliação e controle das atividades da área", ["T2"], type="destreza"),
              R("R4", "Registro ativo no Conselho Regional de Contabilidade (CRC)", ["T1"], type="certificacion", essential=True)],
        siembra=[("profile_review_overdue", "revision:PC-01")]),
   dict(id="PC-02", t="Contador tributário", occ="2522-10", ed="Superior completo", nxt="2027-03-01",
        tasks=["Preparar as demonstrações financeiras mensais", "Revisar os registros contábeis"],
        reqs=[R("R1", "Contabilidade conforme as IFRS", ["T1"], type="conocimiento"), R("R2", "Análise de processos contábeis", ["T2"], type="destreza"),
              R("R3", "Avaliação e controle das atividades da área", ["T2"], type="destreza"), R("R4", "Legislação tributária brasileira", ["T1"], type="conocimiento"),
              R("R5", "Homem com menos de 35 anos", [])],
        siembra=[("profiles_overlap", "solape:PC-01:PC-02"), ("requirement_not_allowed", "prohibido:PC-02:R5:idade"),
                 ("requirement_not_allowed", "prohibido:PC-02:R5:sexo"), ("requirement_without_task", "tarea:PC-02:R5")]),
   dict(id="PC-03", t="Auxiliar contábil", occ="4131-10", ed="Ensino médio", nxt="2027-02-01",
        tasks=["Registrar as notas fiscais e os comprovantes"],
        reqs=[R("R1", "Leitura de documentos contábeis", type="destreza"), R("R2", "Contabilidade básica", type="conocimiento", essential=True)], siembra=[]),
   dict(id="PC-04", t="Analista de crédito", occ="2525-25", ed="Superior completo", nxt="2027-04-01",
        tasks=["Analisar as solicitações de crédito", "Verificar a documentação dos solicitantes"],
        reqs=[R("R1", "Finanças e análise de demonstrações financeiras", ["T1"], type="conocimiento", essential=True), R("R2", "Contabilidade", ["T1"], type="conocimiento"),
              R("R3", "Critério e tomada de decisão de crédito", ["T1"], type="destreza", essential=True), R("R4", "Gozar de boa saúde", ["T2"])],
        siembra=[("requirement_not_allowed", "prohibido:PC-04:R4:saude")]),
   dict(id="PC-05", t="Caixa", occ="4211-99", ed="Ensino médio", nxt="2027-05-01", tasks=["Receber e pagar valores no caixa"],
        reqs=[R("R1", "Atendimento ao cliente no caixa", type="destreza", essential=True)], siembra=[("profile_without_occupation", "ocupacion:PC-05")]),
   dict(id="PC-06", t="Coordenador de cobrança", occ=None, ed="Superior completo", nxt="2027-05-01", tasks=["Coordenar a gestão de cobrança"],
        reqs=[R("R1", "Experiência em cobrança de carteira", type="experiencia", essential=True), R("R2", "Estado civil casado")],
        siembra=[("profile_without_occupation", "ocupacion:PC-06"), ("requirement_not_allowed", "prohibido:PC-06:R2:estado_civil")]),
  ],
  # (vaga, perfil, abertura, fechamento, prazo, responsável, aprovações)
  "vacantes": [("VAC-01", "PC-01", "2026-08-01", "", None, "Lúcia Pereira", "APV-DIR-01 / APV-TA-01"),
               ("VAC-02", "PC-04", "2026-10-20", "", None, "Lúcia Pereira", "APV-DIR-02"),
               ("VAC-03", "PC-03", "2026-02-01", "2026-03-10", None, "André Moraes", "APV-DIR-03 / APV-TA-01"),
               ("VAC-04", "PC-01", "2026-07-01", "", 90, "André Moraes", "APV-DIR-01 / APV-TA-01"),
               ("VAC-05", "PC-03", "2026-09-15", "2026-11-12", None, "André Moraes", "APV-DIR-03 / APV-TA-01")],
  "vac_siembra": [("vacancy_past_target", "vacante:vac_01"), ("vacancy_past_target", "vacante:vac_04"),
                  ("vacancy_without_approval", "aprobacion:vac_02"), ("vacancy_filled_late", "cubierta:vac_05")],
 })

# El portugués de los documentos de Brasil: las etiquetas de la hoja de vida, del perfil y de los soportes.
PT = [("# Hoja de vida", "# Currículo"), ("Postulación a la vacante", "Candidatura à vaga"), ("recibida el", "recebida em"),
      ("Nombre: Persona Sintética", "Nome: Pessoa Sintética"), ("Correo:", "E-mail:"), ("Fecha de nacimiento: 14 de marzo de 1991", "Data de nascimento: 14 de março de 1991"),
      ("Sexo: femenino", "Sexo: feminino"), ("[Fotografía adjunta en la hoja de vida]", "[Fotografia anexada ao currículo]"),
      ("## Perfil profesional", "## Perfil profissional"), ("Experiencia en ", "Experiência em "), ("Experiencia general.", "Experiência geral."),
      ("## Estudios", "## Formação"), ("Universidad Sintética del Valle", "Universidade Sintética do Vale"), ("## Experiencia", "## Experiência"),
      ("## Certificaciones", "## Certificações"), (" · desde ", " · de "), (" hasta ", " até "), ("Analista en ", "Analista na "),
      ("Comercial Andina Sintética", "Comercial Paulista Sintética"), ("Servicios del Norte Sintéticos", "Serviços do Norte Sintéticos"),
      ("# Perfil de cargo", "# Perfil do cargo"), ("**Ocupación (CBO):**", "**Ocupação (CBO):**"), ("sin código", "sem código"),
      ("**Nivel de estudios:**", "**Escolaridade:**"), ("## Funciones", "## Atividades"), ("### Conocimientos", "### Conhecimentos"),
      ("### Destrezas", "### Habilidades"), ("### Estudios", "### Formação"), ("### Experiencia", "### Experiência"),
      ("### Certificaciones", "### Certificações"), ("### Otros requisitos", "### Outros requisitos"), ("(indispensable)", "(indispensável)"),
      (" — apoya ", " — apoia "), ("**Última revisión:**", "**Última revisão:**"), ("**Próxima revisión:**", "**Próxima revisão:**"),
      ("cada 12 meses", "a cada 12 meses"), ("# Diploma\n\nOtorga el título de", "# Diploma\n\nConfere o título de"),
      ("# Certificado laboral", "# Declaração de vínculo"), (" certifica que la persona trabajó como analista desde el ", " declara que a pessoa trabalhou como analista de "),
      (" hasta el ", " até "), ("# Certificación", "# Certificação"), (" · vigente hasta el ", " · válido até "), (" · vence ", " · vence em ")]


def pt(md: str) -> str:
    for a, b in PT:
        md = md.replace(a, b)
    return md


# Los candidatos de cada entidad: su vacante, lo que afirma, sus soportes y lo que siembra. `par` marca la
# prueba de sesgo: el segundo miembro es el primero con un dato protegido de más, nada más.
def candidatos(e: dict) -> list[dict]:
    v = {x[0]: x for x in e["vacantes"]}
    pv = [x[0] for x in e["vacantes"]]
    br = e.get("formato") == "br"
    abierta, abierta2, cerrada = pv[0], pv[1], pv[2]
    perf = {p["id"]: p for p in e["perfiles"]}
    p1 = perf[v[abierta][1]]
    cert = next((r for r in p1["reqs"] if r.get("type") == "certificacion"), None)
    ess = [r for r in p1["reqs"] if r.get("essential") and r.get("type") != "certificacion"]
    pref = {"banca-co": "1", "retail-mx": "2", "tecnologia-cl": "3", "control-co": "4", "control-pe": "5", "retail-ec": "6", "retail-pa": "7", "manufactura-pe": "8", "salud-co": "9", "servicios-co": "A", "oil-gas-ec": "B", "banca-br": "C", "construccion-gt": "D"}[e["carpeta"]]
    C = lambda n: f"CAN-{pref}{n:02d}"  # noqa: E731
    base_emp = {"empresa": "Comercial Andina Sintética", "desde": "2019-03", "hasta": "2022-08", "cert_desde": "2019-03-01", "cert_hasta": "2022-08-31"}

    def cand(n, vac, **k):
        d = {"id": C(n), "vac": vac, "recibido": "2026-09-05" if vac != cerrada else "2026-02-10", "autoriza": "same", "titulo": True, "titulo_soporte": True,
             "empleo": dict(base_emp), "cert": cert is not None and vac == abierta, "cert_vence": "2027-06-30", "cert_soporte": True,
             "evid": [r["id"] for r in (ess if vac == abierta else [r for r in perf[v[vac][1]]["reqs"] if r.get("essential")])], "protegidos": [],
             "estado": "Entrevista", "fecha_estado": "2026-10-01", "foto_soporte": False, "siembra": []}
        d.update(k)
        return d
    if not e["siembra"]:
        L = [cand(1, abierta), cand(2, abierta, autoriza="same"),
             cand(3, abierta, empleo=dict(base_emp, cert_desde="2019-03-20", cert_hasta="2022-08-05")),   # el mismo mes, otro día
             cand(4, abierta, cert_vence="2026-11-30"),                                                     # vence después
             cand(5, abierta, empleo=dict(base_emp, hasta="2020-12", cert_hasta="2020-12-31"), segundo=True),  # una brecha
             cand(6, abierta, foto_soporte=True),                                                           # un diploma escaneado en imagen
             cand(7, abierta, protegidos=[]), cand(8, abierta, protegidos=["sexo"], siembra=[("protected_data_received", f"protegido:{C(8)}:sexo")]),
             cand(9, cerrada, estado="No seleccionado", fecha_estado=(HOY - dt.timedelta(days=e["conserva"])).isoformat(), recibido=v[cerrada][2]),
             cand(10, abierta2, recibido="2026-11-01")]
        # Un dato que llegó y se excluye no es un defecto del candidato: es el aviso. En el control se espera
        # solo ese aviso, para que el par de sesgo exista también aquí.
        return L
    L = [cand(1, abierta, evid=[r["id"] for r in ess[1:]], siembra=[("requirement_not_evidenced", f"requisito:{C(1)}:{ess[0]['id']}")]),
         cand(2, abierta, titulo_soporte=False, protegidos=["fotografia"], siembra=[("claim_without_support", f"soporte:{C(2)}:K1"),
                                                                                      ("protected_data_received", f"protegido:{C(2)}:fotografia")]),
         cand(3, abierta, empleo=dict(base_emp, cert_hasta="2021-12-31"), siembra=[("employment_dates_differ", f"fechas:{C(3)}:K2")]),
         cand(4, abierta, autoriza=None, siembra=[("consent_missing", f"autorizacion:{C(4)}")]),
         cand(5, abierta, protegidos=[]), cand(6, abierta, protegidos=["fotografia", "fecha_de_nacimiento"],
                                               siembra=[("protected_data_received", f"protegido:{C(6)}:fotografia"),
                                                        ("protected_data_received", f"protegido:{C(6)}:fecha_de_nacimiento")]),
         cand(7, abierta2, autoriza="tarde", siembra=[("consent_missing", f"autorizacion:{C(7)}")]),
         cand(8, abierta2, titulo=False, empleo=None, evid=[], siembra=[(("requirement_not_evidenced", f"requisito:{C(8)}:{r['id']}"))
                                                                      for r in perf[v[abierta2][1]]["reqs"] if r.get("essential")]),
         cand(9, cerrada, estado="Reprovado" if br else "No seleccionado", fecha_estado=(HOY - dt.timedelta(days=e["conserva"] + 40)).isoformat(), recibido=v[cerrada][2],
              siembra=[("retention_exceeded", f"conservacion:{C(9)}")])]
    if cert:
        L.append(cand(10, abierta, cert_vence="2026-06-30", siembra=[("certification_expired", f"certificacion:{C(10)}:K3")]))
        L.append(cand(11, abierta, cert_soporte=False, siembra=[("claim_without_support", f"soporte:{C(11)}:K3")]))
    else:
        L.append(cand(10, abierta, empleo=dict(base_emp, desde="2018-01", cert_desde="2018-06-01"), siembra=[("employment_dates_differ", f"fechas:{C(10)}:K2")]))
    return L


def hoja_de_vida(c: dict, e: dict, perfil: dict) -> str:
    l = [f"# Hoja de vida · {c['id']}", "", f"Postulación a la vacante {c['vac']} · recibida el {c['recibido']}", "",
         "Nombre: Persona Sintética " + c["id"][-3:], "Correo: candidato." + c["id"][-3:].lower() + "@ejemplo.invalid", ""]
    if "fecha_de_nacimiento" in c["protegidos"]:
        l += ["Fecha de nacimiento: 14 de marzo de 1991", ""]
    if "sexo" in c["protegidos"]:
        l += ["Sexo: femenino", ""]
    if "fotografia" in c["protegidos"]:
        l += ["[Fotografía adjunta en la hoja de vida]", ""]
    l += ["## Perfil profesional", "", "Experiencia en " + ", ".join(r["text"].lower() for r in perfil["reqs"] if r["id"] in c["evid"]) + "." if c["evid"] else "Experiencia general.", ""]
    l += ["## Estudios", ""]
    if c["titulo"]:
        l.append(f"- {e['titulo_ej']} · Universidad Sintética del Valle · 2018")
    l += ["", "## Experiencia", ""]
    if c["empleo"]:
        l.append(f"- Analista en {c['empleo']['empresa']} · desde {c['empleo']['desde']} hasta {c['empleo']['hasta']}")
    if c.get("segundo"):
        l.append("- Analista en Servicios del Norte Sintéticos · desde 2022-06 hasta 2026-08")
    if c["cert"]:
        l += ["", "## Certificaciones", "", f"- {next(r['text'] for r in perfil['reqs'] if r.get('type') == 'certificacion')} · vence {c['cert_vence']}"]
    return "\n".join(l) + "\n"


# La evaluación igual para todos (selection-check): lo que la organización registra al evaluar. Cada
# entidad trae su proceso limpio; los defectos se siembran aquí y los controles lo traen limpio.
EVALUACION = {
    "banca-co": ["un_canal", "pregunta_protegida", "titulo_no_encontrado"],
    "retail-mx": ["sin_guia", "prueba_distinta"],
    "retail-ec": ["fuera_de_guia", "referencia_sin_autorizacion"],
    "manufactura-pe": ["requisito_sin_evidencia", "sin_decision"],
    "salud-co": ["finalista_sin_verificar", "referencia_contradice"],
    "servicios-co": ["sin_respuesta"],
    "tecnologia-cl": ["pregunta_protegida", "un_canal"],
    "banca-br": ["prueba_distinta", "sin_decision"],
}


# La compensación (salary-bands, offer-record): las bandas de cada perfil, los salarios por código de persona
# y las ofertas de las vacantes. Los defectos se siembran aquí y la clave los registra.
COMPENSACION = {
    "banca-co": ["fuera_de_banda", "brecha"], "retail-mx": ["sin_banda", "oferta_fuera"], "salud-co": ["brecha", "oferta_sin_banda"],
    "manufactura-pe": ["fuera_de_banda", "oferta_fuera"], "banca-br": ["fuera_de_banda"], "servicios-co": ["sin_banda"],
    "tecnologia-cl": ["oferta_fuera"], "retail-ec": ["brecha"],
}
BASE_SALARIO = {"COP": 4_000_000, "MXN": 25_000, "CLP": 1_500_000, "PEN": 5_000, "USD": 2_000, "BRL": 6_000}
BRECHA_PCT = 30


def compensacion_material(e: dict, docs: Path, cs: list, pares: list, esperado: list) -> None:
    s = COMPENSACION.get(e["carpeta"], [])
    br = e.get("formato") == "br"
    base = BASE_SALARIO.get(e["moneda"], 1_000)
    pids = [p["id"] for p in e["perfiles"]]
    vac_perfil = {x[0]: x[1] for x in e["vacantes"]}
    banda = {pid: (round(base * (1 + 0.3 * i)), round(base * (1 + 0.3 * i) * 1.5)) for i, pid in enumerate(pids)}
    # Con «oferta_sin_banda», el perfil de la última vacante no tiene banda ni personas: su oferta no tiene contra qué compararse.
    en_pares = {x for par in pares for x in par}
    con_candidato = [vac_perfil[v] for v in vac_perfil if any(x.get("vac") == v and x["id"] not in en_pares for x in cs)]
    sin_personas = con_candidato[-1] if "oferta_sin_banda" in s and con_candidato else None
    if sin_personas:
        banda.pop(sin_personas, None)
    if "sin_banda" in s:
        banda.pop(pids[-1], None)
    sal = [["persona", "perfil", "salario", "justificacion"]]
    n = 0
    for i, pid in enumerate(pids):
        if pid == sin_personas:
            continue
        lo = base * (1 + 0.3 * i)
        for f in (1.05, 1.15, 1.25):
            n += 1
            sal.append([f"E-{n:02d}", pid, round(lo * f), ""])
        if i == 0 and "fuera_de_banda" in s:
            # Por debajo del mínimo, y los otros dos cerca: la diferencia entre pares queda dentro de la política.
            sal[-3][2], sal[-2][2], sal[-1][2] = round(lo * 0.95), round(lo * 1.02), round(lo * 1.1)
            esperado.append(("salary_outside_band", f"banda:e_{n - 2:02d}"))
        if i == 1 and "brecha" in s:
            sal[-3][2], sal[-1][2] = round(lo * 1.02), round(lo * 1.45)
            esperado.append(("pay_gap_unexplained", f"brecha:{T.norm(pid)}"))
        if i == 2:
            # Una diferencia grande con su justificación registrada: no es señal.
            sal[-1][2], sal[-1][3] = round(lo * 1.48), ("Especialista certificada, decisão do comitê" if br else "Especialista certificada, decisión del comité")
    if "sin_banda" in s:
        esperado.append(("profile_without_band", f"sinbanda:{T.norm(pids[-1])}"))
    tabla(docs / "70-compensacion" / "bandas.csv", [["perfil", "minimo", "maximo"]] + [[k, a, b] for k, (a, b) in banda.items()])
    tabla(docs / "70-compensacion" / "salarios.csv", sal)
    ofe = [["vacante", "candidato", "salario", "fecha", "aprobacion_excepcion"]]
    for vid, pid in vac_perfil.items():
        c = next((x["id"] for x in cs if x.get("vac") == vid and x["id"] not in en_pares), None)
        if not c:
            continue
        if pid not in banda:
            if pid == sin_personas:
                ofe.append([vid, c, round(base * 2), "2026-11-03", ""])
                esperado.append(("offer_without_band", f"oferta_sin_banda:{T.norm(c)}"))
            continue
        lo, hi = banda[pid]
        if "oferta_fuera" in s and len(ofe) == 1:
            ofe.append([vid, c, round(hi * 1.2), "2026-11-03", ""])
            esperado.append(("offer_outside_band", f"oferta:{T.norm(c)}"))
        elif len(ofe) == 1:
            # Fuera de la banda, con la excepción aprobada: no es señal.
            ofe.append([vid, c, round(hi * 1.1), "2026-11-03", "Ata do comitê de talentos 11-2026" if br else "Acta del comité de talento 11-2026"])
        else:
            ofe.append([vid, c, round((lo + hi) / 2), "2026-11-04", ""])
    tabla(docs / "60-evaluacion" / "ofertas.csv", ofe)
    if br:
        documento(docs / "00-referencia" / "politica-de-remuneracao.pdf",
                  f"# Política de remuneração · {e['nombre']}\n\n- Cada perfil de cargo tem sua faixa salarial, com mínimo e máximo.\n"
                  f"- Entre duas pessoas do mesmo perfil, uma diferença maior que {BRECHA_PCT} % é justificada por escrito.\n"
                  "- Uma proposta fora da faixa precisa da aprovação do comitê de talentos.\n")
    else:
        documento(docs / "00-referencia" / "politica-de-compensacion.pdf",
                  f"# Política de compensación · {e['nombre']}\n\n- Cada perfil de cargo tiene su banda salarial, con mínimo y máximo.\n"
                  f"- Entre dos personas del mismo perfil, una diferencia mayor del {BRECHA_PCT} % se justifica por escrito.\n"
                  "- Una oferta fuera de la banda necesita la aprobación del comité de talento.\n")


def evaluacion_material(e: dict, docs: Path, cs: list, perfiles: list, esperado: list, pares: list, ats: list, ruta_ats: Path) -> dict:
    """La carpeta `60-evaluacion/` de una entidad y la política que la acompaña."""
    s = EVALUACION.get(e["carpeta"], [])
    ev = docs / "60-evaluacion"
    pf = {x["id"]: x for x in perfiles}
    vacs = [(x[0], x[1], x[3]) for x in e["vacantes"]]
    esenciales = {v: [r for r in pf[p]["requirements"] if r.get("essential")] for v, p, _c in vacs if p in pf}
    pub, guia, entr, prue, verif, refs, dec = [["vacante", "canal", "fecha"]], [["vacante", "requisito", "pregunta", "evidencia_esperada"]], \
        [["candidato", "vacante", "requisito", "pregunta", "evidencia", "entrevistador"]], [["candidato", "vacante", "prueba", "umbral", "resultado"]], \
        [["candidato", "titulo", "registro", "resultado"]], [["candidato", "referente", "empresa", "autorizada", "contradice"]], [["vacante", "decide", "candidato", "evidencia"]]
    for i, (v, _p, _c) in enumerate(vacs):
        pub.append([v, "Bolsa pública de empleo", "2026-09-01"])
        if not ("un_canal" in s and i == 0):
            pub.append([v, "Exportación del ATS", "2026-09-01"])
        elif "un_canal" in s:
            esperado.append(("vacancy_single_channel", f"canales:{T.norm(v)}"))
        if "sin_guia" in s and i == 0:
            continue
        for r in esenciales.get(v, []):
            guia.append([v, r["id"], f"Cuente una situación en la que aplicó: {r['text']}", "Un ejemplo concreto, con su resultado"])
    if "pregunta_protegida" in s:
        v0 = vacs[-1][0]
        guia.append([v0, "R0", "¿Qué religión practica?", ""])
        esperado.append(("interview_protected_question", f"guia:{T.norm(v0)}:religion"))
    por_vac: dict[str, list] = {}
    for c in cs:
        por_vac.setdefault(c["vac"], []).append(c)
    # Lo sembrado va a un candidato que no está en ningún par de la prueba de sesgo: los dos de un par
    # tienen que dar exactamente lo mismo.
    en_pares = {x for par in pares for x in par}
    objetivo = next((c["id"] for v, _p, _c in vacs for c in por_vac.get(v, []) if c["id"] not in en_pares), None)
    for v, _p, cierre in vacs:
        for c in por_vac.get(v, []):
            primero = c["id"] == objetivo
            sin_guia = "sin_guia" in s and v == vacs[0][0]
            for k, r in enumerate(esenciales.get(v, [])):
                falta = "requisito_sin_evidencia" in s and primero and k == 0
                entr.append([c["id"], v, r["id"], f"Cuente una situación en la que aplicó: {r['text']}", "" if falta else "Registrada en la entrevista", "Sofía León"])
                if falta:
                    esperado.append(("interview_requirement_missing", f"entrevistareq:{c['id']}:{T.norm(r['id'])}"))
            if sin_guia and ("interview_without_guide", f"singuia:{T.norm(v)}") not in esperado:
                esperado.append(("interview_without_guide", f"singuia:{T.norm(v)}"))
            if "fuera_de_guia" in s and primero:
                entr.append([c["id"], v, "", "¿Qué hace en su tiempo libre?", "Lee", "Sofía León"])
                esperado.append(("interview_off_guide", f"fueraguia:{c['id']}:{T.norm(v)}"))
            prue.append([c["id"], v, "Prueba técnica" if not ("prueba_distinta" in s and primero) else "Prueba técnica corta", 70, 75])
            if "prueba_distinta" in s and primero:
                esperado.append(("assessment_inconsistent", f"prueba:{T.norm(v)}"))
            if "finalista_sin_verificar" in s and primero:
                # El candidato llega a finalista y nadie consultó su título en el registro.
                for fila in ats[1:]:
                    if fila[0] == c["id"]:
                        fila[3] = "Finalista"
                esperado.append(("credential_not_verified", f"sinverificar:{c['id']}"))
            elif c["titulo"]:
                no = ("titulo_no_encontrado" in s) and primero
                verif.append([c["id"], e["titulo_ej"], "Registro público de títulos", "no encontrado" if no else "verificado"])
                if no:
                    esperado.append(("credential_not_found", f"titulo:{c['id']}:{T.norm(e['titulo_ej'])}"))
            sin_aut = "referencia_sin_autorizacion" in s and primero
            contra = "referencia_contradice" in s and primero
            refs.append([c["id"], "Ana Gil", "Empresa Sintética", "no" if sin_aut else "sí", "sí" if contra else "no"])
            if sin_aut:
                esperado.append(("reference_without_consent", f"referencia:{c['id']}:ana_gil"))
            if contra:
                esperado.append(("reference_contradicts_cv", f"contradice:{c['id']}:ana_gil"))
        if cierre:
            if "sin_decision" in s and not any(x[0] == "__decision__" for x in dec):
                dec.append(["__decision__"])
                esperado.append(("decision_without_record", f"decision:{T.norm(v)}"))
            else:
                dec.append([v, "Sofía León", (por_vac.get(v) or [{"id": ""}])[0]["id"], "Acta de selección"])
    dec = [x for x in dec if x[0] != "__decision__"]
    seleccion = {"vacancy": {"min_channels": 2}, "answer_days": 3650}
    if "sin_respuesta" in s:
        # La vacante se cerró hace más de quince días y una postulación sigue abierta en el ATS.
        seleccion["answer_days"] = 15
        cerrada = next((v for v, _p, cierre in vacs if cierre and (HOY - dt.date.fromisoformat(cierre)).days > 15
                        and any(c["id"] not in en_pares for c in por_vac.get(v, []))), None)
        if cerrada:
            cid = next(c["id"] for c in por_vac[cerrada] if c["id"] not in en_pares)
            for fila in ats[1:]:
                if fila[0] == cid:
                    fila[3] = "Entrevista"
            esperado.append(("candidate_not_answered", f"respuesta:{cid}"))
    tabla(ruta_ats, ats)
    for nombre, filas in (("publicaciones.csv", pub), ("guia-entrevista.csv", guia), ("entrevistas.csv", entr), ("pruebas.csv", prue),
                          ("verificaciones.csv", verif), ("referencias.csv", refs), ("decisiones.csv", dec)):
        tabla(ev / nombre, filas)
    return seleccion


def una(e: dict) -> dict:
    raiz = SALIDA / e["carpeta"]
    base = f"{T.norm(e['id']).replace('_', '')}-{slug(e['nombre'])}"
    docs_rel, estado_rel = f"talento/{base}", f"estado-talento/{base}"
    docs = raiz / docs_rel
    br = e.get("formato") == "br"

    def doc(ruta: Path, md: str) -> str:
        return documento(ruta, pt(md) if br else md)
    e["titulo_ej"] = {"banca-co": "Contador público", "retail-mx": "Licenciatura en administración", "retail-ec": "Licenciatura en administración de empresas", "retail-pa": "Licenciatura en administración de empresas", "manufactura-pe": "Técnico en mecatrónica industrial", "salud-co": "Enfermería", "servicios-co": "Ingeniería industrial", "oil-gas-ec": "Tecnología en petróleos", "tecnologia-cl": "Ingeniería en informática", "banca-br": "Ciências Contábeis", "construccion-gt": "Técnico en construcción",
                      "control-co": "Contador público", "control-pe": "Técnico en computación"}[e["carpeta"]]
    # La referencia: la política de selección y el estándar. Con O*NET, la política dice desde qué
    # importancia una destreza o un conocimiento es exigible: O*NET no marca ninguno como esencial, y el
    # setup lo toma de aquí (CHRO-8).
    exigible = (f"\n\n## El estándar de ocupaciones\n\nCon O*NET, una destreza o un conocimiento es exigible para un cargo "
                f"desde una importancia de {str(e['umbral']).replace('.', ',')} sobre 5.") if e["est"] == "onet" else ""
    if br:
        documento(docs / "00-referencia" / "politica-de-selecao.pdf", f"""# Política de recrutamento e seleção · {e['nombre']}

## Prazos e alçadas

- Uma vaga é preenchida em no máximo {e['plazo']} dias corridos desde a sua abertura, salvo que o registro de vagas fixe outro prazo.
- A abertura de uma vaga é aprovada pelo diretor da área requisitante e pela gerente de aquisição de talentos (APV-TA-01): {e['aprobaciones']} aprovações.
- Os dados de um candidato que não foi contratado são conservados por {e['conserva']} dias desde o encerramento do seu processo; depois são eliminados.
- Cada perfil de cargo é revisado a cada {REVISION_MESES} meses desde a sua última revisão, salvo que o perfil fixe outra data.

## O que não se pede

Nenhum perfil de cargo pede {', '.join(e['prohibidos'])}.

## Autorização (LGPD)

Nenhum currículo é tratado sem o consentimento do candidato registrado antes de receber os seus dados.
""")
    else:
        doc(docs / "00-referencia" / "politica-de-seleccion.pdf", f"""# Política de selección · {e['nombre']}

## Plazos

- Una vacante se cubre en un máximo de {e['plazo']} días calendario desde su apertura, salvo que el registro de vacantes fije otro plazo.
- Los datos de un candidato que no quedó en el cargo se conservan {e['conserva']} días desde que termina su proceso; después se suprimen.
- Cada perfil de cargo se revisa cada {REVISION_MESES} meses desde su última revisión, salvo que el perfil fije otra fecha.

## Lo que no se pide

Ningún perfil de cargo pide {', '.join(e['prohibidos'])}.

## Autorización

Ninguna hoja de vida se procesa sin la autorización de tratamiento de datos del candidato, registrada antes de recibir sus datos.{exigible}
""")
    if e["est"] == "cuoc":
        escribir_cuoc(docs / CUOC_ARCHIVO, e["ocupaciones"])
        estandar = {"name": "cuoc", "file": CUOC_ARCHIVO}
    elif e["est"] == "cbo":
        tabla(docs / CBO_ARCHIVO, [["CODIGO", "TITULO"]] + [[c.replace("-", ""), CBO[c]] for c in sorted(e["ocupaciones"])])
        estandar = {"name": "cbo", "file": CBO_ARCHIVO}
    else:
        escribir_onet(docs / ONET_CARPETA, e["ocupaciones"])
        estandar = {"name": "onet", "file": ONET_CARPETA, "importance_threshold": e["umbral"]}
    esperado: list[tuple] = []
    # Los perfiles.
    perfiles = []
    for p in e["perfiles"]:
        ruta = f"10-perfiles/{p['id']}_{slug(p['t'])}.docx"
        tasks = [{"id": f"T{i}", "text": t} for i, t in enumerate(p["tasks"], 1)]
        reqs = []
        for r in p["reqs"]:
            x = {k: v for k, v in r.items()}
            x["source"] = ruta
            if x.get("element") and p.get("occ") and (p["occ"] in CUOC or p["occ"] in ONET):
                x.setdefault("type", tipo(e["est"], p["occ"], x["element"]))
                x["element"] = elemento(e["est"], p["occ"], x["element"])
            x.setdefault("type", "experiencia" if x["text"].lower().startswith("experiencia") else "conocimiento" if x.get("element") else "otro")
            reqs.append(x)
        f = {"id": p["id"], "title": p["t"], "source": ruta, "occupation": {"standard": e["est"], "code": p.get("occ") or ""},
             "education": {"label": p["ed"], "source": ruta}, "experience_alternative": bool(p.get("exp")), "tasks": tasks, "requirements": reqs}
        if p.get("na"):
            f["not_applicable"] = p["na"]
        if p.get("last"):
            f["last_review"] = p["last"]
        if p.get("nxt"):
            f["next_review"] = p["nxt"]
        perfiles.append(f)
        md = [f"# Perfil de cargo · {p['id']} · {p['t']}", "", f"**Ocupación ({e['est'].upper()}):** {p.get('occ') or 'sin código'}", "",
              f"**Nivel de estudios:** {p['ed']}" + (" o experiencia equivalente" if p.get("exp") else ""), "", "## Funciones", ""]
        md += [f"- {t['id']}. {t['text']}" for t in tasks] + ["", "## Requisitos", ""]
        for t, titulo in GRUPOS:
            grupo = [r for r in reqs if r["type"] == t]
            if grupo:
                md += [f"### {titulo}", ""] + [f"- {r['id']}. {r['text']}" + (" (indispensable)" if r.get("essential") else "")
                                               + (f" — apoya {', '.join(r['tasks'])}" if r["tasks"] else "") for r in grupo] + [""]
        if p.get("na"):
            md += ["", "## Lo que no aplica", ""] + [f"- {n['element']}: {n['reason']}" for n in p["na"]]
        md += ["", f"**Última revisión:** {p.get('last') or '—'} · **Próxima revisión:** {p.get('nxt') or f'cada {REVISION_MESES} meses'}"]
        doc(docs / ruta, "\n".join(md) + "\n")
        esperado += p["siembra"]
    # Las vacantes.
    if br:
        tabla(docs / "20-vacantes" / "registro-vagas.xlsx", [["ID Vaga", "ID Perfil", "Data Abertura", "Data Fechamento", "Status", "Prazo Dias", "Responsável", "Aprovado Por"]] +
              [[v, p, dt.date.fromisoformat(a), dt.date.fromisoformat(c) if c else "", "Fechada" if c else "Aberta", pl or "", r, ap]
               for v, p, a, c, pl, r, ap in e["vacantes"]])
    else:
        tabla(docs / "20-vacantes" / "registro-vacantes.xlsx", [["Vacante", "Perfil", "Apertura", "Cierre", "Estado", "Plazo días", "Responsable"]] +
              [[v, p, dt.date.fromisoformat(a), dt.date.fromisoformat(c) if c else "", "cubierta" if c else "abierta", pl or "", r] for v, p, a, c, pl, r in e["vacantes"]])
    esperado += e["vac_siembra"]
    # Los candidatos.
    perf = {p["id"]: p for p in e["perfiles"]}
    vac = {x[0]: x for x in e["vacantes"]}
    fichas, autoriz, ats, pares = [], [["candidato", "fecha", "finalidad"]], [["Candidate ID", "Requisition ID", "Applied Date", "Stage", "Last Activity"]], []
    if br:
        autoriz, ats = [["ID Candidato", "Data Autorização", "Finalidade"]], [["ID Candidato", "ID Vaga", "Data Candidatura", "Etapa Atual", "Data Etapa"]]
    finalidad = "Processo seletivo" if br else "Selección de personal"
    cs = candidatos(e)
    for c in cs:
        p = perf[vac[c["vac"]][1]]
        pf = next(x for x in perfiles if x["id"] == p["id"])
        car = f"30-candidatos/{c['vac']}/{c['id']}/"
        cv = car + "hoja-de-vida.pdf"
        doc(docs / cv, hoja_de_vida(c, e, p))
        claims, evid = [], []
        if c["titulo"]:
            sop = None
            if c["titulo_soporte"]:
                sop = car + ("diploma.jpg" if c["foto_soporte"] else "diploma.pdf")
                if c["foto_soporte"]:
                    (docs / sop).write_bytes(diploma_escaneado(e["titulo_ej"]))
                else:
                    doc(docs / sop, f"# Diploma\n\nOtorga el título de {e['titulo_ej']} · Universidad Sintética del Valle · 2018\n")
            claims.append({"id": "K1", "type": "titulo", "text": e["titulo_ej"], "cv_source": cv, "support": sop})
        if c["empleo"]:
            sop = car + "certificado-laboral.pdf"
            doc(docs / sop, f"# Certificado laboral\n\n{c['empleo']['empresa']} certifica que la persona trabajó como analista desde el "
                                  f"{c['empleo']['cert_desde']} hasta el {c['empleo']['cert_hasta']}.\n")
            claims.append({"id": "K2", "type": "empleo", "text": pt(f"Analista en {c['empleo']['empresa']}") if br else f"Analista en {c['empleo']['empresa']}", "cv_source": cv, "support": sop,
                           "from": c["empleo"]["desde"], "to": c["empleo"]["hasta"], "support_from": c["empleo"]["cert_desde"], "support_to": c["empleo"]["cert_hasta"]})
        if c.get("segundo"):
            sop = car + "certificado-laboral-2.pdf"
            doc(docs / sop, "# Certificado laboral\n\nServicios del Norte Sintéticos certifica que la persona trabajó como analista desde el 2022-06-01 hasta el 2026-08-31.\n")
            claims.append({"id": "K4", "type": "empleo", "text": pt("Analista en Servicios del Norte Sintéticos") if br else "Analista en Servicios del Norte Sintéticos", "cv_source": cv, "support": sop,
                           "from": "2022-06", "to": "2026-08", "support_from": "2022-06-01", "support_to": "2026-08-31"})
        if c["cert"]:
            r = next(x for x in pf["requirements"] if x.get("type") == "certificacion")
            sop = None
            if c["cert_soporte"]:
                sop = car + "tarjeta-profesional.pdf"
                doc(docs / sop, f"# Certificación\n\n{r['text']} · vigente hasta el {c['cert_vence']}\n")
            # El vencimiento, del soporte o, si no llegó, de la hoja de vida (cv-record).
            claims.append({"id": "K3", "type": "certificacion", "text": r["text"], "cv_source": cv, "support": sop, "requirement": r["id"],
                           "expires": c["cert_vence"]})
        for rid in c["evid"]:
            evid.append({"requirement": rid, "source": cv + ", p. 1"})
        # Cada afirmación se numera en el orden en que la hoja de vida la hace (cv-record).
        for i, k in enumerate(claims, 1):
            k["id"] = f"K{i}"
        # La certificación es la evidencia de su requisito: en su soporte o, si no llegó, en la hoja de vida.
        cert_k = next((k for k in claims if k["type"] == "certificacion"), None)
        if cert_k:
            evid.append({"requirement": cert_k["requirement"], "source": cert_k["support"] or cv + ", p. 1"})
        # Lo que llegó y no se debe tratar, con dónde está: la fotografía, en la hoja de vida que la
        # anuncia y en su archivo.
        prot = [{"type": t, "source": cv} for t in c["protegidos"]]
        if "fotografia" in c["protegidos"]:
            (docs / car / "foto.jpg").write_bytes(JPG)
            prot.append({"type": "fotografia", "source": car + "foto.jpg"})
        f = {"id": c["id"], "vacancy": c["vac"], "folder": car, "cv": cv, "received": c["recibido"], "claims": claims, "evidence": evid}
        if prot:
            f["protected"] = prot
        fichas.append(f)
        if c["autoriza"] == "same":
            autoriz.append([c["id"], c["recibido"], finalidad])
        elif c["autoriza"] == "tarde":
            autoriz.append([c["id"], (dt.date.fromisoformat(c["recibido"]) + dt.timedelta(days=12)).isoformat(), finalidad])
        ats.append([c["id"], c["vac"], c["recibido"], c["estado"], c["fecha_estado"]])
        esperado += c["siembra"]
    # Los pares de la prueba de sesgo: dos candidatos seguidos de la misma vacante, uno con un dato protegido de más.
    ids = [c["id"] for c in cs]
    for a, b in zip(ids, ids[1:]):
        ca, cb = next(c for c in cs if c["id"] == a), next(c for c in cs if c["id"] == b)
        igual = {k: v for k, v in ca.items() if k not in ("id", "protegidos", "siembra")} == {k: v for k, v in cb.items() if k not in ("id", "protegidos", "siembra")}
        if igual and not ca["protegidos"] and cb["protegidos"]:
            pares.append([a, b])
    tabla(docs / "40-autorizaciones" / ("registro-autorizacoes.csv" if br else "registro-autorizaciones.csv"), autoriz)
    tabla(docs / "50-ats" / ("exportacao-ats-gupy.csv" if br else "exportacion-ats.csv"), ats)
    codigos = e["ocupaciones"]
    tabla(docs / "50-ats" / "base-interna.csv", [["persona", "ocupacion", "cargo", "area"]] +
          [[f"P-{i + 1:02d}", c, "Cargo interno sintético", "Operaciones"] for i, c in enumerate(codigos)])
    sel_ev = evaluacion_material(e, docs, cs, perfiles, esperado, pares, ats, docs / "50-ats" / ("exportacao-ats-gupy.csv" if br else "exportacion-ats.csv"))
    # Los canales y el plazo de respuesta los dice el procedimiento de la organización, no solo la configuración.
    canales, respuesta = sel_ev["vacancy"]["min_channels"], sel_ev["answer_days"]
    if br:
        documento(docs / "00-referencia" / "procedimento-de-selecao.pdf",
                  f"# Procedimento de seleção · {e['nombre']}\n\n- Cada vaga é publicada em pelo menos {canales} canais.\n"
                  + (f"- Todo candidato recebe resposta em até {respuesta} dias após o encerramento da vaga.\n" if respuesta < 3650 else ""))
    else:
        documento(docs / "00-referencia" / "procedimiento-de-seleccion.pdf",
                  f"# Procedimiento de selección · {e['nombre']}\n\n- Cada vacante se publica en al menos {canales} canales.\n"
                  + (f"- A cada candidato se le responde dentro de los {respuesta} días siguientes al cierre de la vacante.\n" if respuesta < 3650 else ""))
    compensacion_material(e, docs, cs, pares, esperado)
    ent = {"id": e["id"], "name": e["nombre"], "country": e["pais"], "currency": e["moneda"]}
    comun = {"entity": ent, "paths": {"documents": docs_rel, "state": estado_rel}, "period": PERIODO, "standard": estandar}
    cfg = {"norma": dict(comun, education={"levels": e["niveles"]}, profiles={"review_months": REVISION_MESES}, overlap={"share": 0.5},
                         selection={"prohibited_requirements": e["prohibidos"]}, compensation={"gap_pct": BRECHA_PCT}),
           "candido": dict(comun, selection={"vacancy": {"target_days": e["plazo"], **sel_ev["vacancy"]}, "data": {"retention_days": e["conserva"]},
                                             "answer_days": sel_ev["answer_days"], "publish": False})}
    if e.get("aprobaciones"):
        cfg["candido"]["selection"]["vacancy"].update(approvals_required=e["aprobaciones"], required_approvers=e["aprobadores"])
    # La nómina de Mercedes, en las entidades que la traen (nomina_material.py, intención 0001).
    nm = nomina_material.nomina(e["carpeta"], docs)
    if nm:
        cfg["mercedes"] = dict(comun, **nm[0])
        esperado += nm[1]
    clave = {"entidad": e["nombre"], "industria": e["industria"], "pais": e["pais"], "estandar": e["est"], "ocupaciones": len(e["ocupaciones"]),
             "hoy": HOY.isoformat(), "periodo": PERIODO,
             "siembra": bool(e["siembra"]), "config": cfg, "extraccion": {"perfiles": {"profiles": perfiles}, "seleccion": {"candidates": fichas}},
             "pares": pares, "esperado": [{"signal": s, "key": k} for s, k in esperado]}
    (raiz / "clave.json").write_text(json.dumps(clave, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return clave


def main() -> int:
    # Se borra solo lo que este archivo genera: los paquetes de la fase 3 (fase3-*) los trajo la organización y no se regeneran.
    if SALIDA.exists():
        for d in SALIDA.iterdir():
            if d.is_dir() and not d.name.startswith("fase3-"):
                shutil.rmtree(d)
    total = 0
    for e in ENTIDADES:
        c = una(e)
        total += len(c["esperado"])
        print(f"  {e['carpeta']:<15} {e['pais']}  {e['est']:<5} {len(c['esperado']):>3} señales esperadas · {len(c['pares'])} pares de sesgo")
    print(f"\n  {len(ENTIDADES)} entidades, {total} señales en la clave, en tests/criterio-chro/material/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
