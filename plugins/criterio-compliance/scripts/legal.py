#!/usr/bin/env python3
# ─────────────────────────────────────────────────────────────────────────────
# COPIA. No se edita aquí.
#
# La fuente es plugins/criterio-legal/scripts/legal.py. Este archivo lo escribe
# scripts/sincronizar.py, y tests/coherencia.py falla si las dos versiones se
# separan. Se copia en vez de importarse porque un plugin instalado tiene que
# correr solo: un import a la ruta del otro plugin funciona en el repositorio y
# falla en el equipo de quien lo instaló.
# ─────────────────────────────────────────────────────────────────────────────
# ─────────────────────────────────────────────────────────────────────────────
# COPIA. No se edita aquí.
#
# La fuente es plugins/criterio-legal/scripts/legal.py. Este archivo lo escribe
# scripts/sincronizar.py, y tests/coherencia.py falla si las dos versiones se
# separan. Se copia en vez de importarse porque un plugin instalado tiene que
# correr solo: un import a la ruta del otro plugin funciona en el repositorio y
# falla en el equipo de quien lo instaló.
# ─────────────────────────────────────────────────────────────────────────────
# -*- coding: utf-8 -*-
"""El motor de la familia CLO: lo que calcula el código para Fidel y para Constanza.

    python3 legal.py <acción> [opciones]       python3 legal.py --help

Fidel (criterio-legal) procesa lo que la empresa firmó; Constanza (criterio-compliance), la
matriz de obligaciones de la organización contra su evidencia. Los dos comparten este motor,
que vive en criterio-legal y se copia a criterio-compliance con scripts/sincronizar.py, y el
núcleo común de las familias (`nucleo.py`).

**El modelo de lenguaje (LLM) extrae; este archivo calcula.** Las tablas —el registro de
contratos, los pagos, la matriz de atribuciones, la matriz de obligaciones, el índice de
políticas, el registro normativo, los casos del canal— las procesa el código. Lo que solo trae
un documento escrito —cada contrato con sus fechas, firmantes, otrosíes, garantías y
obligaciones; cada póliza; el certificado de la contraparte; lo que declara un informe— lo
extrae el agente a su ficha, con la cita, y el código lo cruza.

**Sin opinión jurídica.** Nada aquí interpreta una cláusula ni una norma, ni califica la validez
de un contrato o de una firma: compara fechas, montos y facultades con lo que dicen los
documentos y la matriz de la organización (ADR 0009).

Librería estándar, sin dependencias.
"""
from __future__ import annotations

import datetime as dt
import re
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import nucleo as N  # noqa: E402
from nucleo import tx, tv  # noqa: E402,F401
from nucleo import (  # noqa: E402
    ALIAS, CRITICIDAD, Tabla, _PAIS, _csv, _hoy, _m, alerta, buscar, dia_habil, escribir_json, fecha,
    fin_de_mes, iso, leer_json, marco_reporte, mon, norm, numero, ordenar, redondo,
    registro_corridas, rel,
)

ESTRUCTURA = AQUI / "estructura.json"

# En español y en portugués: los registros de una entidad de Brasil llegan con sus cabeceras.
ALIAS.update({
    "codigo": ["codigo", "codigo_contrato", "contrato", "id_contrato", "id"],
    "contraparte": ["contraparte", "proveedor", "cliente", "tercero", "fornecedor", "terceiro"],
    "objeto": ["objeto", "descripcion", "descricao"],
    "tipo": ["tipo", "tipo_contrato", "categoria"],
    "inicio": ["inicio", "fecha_inicio", "desde_contrato", "data_inicio"],
    "terminacion": ["terminacion", "fecha_terminacion", "fin", "vence", "vencimiento", "termino", "data_termino", "vencimento"],
    "contrato": ["contrato", "codigo_contrato", "codigo"],
    "cargo": ["cargo", "rol"],
    "monto_maximo": ["monto_maximo", "tope", "limite", "cuantia", "valor_maximo", "alcada"],
    "desde": ["desde", "vigente_desde"],
    "hasta": ["hasta", "vigente_hasta", "ate", "vigente_ate"],
    "obligacion": ["obligacion", "requisito", "obrigacao"],
    "fuente": ["fuente", "origen", "norma_contrato_politica", "fonte", "origem"],
    "periodicidad": ["periodicidad", "frecuencia", "periodicidade", "frequencia"],
    "politica": ["politica", "nombre_politica", "nome_politica"],
    "proxima_revision": ["proxima_revision", "revision", "fecha_revision", "proxima_revisao", "revisao", "data_revisao"],
    "aprobada": ["aprobada", "fecha_aprobacion", "aprovada", "data_aprovacao"],
    "norma": ["norma", "titulo"],
    "registrada": ["registrada", "fecha_registro", "data_registro"],
    "publicada": ["publicada", "fecha_publicacion", "data_publicacao"],
    "aplica": ["aplica", "aplicavel"],
    "evaluacion": ["evaluacion", "fecha_evaluacion", "evaluada", "avaliacao", "data_avaliacao"],
    "recibido": ["recibido", "fecha_recepcion", "recepcion", "recebido", "data_recebimento"],
    "respondido": ["respondido", "fecha_respuesta", "respuesta", "resposta", "data_resposta"],
})

DEFECTOS = {
    "thresholds": {
        "contract_warning_days": 60,      # un vencimiento dentro de estos días sin decisión se señala
        "notice_warning_days": 30,        # una fecha de preaviso dentro de estos días se señala
        "certificate_max_days": 30,       # antigüedad máxima del certificado de la contraparte al firmar
        "amount_tolerance": 1.0,          # diferencia de montos que no es diferencia
        "case_response_days": 15,         # plazo de respuesta de un caso del canal
        "norm_assessment_days": 30,       # días para evaluar el impacto de una norma registrada
        "renewal_months": 12,             # cuánto se prorroga un contrato con renovación automática si la ficha no lo dice
        "litigation_warning_days": 15,    # una actuación de un proceso dentro de estos días se señala
        "registration_days": 30,          # días para inscribir una reforma en el registro mercantil
    },
    "holidays": [],
    "report": {"language": "es"},
    "execution": {"workers": 1},
}
SEVERIDAD = {
    "renewal_notice_missed": 1, "signed_without_authority": 1, "payments_over_value": 1, "contract_expired_active": 1,
    "declared_compliance_vs_evidence": 1, "compliance_obligation_overdue": 1, "report_case_overdue": 1,
    "notice_deadline_near": 2, "contract_expiring": 2, "unsigned_contract": 2, "payment_after_termination": 2,
    "guarantee_missing": 2, "guarantee_expires_early": 2, "contract_obligation_overdue": 2, "register_mismatch": 2,
    "compliance_done_without_evidence": 2, "regulatory_change_unassessed": 2, "applicable_norm_not_in_matrix": 2,
    "contract_obligation_not_in_matrix": 2, "register_differs_from_contract": 3, "counterparty_certificate_stale": 3,
    "compliance_evidence_stale": 3, "obligation_without_owner": 3, "obligation_without_source": 3, "policy_review_overdue": 3,
    "public_contract_not_published": 1, "public_guarantee_below_law": 1, "public_guarantee_over_cap": 2, "public_guarantee_late": 2,
    "screening_overdue": 1, "pep_without_approval": 1, "aml_alert_unattended": 1, "kyc_update_overdue": 2,
    "litigation_deadline_missed": 1, "litigation_without_provision": 1, "minutes_without_quorum": 1,
    "litigation_deadline_near": 2, "reform_not_registered": 2, "litigation_without_owner": 3,
}
N.SEVERIDAD.update(SEVERIDAD)
VENTANA = {"mensual": 1, "bimestral": 2, "trimestral": 3, "semestral": 6, "anual": 12}
SI = ("si", "sí", "s", "yes", "true", "x", "aplica", "sim")


def umbral(cfg: dict, k: str):
    return (cfg.get("thresholds") or {}).get(k, DEFECTOS["thresholds"][k])


def sumar_meses(d: dt.date, meses: int) -> dt.date:
    m = d.month - 1 + meses
    a, m = d.year + m // 12, m % 12 + 1
    import calendar
    return dt.date(a, m, min(d.day, calendar.monthrange(a, m)[1]))


def revisar_config(cfg: dict, rol: str) -> list[str]:
    p = []
    ent = cfg.get("entity") or {}
    for k in ("id", "name", "country"):
        if not ent.get(k):
            p.append(tx('entity.{0} vacío', k))
    p += N.revisar_pais(ent)
    for k, n in (("_docs", "documents"), ("_estado", "state")):
        if cfg.get(k) is None:
            p.append(tx('paths.{0} vacío', n))
    if cfg.get("_docs") and not cfg["_docs"].is_dir():
        p.append(tx('la carpeta de documentos {0} no existe', cfg['_docs']))
    if cfg.get("_docs") and cfg.get("_estado"):
        try:
            cfg["_estado"].resolve().relative_to(cfg["_docs"].resolve())
            p.append(tx('el estado no puede vivir dentro de la carpeta de documentos: ahí lo tomaría por un documento'))
        except ValueError:
            pass
    if rol == "constanza" and not cfg.get("period"):
        p.append(tx('period vacío: el periodo de cumplimiento que se evalúa'))
    return p


def _evidencia(carpeta: Path, ident_: str, docs: Path) -> list[str]:
    if not carpeta.is_dir():
        return []
    return [rel(p, docs) for p in sorted(carpeta.rglob("*")) if p.is_file() and not p.name.startswith(".")
            and (norm(p.name).startswith(norm(ident_) + "_") or norm(p.stem) == norm(ident_))]


# ================================================================ Fidel · los contratos

def carpetas_contratos(docs: Path) -> dict[str, Path]:
    """Cada carpeta de `contratos/`, por el código con que empieza su nombre."""
    base = docs / "contratos"
    out = {}
    for d in sorted(x for x in base.iterdir() if x.is_dir()) if base.is_dir() else []:
        m = re.match(r"([A-Za-z]+-\d+)", d.name)
        out[(m[1] if m else d.name).upper()] = d
    return out


def fichas_contratos(estado: Path) -> dict[str, dict]:
    base = estado / "contratos"
    out = {}
    for f in sorted(base.glob("*.json")) if base.is_dir() else []:
        d = leer_json(f, {}) or {}
        if d.get("code"):
            out[str(d["code"]).upper()] = d
    return out


def revisar_ficha_contrato(c: dict) -> list[str]:
    p, code = [], c.get("code") or "?"
    for k in ("code", "start", "end", "source"):
        if not c.get(k):
            p.append(tx('{0}: falta {1}', code, k))
    if numero(c.get("value")) is None:
        p.append(tx('{0}: value no es un número', code))
    if not isinstance(c.get("signed_by_both"), bool):
        p.append(tx('{0}: signed_by_both es verdadero o falso, según el documento', code))
    for k in ("start", "end", "signed_on"):
        if c.get(k) and not fecha(c[k]):
            p.append(tx('{0}: {1} no es una fecha; una fecha que nadie dijo se deja vacía', code, k))
    # Una obligación que vence en la terminación original cuando un otrosí la movió: si está atada
    # a la terminación —el informe final, el acta de liquidación—, vence en la vigente (CLO-10,
    # CLO-11). El motor no adivina cuál está atada; lo dice para que la ficha se corrija.
    fin_orig, fin_vig = fecha(c.get("end")), fin_documentado(c)
    for o in c.get("obligations") or []:
        if not o.get("id") or not o.get("source"):
            p.append(tx('{0}: cada obligación lleva id y source', code))
        if fin_orig and fin_vig and fin_vig != fin_orig and fecha(o.get("due")) == fin_orig:
            p.append(tx('{0}: {1} vence en la terminación original ({2}) y un otrosí la movió al {3}; si la obligación está atada a la terminación, vence en la vigente', code, o.get('id') or '?', fin_orig.isoformat(), fin_vig.isoformat()))
    for g in c.get("guarantees_required") or []:
        if not g.get("type") or not (g.get("until") or g.get("months_after_end") is not None):
            p.append(tx('{0}: cada garantía exigida lleva type y until o months_after_end', code))
    return p


def fin_documentado(c: dict) -> dt.date | None:
    """La terminación que dice el documento: la del contrato o la del último otrosí que la cambió."""
    fin = fecha(c.get("end"))
    for o in sorted(c.get("amendments") or [], key=lambda x: x.get("date") or ""):
        if o.get("new_end") and o.get("signed", True):
            fin = fecha(o["new_end"]) or fin
    return fin


def fin_efectivo(c: dict, hoy: dt.date, cfg: dict) -> dt.date | None:
    """Con renovación automática y sin decisión de terminar, el contrato se prorroga: lo dice el
    contrato, no el agente."""
    fin = fin_documentado(c)
    dec = N.canon((c.get("decision") or {}).get("action"))
    if fin and c.get("auto_renewal") and dec != "terminar":
        meses = int(c.get("renewal_months") or umbral(cfg, "renewal_months"))
        while fin < hoy:
            fin = sumar_meses(fin, meses)
    return fin


def valor_total(c: dict) -> float:
    return (numero(c.get("value")) or 0.0) + sum(numero(o.get("added_value")) or 0.0 for o in c.get("amendments") or [] if o.get("signed", True))


def fidel(cfg: dict, hoy: dt.date) -> dict:
    _PAIS[0] = N.pais_de(cfg)
    docs, estado = cfg["_docs"], cfg["_estado"]
    fichas = fichas_contratos(estado)
    carpetas = carpetas_contratos(docs)
    problemas = [x for c in fichas.values() for x in revisar_ficha_contrato(c)]
    tol = umbral(cfg, "amount_tolerance")
    dias_v, dias_p = umbral(cfg, "contract_warning_days"), umbral(cfg, "notice_warning_days")
    al: list[dict] = []
    no_proc: list[dict] = []
    cols = cfg.get("columns") or {}

    # El registro contra las carpetas y las fichas.
    registro = {}
    rf = buscar(docs / "10-registro", "registro")
    if rf:
        t = Tabla(rf[0], ["codigo", "valor", "terminacion", "estado"], ["contraparte", "objeto", "tipo", "inicio", "responsable"], cols.get("register"))
        if t.faltan:
            no_proc.append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        else:
            for f in t.filas:
                registro[str(f["codigo"]).strip().upper()] = dict(f, cita=t.cita(f, docs))
    else:
        no_proc.append({"archivo": "10-registro/", "motivo": tx('no está el registro de contratos')})
    filas_registro = []
    for code in sorted(set(carpetas) | set(registro)):
        en_carpeta = code in carpetas and any((carpetas[code] / "10-contrato").glob("*")) if code in carpetas else False
        if code in carpetas and code not in registro:
            al.append(alerta("register_mismatch", tx('{0}: el contrato está en la carpeta y no en el registro', code),
                             {"archivo": rel(carpetas[code], docs) + "/"}, clave=f"carpeta:{code}"))
        if code in registro and not en_carpeta:
            al.append(alerta("register_mismatch", tx('{0}: está en el registro y no hay documento en contratos/{1}…/10-contrato/', code, code),
                             registro[code]["cita"], clave=f"registro:{code}"))
        c, r = fichas.get(code), registro.get(code)
        fila = {"codigo": code, "contraparte": (r or {}).get("contraparte") or ((c or {}).get("counterparty") or {}).get("name"),
                "estado_declarado": (r or {}).get("estado"), "estado_fechas": None, "diferencias": []}
        if c:
            fe = fin_efectivo(c, hoy, cfg)
            fila["estado_fechas"] = "vigente" if fe and fe >= hoy else "terminado"
            fila["terminacion"] = iso(fin_documentado(c))
        if c and r:
            if N.canon(r.get("estado")) in ("vigente", "activo", "en_ejecucion") and fila["estado_fechas"] == "terminado":
                al.append(alerta("contract_expired_active", tx('{0}: el registro lo reporta {1} y terminó el {2}', code, r.get('estado'), fila['terminacion']),
                                 [r["cita"], {"archivo": c.get("source")}], clave=f"vigente:{code}"))
            vr, vf = numero(r.get("valor")), valor_total(c)
            if vr is not None and abs(vr - vf) > tol:
                fila["diferencias"].append(tx('valor {0} en el registro y {1} en el documento', mon(vr), mon(vf)))
            tr, tf = fecha(r.get("terminacion")), fin_documentado(c)
            if tr and tf and tr != tf:
                fila["diferencias"].append(tx('terminación {0} en el registro y {1} en el documento', iso(tr), iso(tf)))
            if fila["diferencias"]:
                al.append(alerta("register_differs_from_contract", f"{code}: " + "; ".join(fila["diferencias"]),
                                 [r["cita"], {"archivo": c.get("source")}], clave=f"difiere:{code}"))
        filas_registro.append(fila)
    for code in sorted(set(carpetas) - set(fichas)):
        no_proc.append({"archivo": rel(carpetas[code], docs) + "/", "motivo": tx('{0} no tiene ficha: corre contract-scan', code)})

    # Vencimientos, preavisos y obligaciones.
    calendario = []
    for code, c in sorted(fichas.items()):
        fin = fin_documentado(c)
        dec = N.canon((c.get("decision") or {}).get("action"))
        cita = {"archivo": c.get("source")}
        if fin:
            calendario.append({"codigo": code, "que": "terminación", "fecha": iso(fin), "dias": (fin - hoy).days})
        if fin and c.get("auto_renewal"):
            limite = fin - dt.timedelta(days=int(c.get("notice_days") or 0))
            calendario.append({"codigo": code, "que": tx('límite del preaviso'), "fecha": iso(limite), "dias": (limite - hoy).days})
            if not dec:
                if 0 <= (limite - hoy).days <= dias_p:
                    al.append(alerta("notice_deadline_near", tx('{0}: el preaviso de no renovación vence el {1}, en {2} días, y nadie decidió', code, iso(limite), (limite - hoy).days),
                                     cita, dias=(limite - hoy).days, clave=f"preaviso:{code}"))
                elif limite < hoy <= fin:
                    al.append(alerta("renewal_notice_missed", tx('{0}: el preaviso venció el {1} sin decisión; el contrato se prorroga en sus términos el {2}', code, iso(limite), iso(fin)),
                                     cita, dias=(hoy - limite).days, clave=f"preaviso:{code}"))
        elif fin and not dec and 0 <= (fin - hoy).days <= dias_v:
            al.append(alerta("contract_expiring", tx('{0}: vence el {1}, en {2} días, sin decisión de renovar o terminar', code, iso(fin), (fin - hoy).days),
                             cita, valor_total(c), dias=(fin - hoy).days, clave=f"vence:{code}"))
        ejec = (carpetas[code] / "40-ejecucion") if code in carpetas else None
        for o in c.get("obligations") or []:
            d = fecha(o.get("due"))
            ev = _evidencia(ejec, o["id"], docs) if ejec else []
            calendario.append({"codigo": code, "que": tx('obligación {0} · {1}', o['id'], o.get('what')), "fecha": iso(d), "dias": (d - hoy).days if d else None,
                               "evidencia": ev})
            if d and d < hoy and not ev:
                al.append(alerta("contract_obligation_overdue", tx('{0} · {1} · {2}: venció el {3} y no hay evidencia en 40-ejecucion/', code, o['id'], o.get('what'), iso(d)),
                                 {"archivo": o.get("source")}, responsable=o.get("who"), dias=(hoy - d).days, clave=f"obl:{code}:{o['id']}"))

    # Firmas y facultades.
    matriz = []
    mf = buscar(docs / "00-referencia", "matriz-atribuciones")
    if mf:
        t = Tabla(mf[0], ["nombre", "monto_maximo"], ["cargo", "tipo", "desde", "hasta"], cols.get("authority"))
        if t.faltan:
            no_proc.append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        else:
            matriz = [dict(f, cita=t.cita(f, docs)) for f in t.filas]
    firmas = []

    def facultad(nombre, tipo, monto, el_dia):
        for f in matriz:
            if norm(f["nombre"]) != norm(nombre):
                continue
            if N.canon(f.get("tipo")) not in ("", "todos", "todas", N.canon(tipo)):
                continue
            desde, hasta = fecha(f.get("desde")), fecha(f.get("hasta"))
            if el_dia and ((desde and el_dia < desde) or (hasta and el_dia > hasta)):
                continue
            if (numero(f["monto_maximo"]) or 0) + 0.005 >= monto:
                return f
        return None
    for code, c in sorted(fichas.items()):
        cita = {"archivo": c.get("source")}
        inicio, firmado = fecha(c.get("start")), fecha(c.get("signed_on")) or fecha(c.get("start"))
        propios = [s for s in c.get("signatories") or [] if N.canon(s.get("party")) in ("entidad", "entity", "la_entidad")]
        valor = numero(c.get("value")) or 0.0
        ok_ = next((s for s in propios if facultad(s.get("name"), c.get("type"), valor, firmado)), None) if matriz else True
        firmas.append({"codigo": code, "firmantes": ", ".join(s.get("name") or "?" for s in propios) or "—", "monto": redondo(valor),
                       "con_facultad": bool(ok_), "firmado_por_las_dos": c.get("signed_by_both")})
        if matriz and propios and not ok_:
            al.append(alerta("signed_without_authority", tx('{0}: {1} firmó por {2} y la matriz de atribuciones no le da facultad para ese tipo y monto', code, ', '.join(s.get('name') for s in propios), mon(valor)),
                             [cita] + ([matriz[0]["cita"]] if matriz else []), valor, clave=f"firma:{code}"))
        acumulado = valor
        for o in sorted(c.get("amendments") or [], key=lambda x: x.get("date") or ""):
            acumulado += numero(o.get("added_value")) or 0.0
            if matriz and o.get("signed_by") and numero(o.get("added_value")) and not facultad(o["signed_by"], c.get("type"), acumulado, fecha(o.get("date"))):
                al.append(alerta("signed_without_authority", tx('{0} · {1}: {2} firmó el otrosí que lleva el contrato a {3} sin facultad para ese monto', code, o.get('id'), o['signed_by'], mon(acumulado)),
                                 {"archivo": o.get("source")}, numero(o.get("added_value")), clave=f"firma:{code}:{o.get('id')}"))
            if o.get("signed") is False and fecha(o.get("date")) and fecha(o["date"]) <= hoy:
                al.append(alerta("unsigned_contract", tx('{0} · {1}: el otrosí no tiene la firma de las dos partes', code, o.get('id')),
                                 {"archivo": o.get("source")}, clave=f"sinfirma:{code}:{o.get('id')}"))
        if c.get("signed_by_both") is False and inicio and inicio <= hoy:
            al.append(alerta("unsigned_contract", tx('{0}: el documento no tiene la firma de las dos partes y el contrato empezó el {1}', code, iso(inicio)),
                             cita, valor, clave=f"sinfirma:{code}"))
        cert = c.get("counterparty_certificate") or {}
        ce = fecha(cert.get("issued_on"))
        if ce and firmado and (firmado - ce).days > umbral(cfg, "certificate_max_days"):
            al.append(alerta("counterparty_certificate_stale", tx('{0}: el certificado de la contraparte tenía {1} días cuando se firmó', code, (firmado - ce).days),
                             {"archivo": cert.get("source")}, dias=(firmado - ce).days, clave=f"cert:{code}"))

    # Lo pagado y las garantías.
    pagos: dict[str, list] = {}
    for pf in buscar(docs / "10-registro", "pagos"):
        t = Tabla(pf, ["contrato", "fecha", "valor"], ["documento"], cols.get("payments"))
        if t.faltan:
            no_proc.append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
            continue
        for f in t.filas:
            pagos.setdefault(str(f["contrato"]).strip().upper(), []).append({"fecha": fecha(f["fecha"]), "valor": numero(f["valor"]) or 0.0, "cita": t.cita(f, docs)})
    ejecucion = []
    for code, c in sorted(fichas.items()):
        ps = pagos.get(code, [])
        total, pagado = valor_total(c), sum(p["valor"] for p in ps)
        fe = fin_efectivo(c, hoy, cfg)
        ejecucion.append({"codigo": code, "valor": redondo(total), "pagado": redondo(pagado), "saldo": redondo(total - pagado),
                          "ultimo_pago": iso(max((p["fecha"] for p in ps if p["fecha"]), default=None))})
        if pagado > total + tol:
            al.append(alerta("payments_over_value", tx('{0}: pagado {1} contra un valor de {2} con sus otrosíes', code, mon(pagado), mon(total)),
                             [p["cita"] for p in ps][-2:] + [{"archivo": c.get("source")}], pagado - total, clave=f"pagos:{code}"))
        tarde = [p for p in ps if p["fecha"] and fe and p["fecha"] > fe]
        if tarde:
            al.append(alerta("payment_after_termination", tx('{0}: {1} pago(s) después de la terminación del {2}, por {3}', code, len(tarde), iso(fe), mon(sum(p['valor'] for p in tarde))),
                             [p["cita"] for p in tarde][:3], sum(p["valor"] for p in tarde), clave=f"pagofuera:{code}"))
        aportadas = {N.canon(g.get("type")): g for g in c.get("guarantees_provided") or []}
        for g in c.get("guarantees_required") or []:
            tipo = N.canon(g.get("type"))
            exigida = fecha(g.get("until")) or (sumar_meses(fin_documentado(c), int(g["months_after_end"])) if fin_documentado(c) and g.get("months_after_end") is not None else None)
            ap = aportadas.get(tipo)
            if not ap:
                al.append(alerta("guarantee_missing", tx('{0}: exige la garantía de {1} y no hay póliza aportada en 20-garantias/', code, g.get('type')),
                                 {"archivo": g.get("source") or c.get("source")}, clave=f"garantia:{code}:{tipo}"))
            elif exigida and fecha(ap.get("until")) and fecha(ap["until"]) < exigida:
                al.append(alerta("guarantee_expires_early", tx('{0}: la póliza de {1} vence el {2} y el contrato la exige hasta el {3}', code, g.get('type'), ap['until'], iso(exigida)),
                                 {"archivo": ap.get("source")}, dias=(exigida - fecha(ap["until"])).days, clave=f"garantia:{code}:{tipo}"))
    publicos = contratacion_publica(cfg, fichas, hoy, al) if (cfg.get("public_procurement") or {}).get("public") else []
    partes = {
        "contract-register": {"contratos": filas_registro},
        "obligations-calendar": {"calendario": sorted((x for x in calendario if x["fecha"]), key=lambda x: x["fecha"])},
        "authority-check": {"firmas": firmas},
        "contract-execution": {"contratos": ejecucion},
    }
    for comando, parte in (("litigation-watch", procesos(cfg, hoy)), ("board-minutes", actas(cfg, hoy))):
        al += parte.pop("alertas")
        no_proc += parte.pop("no_procesado")
        partes[comando] = parte
    if publicos:
        partes["public-contracts"] = {"contratos": publicos}
    # Lo que vence, para Rostrum (ADR 0010): del calendario, entre 30 días atrás y 90 adelante, sin
    # las obligaciones que ya tienen su evidencia ni los preavisos que alguien ya decidió.
    vence = [{"fecha": x["fecha"], "que": x["que"], "caso": x["codigo"], "comando": "obligations-calendar",
              "estado": "con evidencia" if x.get("evidencia") else ("decidido" if (fichas.get(x["codigo"]) or {}).get("decision") else "pendiente")}
             for x in calendario if x["fecha"] and x["dias"] is not None and -30 <= x["dias"] <= 90]
    vence = sorted((v for v in vence if v["estado"] == "pendiente"), key=lambda v: (v["fecha"], v["caso"], v["que"]))
    return {"agente": "fidel", "entidad": cfg.get("entity"), "corte": iso(hoy), "hoy": iso(hoy), "partes": partes,
            "alertas": ordenar(al), "no_procesado": no_proc, "record_issues": problemas, "preguntas": [], "vence": vence}


# ================================================================ Fidel · los procesos y los libros societarios

def procesos(cfg: dict, hoy: dt.date) -> dict:
    """Los procesos judiciales y administrativos, en `60-procesos/procesos.*`: radicado, despacho,
    tipo, etapa, pretension, calificacion (probable, posible, remota, como la clasifica el abogado),
    provision, proxima_actuacion, fecha_proxima y responsable. La calificación y la provisión son de
    la organización; el código compara la fecha de la próxima actuación con el día y lo calificado con
    lo provisionado según `litigation.provision_for` (por defecto, los probables)."""
    docs = cfg["_docs"]
    out = {"procesos": [], "alertas": [], "no_procesado": []}
    f = buscar(docs / "60-procesos", "procesos")
    if not f:
        return out
    t = Tabla(f[0], ["radicado", "fecha_proxima"], ["despacho", "tipo", "etapa", "pretension", "calificacion", "provision", "proxima_actuacion", "responsable"],
              (cfg.get("columns") or {}).get("litigation"))
    if t.faltan:
        out["no_procesado"].append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        return out
    aviso = umbral(cfg, "litigation_warning_days")
    provisionar = {N.canon(x) for x in ((cfg.get("litigation") or {}).get("provision_for") or ["probable"])}
    for x in t.filas:
        rad = str(x["radicado"]).strip()
        fp = fecha(x.get("fecha_proxima"))
        dias = (fp - hoy).days if fp else None
        cal = N.canon(x.get("calificacion") or "")
        prov = numero(x.get("provision"))
        cita = t.cita(x, docs)
        if N.canon(x.get("etapa") or "") in ("terminado", "archivado", "terminada", "cerrado", "fallo_ejecutoriado"):
            continue
        out["procesos"].append({"radicado": rad, "despacho": x.get("despacho"), "tipo": x.get("tipo"), "etapa": x.get("etapa"),
                                "pretension": numero(x.get("pretension")), "calificacion": x.get("calificacion"), "provision": prov,
                                "proxima": x.get("proxima_actuacion"), "fecha_proxima": iso(fp), "dias": dias, "responsable": x.get("responsable")})
        if dias is not None and dias < 0:
            out["alertas"].append(alerta("litigation_deadline_missed", tx('proceso {0}: la actuación «{1}» era el {2} y el registro no se actualizó', rad, x.get('proxima_actuacion') or 'próxima', iso(fp)),
                                         cita, numero(x.get("pretension")), responsable=x.get("responsable") or None, dias=-dias, clave=f"proceso:{N.ident(rad)}:vencida"))
        elif dias is not None and dias <= aviso:
            out["alertas"].append(alerta("litigation_deadline_near", tx('proceso {0}: «{1}» el {2}, en {3} días', rad, x.get('proxima_actuacion') or tx('próxima actuación'), iso(fp), dias),
                                         cita, numero(x.get("pretension")), responsable=x.get("responsable") or None, dias=dias, clave=f"proceso:{N.ident(rad)}:proxima"))
        if cal in provisionar and not prov:
            out["alertas"].append(alerta("litigation_without_provision", tx('proceso {0}: calificado {1} y sin provisión registrada', rad, x.get('calificacion')),
                                         cita, numero(x.get("pretension")), responsable=x.get("responsable") or None, clave=f"proceso:{N.ident(rad)}:provision"))
        if not (x.get("responsable") or "").strip():
            out["alertas"].append(alerta("litigation_without_owner", tx('proceso {0}: no tiene abogado responsable en el registro', rad), cita, clave=f"proceso:{N.ident(rad)}:responsable"))
    return out


def actas(cfg: dict, hoy: dt.date) -> dict:
    """Las actas de junta y asamblea, en `70-societario/actas.*`: acta, organo, fecha, quorum_requerido
    y asistencia (en porcentaje), decision, requiere_inscripcion e inscrita. El quórum lo exigen los
    estatutos; el código compara lo que el acta dice con lo que pide, y si una reforma que se inscribe
    no se inscribió en `registration_days`."""
    docs = cfg["_docs"]
    out = {"actas": [], "alertas": [], "no_procesado": []}
    f = buscar(docs / "70-societario", "actas")
    if not f:
        return out
    t = Tabla(f[0], ["acta", "fecha"], ["organo", "quorum_requerido", "asistencia", "decision", "requiere_inscripcion", "inscrita"], (cfg.get("columns") or {}).get("minutes"))
    if t.faltan:
        out["no_procesado"].append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        return out
    plazo = umbral(cfg, "registration_days")
    for x in t.filas:
        d = fecha(x["fecha"])
        req, asis = numero(x.get("quorum_requerido")), numero(x.get("asistencia"))
        ins = fecha(x.get("inscrita"))
        inscribe = N.canon(x.get("requiere_inscripcion") or "") in SI
        cita = t.cita(x, docs)
        out["actas"].append({"acta": x["acta"], "organo": x.get("organo"), "fecha": iso(d), "quorum_requerido": req, "asistencia": asis,
                             "decision": x.get("decision"), "inscribe": inscribe, "inscrita": iso(ins)})
        if req is not None and asis is not None and asis < req:
            out["alertas"].append(alerta("minutes_without_quorum", tx('acta {0} ({1}, {2}): asistió el {3:g} % y los estatutos piden {4:g} %; decidió «{5}»', x['acta'], x.get('organo') or 'órgano', iso(d), asis, req, x.get('decision') or '—'),
                                         cita, clave=f"acta:{N.ident(x['acta'])}:quorum"))
        if inscribe and not ins and d and (hoy - d).days > plazo:
            out["alertas"].append(alerta("reform_not_registered", tx('acta {0} del {1}: «{2}» se inscribe y no está inscrita después de {3} días', x['acta'], iso(d), x.get('decision') or tx('la reforma'), (hoy - d).days),
                                         cita, dias=(hoy - d).days - plazo, clave=f"acta:{N.ident(x['acta'])}:inscripcion"))
    return out


# ================================================================ Constanza · el cumplimiento

def _limite_obligacion(v: str, periodo: str, feriados: set) -> dt.date | None:
    s = norm(v)
    m = re.fullmatch(r"d_?(\d+)", s)
    if m:
        return dia_habil(fin_de_mes(periodo), int(m[1]), feriados)
    m = re.fullmatch(r"dia_?(\d+)", s)
    if m:
        sig = fin_de_mes(periodo) + dt.timedelta(days=1)
        import calendar
        return dt.date(sig.year, sig.month, min(int(m[1]), calendar.monthrange(sig.year, sig.month)[1]))
    return fecha(v)


def _periodos_hasta(periodo: str, meses: int) -> list[str]:
    a, m = (int(x) for x in periodo.split("-"))
    out = []
    for k in range(meses):
        mm = m - k
        aa = a + (mm - 1) // 12
        mm = (mm - 1) % 12 + 1
        out.append(f"{aa:04d}-{mm:02d}")
    return out


# ================================================================ Constanza · la debida diligencia

def diligencia(cfg: dict, hoy: dt.date) -> dict:
    """La debida diligencia de clientes, proveedores y empleados (SARLAFT y sus equivalentes), en
    `50-diligencia/`: `terceros.*` (tercero, nombre, tipo, riesgo, actualizacion, consulta_listas, pep,
    aprobado_pep) y `alertas.*` (id, tercero, fecha, estado, gestion). Los plazos los fija la
    organización en `due_diligence` de la configuración, con la norma de su país: cada cuántos meses
    se actualiza un tercero según su riesgo, cada cuántos días se consulta en las listas restrictivas
    y en cuántos días se gestiona una alerta. Sin ellos no se compara, y se dice."""
    docs = cfg["_docs"]
    cols = cfg.get("columns") or {}
    dd = cfg.get("due_diligence") or {}
    meses = {N.canon(k): numero(v) for k, v in (dd.get("update_months") or {}).items() if numero(v)}
    dias_listas, dias_alerta = numero(dd.get("screening_days")), numero(dd.get("alert_days"))
    out = {"terceros": 0, "por_riesgo": {}, "pep": 0, "alertas_abiertas": 0, "alertas": [], "no_procesado": []}
    carpeta = docs / "50-diligencia"
    if not carpeta.is_dir():
        return out
    if not (meses or dias_listas or dias_alerta):
        out["no_procesado"].append({"archivo": "50-diligencia/", "motivo": tx('la configuración no trae los plazos de la debida diligencia (due_diligence): no se comparan')})
    ft = buscar(carpeta, "terceros")
    if ft:
        t = Tabla(ft[0], ["tercero", "riesgo"], ["nombre", "tipo", "actualizacion", "consulta_listas", "pep", "aprobado_pep"], cols.get("due_diligence"))
        if t.faltan:
            out["no_procesado"].append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        else:
            for x in t.filas:
                out["terceros"] += 1
                r = N.canon(x["riesgo"])
                out["por_riesgo"][r] = out["por_riesgo"].get(r, 0) + 1
                quien = x.get("nombre") or x["tercero"]
                act, lis = fecha(x.get("actualizacion")), fecha(x.get("consulta_listas"))
                m = meses.get(r)
                if m:
                    tope = sumar_meses(act, int(m)) if act else None
                    if not act or tope < hoy:
                        out["alertas"].append(alerta("kyc_update_overdue", tx('{0} ({1}), riesgo {2}: ', quien, x['tercero'], x['riesgo'])
                                                     + (tx('la última actualización es del {0} y la política la pide cada {1} meses', iso(act), int(m)) if act else tx('no tiene fecha de actualización')),
                                                     t.cita(x, docs), dias=(hoy - tope).days if tope else None, clave=f"actualizacion:{N.ident(x['tercero'])}"))
                if dias_listas and (not lis or (hoy - lis).days > dias_listas):
                    out["alertas"].append(alerta("screening_overdue", f"{quien} ({x['tercero']}): "
                                                 + (tx('la última consulta en listas restrictivas es del {0}, hace {1} días', iso(lis), (hoy - lis).days) if lis else tx('no tiene consulta en listas restrictivas')),
                                                 t.cita(x, docs), dias=(hoy - lis).days if lis else None, clave=f"listas:{N.ident(x['tercero'])}"))
                if N.canon(x.get("pep") or "") in SI:
                    out["pep"] += 1
                    if not (x.get("aprobado_pep") or "").strip():
                        out["alertas"].append(alerta("pep_without_approval", tx('{0} ({1}) es una persona expuesta políticamente y no tiene la aprobación que pide la política', quien, x['tercero']),
                                                     t.cita(x, docs), clave=f"pep:{N.ident(x['tercero'])}"))
    fa = buscar(carpeta, "alertas")
    if fa:
        t = Tabla(fa[0], ["id", "fecha"], ["tercero", "estado", "gestion"], cols.get("aml_alerts"))
        if t.faltan:
            out["no_procesado"].append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        else:
            for x in t.filas:
                if N.canon(x.get("estado") or "") in ("cerrada", "cerrado", "closed", "descartada", "reportada", "reportado", "fechada", "encerrada"):
                    continue
                out["alertas_abiertas"] += 1
                d = fecha(x["fecha"])
                if dias_alerta and d and (hoy - d).days > dias_alerta and not (x.get("gestion") or "").strip():
                    out["alertas"].append(alerta("aml_alert_unattended", tx('la alerta {0}{1} lleva {2} días abierta sin gestión; la política da {3}', x['id'], ' de ' + x['tercero'] if x.get('tercero') else '', (hoy - d).days, int(dias_alerta)),
                                                 t.cita(x, docs), dias=(hoy - d).days - int(dias_alerta), clave=f"alerta:{N.ident(x['id'])}"))
    return out


def constanza(cfg: dict, periodo: str, hoy: dt.date) -> dict:
    _PAIS[0] = N.pais_de(cfg)
    docs, estado = cfg["_docs"], cfg["_estado"]
    ficha = leer_json(estado / "cumplimiento" / periodo / "ficha.json", {}) or {}
    problemas = revisar_ficha_cumplimiento(ficha)
    cols = cfg.get("columns") or {}
    feriados = set(cfg.get("holidays") or [])
    al: list[dict] = []
    no_proc: list[dict] = []
    obligaciones = []
    matriz_fuentes = []
    mf = buscar(docs / "00-referencia", "matriz-obligaciones")
    if not mf:
        no_proc.append({"archivo": "00-referencia/", "motivo": tx('no está la matriz de obligaciones')})
    else:
        t = Tabla(mf[0], ["id", "obligacion", "periodicidad", "dia_limite"], ["fuente", "tipo", "responsable", "evidencia_esperada", "criticidad", "estado"],
                  cols.get("obligations"))
        if t.faltan:
            no_proc.append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        else:
            periodos = sorted({p.name[len("cumplimiento-"):] for p in docs.iterdir() if p.is_dir() and re.fullmatch(r"cumplimiento-\d{4}-\d{2}", p.name)})
            for f in t.filas:
                oid = str(f["id"]).strip()
                per = N.canon(f["periodicidad"])
                ventana = VENTANA.get(per)
                lim = _limite_obligacion(f["dia_limite"], periodo, feriados)
                en = [p for p in periodos if p <= periodo]
                con_ev = {p: _evidencia(docs / f"cumplimiento-{p}" / "10-evidencias", oid, docs) for p in en}
                dentro = _periodos_hasta(periodo, ventana) if ventana else en
                ev = [e for p in dentro for e in con_ev.get(p, [])]
                previas = [p for p in en if con_ev.get(p) and p not in dentro]
                declarada = N.canon(f.get("estado")) in ("cumplida", "cumplido", "hecho", "hecha", "ok", "presentado", "presentada")
                o = {"id": oid, "obligacion": f["obligacion"], "fuente": f.get("fuente"), "responsable": f.get("responsable"),
                     "periodicidad": per, "limite": iso(lim), "criticidad": N.canon(f.get("criticidad")) or "media", "evidencia": ev,
                     "cita": t.cita(f, docs)}
                if ev:
                    o["estado"] = "cumplida con evidencia"
                elif declarada:
                    o["estado"] = "cumplida sin evidencia"
                elif lim and lim < hoy:
                    o["estado"] = "vencida"
                else:
                    o["estado"] = "en plazo"
                obligaciones.append(o)
                matriz_fuentes.append(str(f.get("fuente") or ""))
                sev = CRITICIDAD.get(o["criticidad"], 2)
                if o["estado"] == "vencida":
                    al.append(alerta("compliance_obligation_overdue", tx('{0} · {1}: venció el {2} y no hay evidencia en la ventana de su periodicidad', oid, f['obligacion'], iso(lim)),
                                     o["cita"], responsable=f.get("responsable"), dias=(hoy - lim).days, severidad=sev, clave=f"oblig:{oid}"))
                if o["estado"] == "cumplida sin evidencia":
                    al.append(alerta("compliance_done_without_evidence", tx('{0} · {1}: figura cumplida y no hay evidencia que empiece por {2}', oid, f['obligacion'], oid),
                                     o["cita"], responsable=f.get("responsable"), clave=f"oblig:{oid}"))
                if o["estado"] == "en plazo" and ventana and previas:
                    ultima = max(previas)
                    anterior = _periodos_hasta(periodo, 2 * ventana)[ventana:]
                    if ultima not in anterior:
                        al.append(alerta("compliance_evidence_stale", tx('{0} · {1}: la última evidencia es de {2}; el ciclo anterior no tiene', oid, f['obligacion'], ultima),
                                         o["cita"], responsable=f.get("responsable"), clave=f"stale:{oid}"))
                elif o["estado"] == "en plazo" and ventana and not previas and en and len(en) > ventana:
                    al.append(alerta("compliance_evidence_stale", tx('{0} · {1}: no hay evidencia en ningún periodo anterior', oid, f['obligacion']),
                                     o["cita"], responsable=f.get("responsable"), clave=f"stale:{oid}"))
                if not str(f.get("responsable") or "").strip():
                    al.append(alerta("obligation_without_owner", tx('{0} · {1}: no tiene responsable', oid, f['obligacion']), o["cita"], clave=f"duenio:{oid}"))
                if not str(f.get("fuente") or "").strip():
                    al.append(alerta("obligation_without_source", tx('{0} · {1}: no cita la norma, el contrato o la política de la que sale', oid, f['obligacion']), o["cita"], clave=f"fuente:{oid}"))
    texto_matriz = norm(" ".join(matriz_fuentes))

    # Las obligaciones de cumplimiento de los contratos (fichas de Fidel).
    # Si la configuración no dice dónde están, son las del estado que Constanza comparte con Fidel
    # (ADR 0010): las fichas de los contratos de la misma entidad.
    rutas = (cfg.get("compliance") or {}).get("contract_records")
    if not rutas and cfg.get("_estado") and (Path(cfg["_estado"]) / "contratos").is_dir():
        rutas = str(Path(cfg["_estado"]) / "contratos")
    contratos = []
    if rutas:
        rp = Path(rutas).expanduser()
        rp = rp if rp.is_absolute() else Path(cfg.get("_raiz") or Path.cwd()) / rp
        for code, c in sorted(fichas_contratos(rp.parent if rp.name == "contratos" else rp).items()):
            for o in c.get("obligations") or []:
                if N.canon(o.get("kind")) != "cumplimiento":
                    continue
                esta = norm(code) in texto_matriz and norm(o.get("id")) in texto_matriz
                contratos.append({"contrato": code, "obligacion": o.get("id"), "que": o.get("what"), "en_matriz": esta})
                if not esta:
                    al.append(alerta("contract_obligation_not_in_matrix", tx('{0} · {1} · {2}: obligación de cumplimiento del contrato que la matriz no tiene', code, o.get('id'), o.get('what')),
                                     {"archivo": o.get("source")}, clave=f"ctrobl:{code}:{o.get('id')}"))

    # Las políticas.
    politicas = []
    pf = buscar(docs / "20-politicas", "indice-politicas")
    if pf:
        t = Tabla(pf[0], ["codigo", "politica", "proxima_revision"], ["version", "responsable", "aprobada"], cols.get("policies"))
        if t.faltan:
            no_proc.append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        else:
            for f in t.filas:
                rv = fecha(f["proxima_revision"])
                politicas.append({"codigo": f["codigo"], "politica": f["politica"], "version": f.get("version"), "responsable": f.get("responsable"),
                                  "proxima_revision": iso(rv), "dias": (rv - hoy).days if rv else None})
                if rv and rv < hoy:
                    al.append(alerta("policy_review_overdue", tx('{0} · {1}: su revisión vencía el {2}', f['codigo'], f['politica'], iso(rv)),
                                     t.cita(f, docs), responsable=f.get("responsable"), dias=(hoy - rv).days, clave=f"politica:{f['codigo']}"))

    # Las normas.
    normas = []
    nf = buscar(docs / "30-normativa", "registro-normativo")
    filas_n = []
    if nf:
        t = Tabla(nf[0], ["id", "norma", "registrada"], ["publicada", "aplica", "evaluacion", "responsable"], cols.get("regulatory"))
        if t.faltan:
            no_proc.append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        else:
            filas_n = [dict(f, cita=t.cita(f, docs)) for f in t.filas]
    vistos = {str(f["id"]).strip() for f in filas_n}
    for x in ficha.get("new_rules") or []:
        if str(x.get("id")) not in vistos:
            filas_n.append({"id": x.get("id"), "norma": x.get("rule"), "registrada": x.get("date"), "aplica": x.get("applies"),
                            "evaluacion": None, "responsable": None, "cita": {"archivo": x.get("source")}})
    for f in filas_n:
        reg = fecha(f.get("registrada"))
        nid = str(f["id"]).strip()
        normas.append({"id": nid, "norma": f["norma"], "registrada": iso(reg), "aplica": f.get("aplica"), "evaluada": bool(str(f.get("evaluacion") or "").strip())})
        if not str(f.get("evaluacion") or "").strip() and reg and (hoy - reg).days > umbral(cfg, "norm_assessment_days"):
            al.append(alerta("regulatory_change_unassessed", tx('{0} · {1}: registrada el {2}, lleva {3} días sin evaluación de impacto', nid, f['norma'], iso(reg), (hoy - reg).days),
                             f["cita"], responsable=f.get("responsable"), dias=(hoy - reg).days, clave=f"norma:{nid}"))
        if N.canon(f.get("aplica")) in SI and norm(nid) not in texto_matriz:
            al.append(alerta("applicable_norm_not_in_matrix", tx('{0} · {1}: aplica y ninguna obligación de la matriz la cita', nid, f['norma']),
                             f["cita"], clave=f"aplica:{nid}"))

    # El canal de denuncias: plazos, sin datos de quién denunció.
    casos = []
    cf = buscar(docs / "40-canal", "casos")
    if cf:
        t = Tabla(cf[0], ["id", "recibido"], ["respondido", "tipo", "estado"], cols.get("cases"))
        if t.faltan:
            no_proc.append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        else:
            plazo = umbral(cfg, "case_response_days")
            for f in t.filas:
                rec, res = fecha(f["recibido"]), fecha(f.get("respondido"))
                dias = ((res or hoy) - rec).days if rec else None
                casos.append({"id": f["id"], "tipo": f.get("tipo"), "recibido": iso(rec), "respondido": iso(res), "dias": dias})
                if rec and not res and dias > plazo:
                    al.append(alerta("report_case_overdue", tx('caso {0}: recibido el {1}, lleva {2} días sin respuesta y el plazo es de {3}', f['id'], iso(rec), dias, plazo),
                                     t.cita(f, docs), dias=dias, clave=f"caso:{f['id']}"))
    dec = ficha.get("declared") or {}
    if N.canon(dec.get("status")) in ("cumplido", "cumplida", "en_cumplimiento", "compliant", "sin_novedades") and al:
        al.append(alerta("declared_compliance_vs_evidence", tx('el informe declara el periodo {0} ({1}) y hay {2} señales abiertas que ese estado no explica', dec.get('status'), dec.get('source'), len(al)),
                         {"archivo": dec.get("source")}, clave="cumplimiento"))
    # La debida diligencia va después del estado declarado: ese informe habla de las obligaciones del periodo.
    dil = diligencia(cfg, hoy)
    al += dil.pop("alertas")
    no_proc += dil.pop("no_procesado")
    peso = {"alta": 3, "media": 2, "baja": 1}
    total = sum(peso.get(o["criticidad"], 2) for o in obligaciones)
    hecho = sum(peso.get(o["criticidad"], 2) for o in obligaciones if o["evidencia"])
    orden = {"vencida": 0, "cumplida sin evidencia": 1, "en plazo": 2, "cumplida con evidencia": 3}
    partes = {
        "compliance-status": {"obligaciones": sorted(obligaciones, key=lambda o: (CRITICIDAD.get(o["criticidad"], 2), orden[o["estado"]], o["limite"] or "9999", o["id"])),
                              "avance_con_evidencia_pct": redondo(100 * hecho / total) if total else None, "declarado": dec or None, "contratos": contratos},
        "policy-review": {"politicas": sorted(politicas, key=lambda x: x["proxima_revision"] or "9999")},
        "regulatory-watch": {"normas": normas},
        "reports-cases": {"casos": casos, "plazo": umbral(cfg, "case_response_days")},
        "due-diligence": dil,
    }
    plazo_casos = umbral(cfg, "case_response_days")
    vence = ([{"fecha": o["limite"], "que": f"{o['id']} · {o['obligacion']}", "caso": periodo, "estado": o["estado"],
               "responsable": o.get("responsable"), "comando": "compliance-status"}
              for o in obligaciones if o["limite"] and o["estado"] in ("vencida", "en plazo")]
             + [{"fecha": x["proxima_revision"], "que": tx('{0} · revisión de {1}', x['codigo'], x['politica']), "caso": periodo,
                 "estado": "vencida" if x["dias"] is not None and x["dias"] < 0 else "en plazo", "responsable": x.get("responsable"),
                 "comando": "policy-review"} for x in politicas if x["proxima_revision"] and x["dias"] is not None and x["dias"] <= 90]
             + [{"fecha": iso(fecha(x["recibido"]) + dt.timedelta(days=plazo_casos)), "que": tx('caso {0} · plazo de respuesta', x['id']),
                 "caso": periodo, "estado": "vencida" if x["dias"] is not None and x["dias"] > plazo_casos else "en plazo",
                 "responsable": None, "comando": "reports-cases"} for x in casos if x["recibido"] and not x["respondido"]])
    return {"agente": "constanza", "entidad": cfg.get("entity"), "periodo": periodo, "corte": iso(fin_de_mes(periodo)), "hoy": iso(hoy),
            "partes": partes, "alertas": ordenar(al), "no_procesado": no_proc, "record_issues": problemas, "preguntas": ficha.get("questions") or [],
            "vence": sorted(vence, key=lambda v: (v["fecha"], v["que"]))}


def revisar_ficha_cumplimiento(f: dict) -> list[str]:
    p = []
    d = f.get("declared")
    if d is not None and (not isinstance(d, dict) or not d.get("status") or not d.get("source")):
        p.append(tx('declared: lleva status, source y date, o no va'))
    for i, x in enumerate(f.get("new_rules") or []):
        if not x.get("id") or not x.get("source"):
            p.append(tx('new_rules[{0}]: cada norma lleva id, rule, date y source', i))
    for i, q in enumerate(f.get("questions") or []):
        if not q.get("question") or "answer" not in q:
            p.append(tx('questions[{0}]: lleva question y answer', i))
    return p


# ================================================================ Fidel · la contratación pública

# Las garantías que la ley de contratación pública mide: la de cumplimiento, como la llame cada país.
CUMPLIMIENTO = ("cumplimiento", "fiel_cumplimiento", "fiel_y_oportuno_cumplimiento", "cumprimento", "execucao", "garantia_de_execucao")


def contratacion_publica(cfg: dict, fichas: dict, hoy: dt.date, al: list) -> list[dict]:
    """Los contratos de una entidad pública contra la ley de contratación pública de su país, del
    registro de países (`contratacion_publica`, con su fuente en families/criterio-clo/fuentes.json):
    la publicación en el sistema nacional dentro del plazo, el mínimo de la garantía de cumplimiento
    —o su tope, en Brasil— y su entrega a tiempo. No opina: compara la ficha con la regla."""
    regla = N.PAISES[N.pais_de(cfg)].get("contratacion_publica") or {}
    pub, gar = regla.get("publicacion") or {}, regla.get("garantia") or {}
    umbral_gar = numero((cfg.get("public_procurement") or {}).get("guarantee_threshold"))
    feriados = set(cfg.get("holidays") or [])
    tol = umbral(cfg, "amount_tolerance")
    out = []
    for code, c in sorted(fichas.items()):
        p = c.get("public") or {}
        firmado = fecha(c.get("signed_on"))
        directa = N.canon(p.get("modality")) in ("directa", "contratacion_directa", "trato_directo", "adjudicacion_directa", "contratacao_direta")
        fila = {"codigo": code, "sistema": p.get("system") or regla.get("sistema"), "publicado": p.get("published_on"),
                "limite_publicacion": None, "garantia": None, "regla_garantia": None}
        # La publicación, donde la ley fija un plazo.
        if pub and firmado and (directa or not pub.get("solo_directa")):
            plazo = pub["plazo_directa"] if directa and pub.get("plazo_directa") else pub["plazo"]
            limite = dia_habil(firmado, plazo, feriados) if pub.get("dias") == "habiles" else firmado + dt.timedelta(days=plazo)
            fila["limite_publicacion"] = iso(limite)
            publicado = fecha(p.get("published_on"))
            cita = {"archivo": p.get("source") or c.get("source")}
            if publicado and publicado > limite:
                al.append(alerta("public_contract_not_published", tx('{0}: se publicó en {1} el {2}, y la ley pide hacerlo a más tardar el {3} ({4} días {5} desde la firma)', code, fila['sistema'], iso(publicado), iso(limite), plazo, 'hábiles' if pub.get('dias') == 'habiles' else 'naturales'),
                                 cita, dias=(publicado - limite).days, clave=f"publicacion:{code}"))
            elif not publicado and hoy > limite:
                al.append(alerta("public_contract_not_published", tx('{0}: no hay constancia de publicación en {1}, y la ley pedía hacerlo a más tardar el {2}', code, fila['sistema'], iso(limite)),
                                 cita, dias=(hoy - limite).days, clave=f"publicacion:{code}"))
        # La garantía de cumplimiento contra el mínimo, el tope o el plazo de entrega de la ley.
        g = next((x for x in c.get("guarantees_provided") or [] if N.canon(x.get("type")) in CUMPLIMIENTO), None)
        base = numero(c.get("value")) or 0.0
        monto = numero((g or {}).get("amount"))
        fila["garantia"] = redondo(monto) if monto is not None else None
        cita_g = {"archivo": (g or {}).get("source") or c.get("source")}
        aplica = not (gar.get("umbral") and umbral_gar is not None and base < umbral_gar)
        if gar.get("minimo") and aplica:
            minimo = base * gar["minimo"]
            fila["regla_garantia"] = tx('mínimo {0:g} % del valor: {1}', gar['minimo'] * 100, mon(minimo))
            if (monto or 0.0) < minimo - tol:
                al.append(alerta("public_guarantee_below_law", tx('{0}: la garantía de cumplimiento es de {1} y la ley pide al menos el {2:g} % del valor del contrato, {3}', code, mon(monto or 0.0), gar['minimo'] * 100, mon(minimo)),
                                 cita_g, minimo - (monto or 0.0), clave=f"garantia-ley:{code}"))
        if gar.get("exigida_desde") and base > gar["exigida_desde"] and not monto:
            fila["regla_garantia"] = tx('exigida desde {0}', mon(gar['exigida_desde']))
            al.append(alerta("public_guarantee_below_law", tx('{0}: no tiene garantía de cumplimiento, y la ley la exige en los contratos de más de {1}', code, mon(gar['exigida_desde'])),
                             cita_g, base, clave=f"garantia-ley:{code}"))
        if gar.get("maximo") and monto is not None:
            tope = base * (gar["maximo_justificado"] if (g or {}).get("justified") and gar.get("maximo_justificado") else gar["maximo"])
            fila["regla_garantia"] = tx('tope {0:g} % del valor, {1:g} % justificado: {2}', gar['maximo'] * 100, gar.get('maximo_justificado', gar['maximo']) * 100, mon(tope))
            if monto > tope + tol:
                al.append(alerta("public_guarantee_over_cap", tx('{0}: la garantía exigida es de {1} y la ley la limita a {2}', code, mon(monto), mon(tope)) + ("" if (g or {}).get("justified") else tx(', sin una justificación por la complejidad y los riesgos')),
                                 cita_g, monto - tope, clave=f"garantia-tope:{code}"))
        if gar.get("entrega") and firmado:
            habiles = gar.get("dias") == "habiles"
            limite_g = dia_habil(firmado, gar["entrega"], feriados) if habiles else firmado + dt.timedelta(days=gar["entrega"])
            fila["regla_garantia"] = tx('entregada a más tardar el {0}', iso(limite_g))
            entregada = fecha((g or {}).get("delivered_on"))
            if (entregada and entregada > limite_g) or (not entregada and hoy > limite_g):
                al.append(alerta("public_guarantee_late", tx('{0}: la garantía de cumplimiento ', code) + (tx('se entregó el {0}', iso(entregada)) if entregada else tx('no se ha entregado')) +
                                 tx(', y la ley pide entregarla a más tardar el {0}, {1} días {2} después de la firma', iso(limite_g), gar['entrega'], 'hábiles' if habiles else 'naturales'),
                                 cita_g, dias=((entregada or hoy) - limite_g).days, clave=f"garantia-entrega:{code}"))
        out.append(fila)
    return out


# ================================================================ el reporte

NOMBRE = {"fidel": "Fidel", "constanza": "Constanza"}
SENALES_DE = {
    "contract-register": {"register_mismatch", "register_differs_from_contract", "contract_expired_active", "public_contract_not_published"},
    "obligations-calendar": {"contract_expiring", "notice_deadline_near", "renewal_notice_missed", "contract_obligation_overdue"},
    "authority-check": {"signed_without_authority", "unsigned_contract", "counterparty_certificate_stale"},
    "contract-execution": {"payments_over_value", "payment_after_termination", "guarantee_missing", "guarantee_expires_early",
                           "public_guarantee_below_law", "public_guarantee_over_cap", "public_guarantee_late"},
    "compliance-status": {"compliance_obligation_overdue", "compliance_done_without_evidence", "compliance_evidence_stale",
                          "obligation_without_owner", "obligation_without_source", "declared_compliance_vs_evidence",
                          "contract_obligation_not_in_matrix"},
    "policy-review": {"policy_review_overdue"},
    "regulatory-watch": {"regulatory_change_unassessed", "applicable_norm_not_in_matrix"},
    "reports-cases": {"report_case_overdue"},
    "due-diligence": {"kyc_update_overdue", "screening_overdue", "pep_without_approval", "aml_alert_unattended"},
    "litigation-watch": {"litigation_deadline_missed", "litigation_deadline_near", "litigation_without_provision", "litigation_without_owner"},
    "board-minutes": {"minutes_without_quorum", "reform_not_registered"},
}


def reporte(r: dict, comando: str, version: str) -> str:
    alcance = tx('periodo {0}', r['periodo']) if r.get("periodo") else tx('al {0}', r.get('hoy'))
    return marco_reporte(r, comando, version, agente=NOMBRE.get(r.get("agente"), r.get("agente")), senales=SENALES_DE.get(comando),
                         alcance=alcance, cuerpo=_cuerpo, familia="criterio-clo")


def _cuerpo(r: dict, comando: str, p: dict | None) -> list[str]:
    l: list[str] = []
    if not p:
        return l
    if comando == "contract-register":
        l += [tx('| Contrato | Contraparte | Estado en el registro | Estado según sus fechas | Diferencias |'), "|---|---|---|---|---|"]
        l += [f"| {c['codigo']} | {c.get('contraparte') or '—'} | {c.get('estado_declarado') or '—'} | {c.get('estado_fechas') or '—'} | {'; '.join(c['diferencias']) or '—'} |" for c in p["contratos"]]
        l.append("")
    elif comando == "obligations-calendar":
        prox = [x for x in p["calendario"] if x["dias"] is not None and -30 <= x["dias"] <= 90]
        l += [tx('| Fecha | Contrato | Qué | Días | Evidencia |'), "|---|---|---|---|---|"]
        l += [f"| {x['fecha']} | {x['codigo']} | {x['que']} | {x['dias']} | {', '.join('`' + e + '`' for e in x.get('evidencia') or []) or '—'} |" for x in prox]
        l += ["", tx('Entre 30 días atrás y 90 adelante. La decisión de renovar o terminar es de una persona.'), ""]
    elif comando == "authority-check":
        l += [tx('| Contrato | Firmó por la entidad | Monto | Con facultad | Firma de las dos partes |'), "|---|---|---|---|---|"]
        l += [f"| {f['codigo']} | {f['firmantes']} | {_m(f['monto'])} | {'sí' if f['con_facultad'] else 'no'} | {'sí' if f['firmado_por_las_dos'] else 'no'} |" for f in p["firmas"]]
        l += ["", tx('Sin opinión sobre la validez del contrato ni de la firma: se compara con la matriz de atribuciones de la organización.'), ""]
    elif comando == "contract-execution":
        l += [tx('| Contrato | Valor con otrosíes | Pagado | Saldo | Último pago |'), "|---|---|---|---|---|"]
        l += [f"| {c['codigo']} | {_m(c['valor'])} | {_m(c['pagado'])} | {_m(c['saldo'])} | {c['ultimo_pago'] or '—'} |" for c in p["contratos"]]
        l.append("")
    elif comando == "compliance-status":
        dec = p.get("declarado") or {}
        l += [tx('**Estado declarado:** {0}', dec.get('status') or tx('nadie lo ha declarado')) + (f" (`{dec.get('source')}`)" if dec.get("source") else "") +
              tx(' · **Avance con evidencia:** {0} % (ponderado por criticidad)', _m(p.get('avance_con_evidencia_pct'))), "",
              tx('| Id | Obligación | Fuente | Responsable | Vence | Estado | Evidencia |'), "|---|---|---|---|---|---|---|"]
        l += [f"| {o['id']} | {o['obligacion']} | {o.get('fuente') or '—'} | {o.get('responsable') or '—'} | {o['limite'] or '—'} | {tv(o['estado'])} | {', '.join('`' + e + '`' for e in o['evidencia']) or '—'} |" for o in p["obligaciones"]]
        l.append("")
    elif comando == "policy-review":
        l += [tx('| Código | Política | Versión | Responsable | Próxima revisión | Días |'), "|---|---|---|---|---|---|"]
        l += [f"| {x['codigo']} | {x['politica']} | {x.get('version') or '—'} | {x.get('responsable') or '—'} | {x['proxima_revision'] or '—'} | {x['dias'] if x['dias'] is not None else '—'} |" for x in p["politicas"]]
        l.append("")
    elif comando == "regulatory-watch":
        l += [tx('| Id | Norma | Registrada | Aplica | Evaluada |'), "|---|---|---|---|---|"]
        l += [f"| {x['id']} | {x['norma']} | {x['registrada'] or '—'} | {x.get('aplica') or tx('por evaluar')} | {'sí' if x['evaluada'] else 'no'} |" for x in p["normas"]]
        l += ["", tx('Sin opinión sobre el alcance de ninguna norma: si aplica y qué exige lo decide la organización.'), ""]
    elif comando == "litigation-watch":
        if p["procesos"]:
            l += [tx('| Radicado | Despacho | Etapa | Calificación | Pretensión | Provisión | Próxima actuación | Fecha | Días | Responsable |'), "|---|---|---|---|---|---|---|---|---|---|"]
            l += [f"| {x['radicado']} | {x['despacho'] or '—'} | {x['etapa'] or '—'} | {x['calificacion'] or '—'} | {_m(x['pretension'])} | {_m(x['provision'])} | {x['proxima'] or '—'} | {x['fecha_proxima'] or '—'} | {x['dias'] if x['dias'] is not None else '—'} | {x['responsable'] or '—'} |"
                  for x in sorted(p["procesos"], key=lambda x: (x["dias"] if x["dias"] is not None else 9999))]
            l += ["", tx('Sin opinión jurídica: la calificación y la provisión son de quien lleva el proceso.'), ""]
        else:
            l += [tx('No hay procesos activos en `60-procesos/`.'), ""]
    elif comando == "board-minutes":
        if p["actas"]:
            l += [tx('| Acta | Órgano | Fecha | Quórum pedido | Asistencia | Decisión | Se inscribe | Inscrita |'), "|---|---|---|---|---|---|---|---|"]
            l += [f"| {x['acta']} | {x['organo'] or '—'} | {x['fecha'] or '—'} | {_m(x['quorum_requerido'])} | {_m(x['asistencia'])} | {x['decision'] or '—'} | {'sí' if x['inscribe'] else 'no'} | {x['inscrita'] or '—'} |" for x in p["actas"]]
            l.append("")
        else:
            l += [tx('No hay actas en `70-societario/`.'), ""]
    elif comando == "due-diligence":
        l += [tx('**Terceros:** {0}', p['terceros']) + (" (" + ", ".join(f"{k}: {v}" for k, v in sorted(p["por_riesgo"].items())) + ")" if p["por_riesgo"] else "")
              + tx(' · **Personas expuestas políticamente:** {0} · **Alertas abiertas:** {1}', p['pep'], p['alertas_abiertas']), "",
              tx('Sin opinión jurídica ni calificación del tercero: los plazos son los que fijó la organización, y la decisión de vincular, mantener o reportar es de la persona.'), ""]
    elif comando == "reports-cases":
        l += [tx('| Caso | Tipo | Recibido | Respondido | Días |'), "|---|---|---|---|---|"]
        l += [f"| {x['id']} | {x.get('tipo') or '—'} | {x['recibido'] or '—'} | {x['respondido'] or 'abierto'} | {x['dias'] if x['dias'] is not None else '—'} |" for x in p["casos"]]
        l += ["", tx('Plazo de respuesta configurado: {0} días. Sin datos de quién denunció.', p['plazo']), ""]
    return l


# ================================================================ cuándo toca qué

def despertar(cfg: dict, rol: str, hoy: dt.date) -> dict:
    corr = registro_corridas(cfg["_estado"])
    ultima = lambda que: max((fecha(c["fecha"]) for c in corr if c["comando"] == que), default=None)  # noqa: E731
    toca, motivo = [], []
    if rol == "fidel":
        r = fidel(cfg, hoy)
        urgentes = [a for a in r["alertas"] if a["signal"] in ("notice_deadline_near", "renewal_notice_missed", "contract_expiring", "contract_obligation_overdue")]
        if urgentes and ultima("obligations-calendar") != hoy:
            toca.append("obligations-calendar")
            motivo.append(tx('{0} vencimientos, preavisos u obligaciones en la ventana', len(urgentes)))
        u = ultima("contract-scan")
        if not u or (hoy - u).days >= 7:
            toca.insert(0, "contract-scan")
            motivo.append(tx('una vez por semana se procesan los contratos'))
    else:
        periodo = cfg.get("period")
        r = constanza(cfg, periodo, hoy) if periodo else {"partes": {}}
        cerca = [o for o in (r["partes"].get("compliance-status") or {}).get("obligaciones", []) if o["estado"] in ("en plazo", "vencida") and o["limite"] and (fecha(o["limite"]) - hoy).days <= 7]
        if cerca and ultima("compliance-status") != hoy:
            toca.append("compliance-status")
            motivo.append(tx('{0} obligaciones vencen en los próximos siete días o ya vencieron', len(cerca)))
        u = ultima("compliance-scan")
        if not u or (hoy - u).days >= 7:
            toca.insert(0, "compliance-scan")
            motivo.append(tx('una vez por semana se procesa la carpeta'))
    return {"toca": toca, "motivo": motivo, "hoy": iso(hoy), "callado": not toca}


# ================================================================ la línea de comandos

def _rol() -> str:
    return "constanza" if N.plugin(AQUI)["name"] == "criterio-compliance" else "fidel"


def calcular(cfg: dict, rol: str, a) -> tuple[dict, Path]:
    hoy = _hoy(a)
    if rol == "fidel":
        r = fidel(cfg, hoy)
        destino = cfg["_estado"] / "contratos" / "resultados.json"
    else:
        periodo = a.period or cfg.get("period")
        if not periodo:
            raise SystemExit(tx('falta el periodo: --period AAAA-MM o `period` en la configuración'))
        r = constanza(cfg, periodo, hoy)
        destino = cfg["_estado"] / "cumplimiento" / periodo / "resultados.json"
    escribir_json(destino, r)
    return r, destino


def main() -> int:
    ap = N.argumentos(tx('El motor de Fidel y Constanza.'))
    ap.add_argument("action", choices=["init", "config", "terminos", "aceptar", "inventario", "convertir",
                                       "compute", "reporte", "despertar", "responder", "corrida", "buscar-raiz", "marcar-raiz", "arranque", "dejar-listo", "selftest"])
    a = ap.parse_args()
    if a.action == "selftest":
        return selftest()
    return N.despachar(a, ap, aqui=AQUI, rol=_rol(), estructura_json=ESTRUCTURA, subcarpetas=("contratos", "cumplimiento"),
                       revisar_config=revisar_config, calcular=calcular, reporte=reporte, despertar=despertar)


# ================================================================ la prueba del motor

def selftest() -> int:
    fallas = []

    def ok(nombre, obtenido, esperado):
        if obtenido == esperado:
            print(f"  ok  {nombre}")
        else:
            fallas.append(nombre)
            print(f"  FALLA  {nombre}: {obtenido!r} en lugar de {esperado!r}")

    hoy = dt.date(2026, 10, 6)
    ok("un país fuera del registro se rechaza", bool(N.revisar_pais({"country": "XX"})), True)
    ok("los países del registro pasan", [c for c in N.PAISES if N.revisar_pais({"country": c})], [])
    # La contratación pública, contra la ley de cada país del registro.
    def pub(pais, ficha, umbral_=None):
        al_ = []
        cfg_ = {"entity": {"country": pais}, "public_procurement": {"public": True, "guarantee_threshold": umbral_}}
        contratacion_publica(cfg_, {ficha["code"]: ficha}, hoy, al_)
        return sorted(x["signal"] for x in al_)
    base_ = {"code": "CTR-9", "value": 100_000, "signed_on": "2026-09-01"}
    gar_ = lambda m, **k: [dict({"type": "cumplimiento", "amount": m, "source": "p.md"}, **k)]  # noqa: E731
    ok("Colombia: publicado al tercer día hábil y garantía del 10 %, sin señal",
       pub("CO", dict(base_, public={"published_on": "2026-09-04"}, guarantees_provided=gar_(10_000))), [])
    ok("Colombia: publicado al cuarto día hábil y garantía del 8 %: las dos",
       pub("CO", dict(base_, public={"published_on": "2026-09-07"}, guarantees_provided=gar_(8_000))),
       ["public_contract_not_published", "public_guarantee_below_law"])
    ok("Colombia: sin constancia de publicación pasado el plazo",
       pub("CO", dict(base_, guarantees_provided=gar_(10_000))), ["public_contract_not_published"])
    ok("Ecuador: bajo el umbral de la configuración, el 5 % no se exige",
       pub("EC", dict(base_, guarantees_provided=gar_(1_000)), umbral_=200_000), [])
    ok("Ecuador: sobre el umbral, un 3 % no alcanza",
       pub("EC", dict(base_, guarantees_provided=gar_(3_000)), umbral_=50_000), ["public_guarantee_below_law"])
    ok("Chile: trato directo publicado al día siguiente, sin señal; dos días después, sí",
       [pub("CL", dict(base_, public={"modality": "trato directo", "published_on": f}, guarantees_provided=gar_(5_000))) for f in ("2026-09-02", "2026-09-03")],
       [[], ["public_contract_not_published"]])
    ok("Chile: una licitación no tiene plazo de publicación en días",
       pub("CL", dict(base_, public={"modality": "licitación"}, guarantees_provided=gar_(5_000))), [])
    ok("México: la garantía entregada a los diez días naturales, sin señal; a los once, sí",
       [pub("MX", dict(base_, guarantees_provided=gar_(10_000, delivered_on=f))) for f in ("2026-09-11", "2026-09-12")],
       [[], ["public_guarantee_late"]])
    ok("Brasil: divulgado en el día hábil 20 con garantía del 5 %, sin señal",
       pub("BR", dict(base_, public={"modality": "licitação", "published_on": "2026-09-29"}, guarantees_provided=gar_(5_000))), [])
    ok("Brasil: contratación directa divulgada en el día hábil 11, y una garantía del 8 % sin justificar",
       pub("BR", dict(base_, public={"modality": "contratação direta", "published_on": "2026-09-16"}, guarantees_provided=gar_(8_000))),
       ["public_contract_not_published", "public_guarantee_over_cap"])
    ok("Argentina: el 10 % entregado al quinto día hábil, sin señal; un 8 % al sexto, las dos",
       [pub("AR", dict(base_, guarantees_provided=gar_(m, delivered_on=f))) for m, f in ((10_000, "2026-09-08"), (8_000, "2026-09-09"))],
       [[], ["public_guarantee_below_law", "public_guarantee_late"]])
    ok("Panamá: sobre B/.50.000 sin fianza, la señal; con fianza de cualquier monto, o bajo el umbral, no",
       [pub("PA", dict(base_, guarantees_provided=[])), pub("PA", dict(base_, guarantees_provided=gar_(5_000))),
        pub("PA", dict(base_, value=40_000, guarantees_provided=[]))],
       [["public_guarantee_below_law"], [], []])
    ok("Costa Rica: el 5 % y el 10 % pasan; el 3 % queda bajo el mínimo y el 12 % sobre el tope (Ley 9986, art. 44)",
       [pub("CR", dict(base_, guarantees_provided=gar_(m))) for m in (5_000, 10_000, 3_000, 12_000)],
       [[], [], ["public_guarantee_below_law"], ["public_guarantee_over_cap"]])
    ok("Honduras: el 15 % pasa, y uno mayor también; el 10 % queda bajo el mínimo (Decreto 74-2001, art. 100)",
       [pub("HN", dict(base_, guarantees_provided=gar_(m))) for m in (15_000, 20_000, 10_000)],
       [[], [], ["public_guarantee_below_law"]])
    ok("Paraguay: el 5 % y el 10 % pasan; el 3 % queda bajo el mínimo y el 12 % sobre el tope (Ley 7021/2022, art. 71)",
       [pub("PY", dict(base_, guarantees_provided=gar_(m))) for m in (5_000, 10_000, 3_000, 12_000)],
       [[], [], ["public_guarantee_below_law"], ["public_guarantee_over_cap"]])
    ok("Guatemala: el 10 % pasa, y uno mayor también; el 8 % queda bajo el mínimo (AG 122-2016, art. 55)",
       [pub("GT", dict(base_, guarantees_provided=gar_(m))) for m in (10_000, 15_000, 8_000)],
       [[], [], ["public_guarantee_below_law"]])
    ok("Brasil: el 8 % justificado está dentro del tope del 10 %",
       pub("BR", dict(base_, public={"modality": "licitação", "published_on": "2026-09-10"}, guarantees_provided=gar_(8_000, justified=True))), [])
    ok("sumar meses al fin de mes", sumar_meses(dt.date(2026, 1, 31), 1), dt.date(2026, 2, 28))
    ok("día 15 del mes siguiente", _limite_obligacion("día 15", "2026-09", set()), dt.date(2026, 10, 15))
    ok("D+5 en días hábiles", _limite_obligacion("D+5", "2026-09", set()), dt.date(2026, 10, 7))
    ok("periodos de una ventana trimestral", _periodos_hasta("2026-02", 3), ["2026-02", "2026-01", "2025-12"])
    c = {"code": "CTR-1", "end": "2026-10-31", "auto_renewal": True, "amendments": [{"new_end": "2026-12-31", "signed": True}]}
    ok("la terminación la cambia el otrosí firmado", fin_documentado(c), dt.date(2026, 12, 31))
    base_c = {"code": "CTR-2", "start": "2025-01-01", "end": "2027-06-30", "value": 1, "signed_by_both": True, "source": "c.md",
              "amendments": [{"date": "2026-05-15", "new_end": "2027-12-31", "signed": True}]}
    ok("la obligación atada a la terminación que no siguió al otrosí se dice",
       len(revisar_ficha_contrato(dict(base_c, obligations=[{"id": "OBL-2", "due": "2027-06-30", "source": "c.md"}]))), 1)
    ok("la que ya vence en la terminación vigente pasa",
       revisar_ficha_contrato(dict(base_c, obligations=[{"id": "OBL-2", "due": "2027-12-31", "source": "c.md"}])), [])
    ok("con renovación automática se prorroga", fin_efectivo(dict(c, end="2026-01-31", amendments=[]), hoy, {}), dt.date(2027, 1, 31))
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        docs, est = t / "legal" / "e1", t / "estado" / "e1"
        _csv(docs / "00-referencia" / "matriz-atribuciones.csv", [["nombre", "cargo", "tipo", "monto_maximo"], ["Ana Gil", "Gerente", "todos", "100000"]])
        _csv(docs / "10-registro" / "registro-contratos.csv", [["codigo", "contraparte", "valor", "inicio", "terminacion", "estado"],
                                                               ["CTR-1", "Proveedor", "150000", "2026-01-01", "2026-10-20", "vigente"]])
        _csv(docs / "10-registro" / "pagos-2026-09.csv", [["contrato", "fecha", "valor"], ["CTR-1", "2026-09-10", "160000"]])
        (docs / "contratos" / "CTR-1-proveedor" / "10-contrato").mkdir(parents=True)
        (docs / "contratos" / "CTR-1-proveedor" / "10-contrato" / "contrato.md").write_text("contrato", encoding="utf-8")
        escribir_json(est / "contratos" / "CTR-1.json", {"code": "CTR-1", "value": 150000, "start": "2026-01-01", "end": "2026-10-20", "signed_on": "2025-12-20",
                                                         "signed_by_both": True, "source": "contratos/CTR-1-proveedor/10-contrato/contrato.md",
                                                         "signatories": [{"name": "Ana Gil", "party": "entidad"}],
                                                         "guarantees_required": [{"type": "cumplimiento", "months_after_end": 4}]})
        cfg = {"entity": {"id": "1", "name": "Prueba", "country": "CO"}, "_docs": docs, "_estado": est}
        r = fidel(cfg, hoy)
        ok("las señales de un contrato con todo mal, y ninguna otra",
           sorted((a["signal"], a["key"]) for a in r["alertas"]),
           [("contract_expiring", "vence:CTR-1"), ("guarantee_missing", "garantia:CTR-1:cumplimiento"),
            ("payments_over_value", "pagos:CTR-1"), ("signed_without_authority", "firma:CTR-1")])
        ok("la ficha está completa", r["record_issues"], [])
        md = reporte(r, "contract-execution", "0.0.0")
        ok("el reporte sigue el orden común", [x for x in md.splitlines() if x.startswith("## ")],
           ["## Lo que hay que atender", "## El resultado", "## Lo que no se pudo procesar", "## Las preguntas que hizo", "## Fuentes"])
        _csv(docs / "00-referencia" / "matriz-obligaciones.csv", [["id", "obligacion", "fuente", "responsable", "periodicidad", "dia_limite", "criticidad", "estado"],
                                                                  ["OB-1", "Reporte mensual", "Política P-1", "Luis", "mensual", "día 5", "alta", ""],
                                                                  ["OB-2", "Reporte trimestral", "", "", "trimestral", "día 20", "media", "cumplida"]])
        (docs / "cumplimiento-2026-09" / "10-evidencias").mkdir(parents=True)
        cfg["period"] = "2026-09"
        r = constanza(cfg, "2026-09", hoy)
        ok("cumplimiento: vencida, cumplida sin evidencia, sin responsable y sin fuente",
           sorted((a["signal"], a["key"]) for a in r["alertas"]),
           [("compliance_done_without_evidence", "oblig:OB-2"), ("compliance_obligation_overdue", "oblig:OB-1"),
            ("obligation_without_owner", "duenio:OB-2"), ("obligation_without_source", "fuente:OB-2")])
        # El contrato de estado común (ADR 0010): la corrida en el formato que sirve Rostrum, y las peticiones.
        ok("lo que vence lo calcula el motor, sin lo que ya tiene evidencia",
           [v["que"] for v in r["vence"]][:1], ["OB-1 · Reporte mensual"])
        (t / "salida.md").write_text("lo que se mostró", encoding="utf-8")
        reg = N.corrida(est, "compliance-status", t / "salida.md", "2026-09", None, hoy, r, "0.0.0")
        c = leer_json(est / "corridas.json", [])[-1]
        ok("la corrida queda en el formato común, con sus hallazgos por caso",
           (reg["id"], c["que"], c["hallazgos"], sorted(c["por_caso"]), c["salida"]),
           ("2026-10-06-compliance-status-1", "compliance-status", 4, ["2026-09"], True))
        ok("y el registro la lee para saber qué toca", N.registro_corridas(est)[-1]["comando"], "compliance-status")
        escribir_json(est / "peticiones" / "p1.json", {"id": "p1", "texto": "¿por qué vence OB-1?", "respondida": None})
        ok("la petición abierta se ve", [p["id"] for p in N.peticiones_abiertas(est)], ["p1"])
        N.responder_peticion(est, "p1", hoy)
        ok("y respondida ya no", N.peticiones_abiertas(est), [])
    # Fidel · los procesos y las actas.
    import tempfile as _tfp
    with _tfp.TemporaryDirectory() as tp_:
        dp = Path(tp_)
        _csv(dp / "60-procesos" / "procesos.csv", [["radicado", "despacho", "etapa", "calificacion", "provision", "pretension", "proxima_actuacion", "fecha_proxima", "responsable"],
             ["2025-001", "Juzgado 1", "pruebas", "probable", "", "100", "Audiencia", "2026-11-20", "Ana Gil"],
             ["2025-002", "Juzgado 2", "alegatos", "posible", "", "50", "Alegatos", "2026-12-10", ""],
             ["2025-003", "Juzgado 3", "archivado", "probable", "", "50", "—", "2026-01-01", "Ana Gil"],
             ["2025-004", "Juzgado 4", "pruebas", "probable", "30", "80", "Peritaje", "2027-03-01", "Luis Paz"]])
        _csv(dp / "70-societario" / "actas.csv", [["acta", "organo", "fecha", "quorum_requerido", "asistencia", "decision", "requiere_inscripcion", "inscrita"],
             ["A-10", "Asamblea", "2026-09-01", "51", "45", "Reforma de estatutos", "sí", ""], ["A-11", "Junta", "2026-10-15", "60", "80", "Nombramiento", "sí", "2026-10-20"]])
        cfgp = {"_docs": dp}
        rp_, ra_ = procesos(cfgp, dt.date(2026, 12, 1)), actas(cfgp, dt.date(2026, 12, 1))
        ok("procesos: la actuación vencida, la próxima, el probable sin provisión y el que no tiene abogado; el archivado no cuenta",
           sorted((a["signal"], a["key"]) for a in rp_["alertas"]),
           [("litigation_deadline_missed", "proceso:2025001:vencida"), ("litigation_deadline_near", "proceso:2025002:proxima"),
            ("litigation_without_owner", "proceso:2025002:responsable"), ("litigation_without_provision", "proceso:2025001:provision")])
        ok("actas: la que decidió sin quórum y la reforma sin inscribir", sorted((a["signal"], a["key"]) for a in ra_["alertas"]),
           [("minutes_without_quorum", "acta:A10:quorum"), ("reform_not_registered", "acta:A10:inscripcion")])
    # Constanza · la debida diligencia.
    import tempfile as _tfd
    with _tfd.TemporaryDirectory() as td:
        dd_ = Path(td) / "50-diligencia"
        _csv(dd_ / "terceros.csv", [["tercero", "nombre", "tipo", "riesgo", "actualizacion", "consulta_listas", "pep", "aprobado_pep"],
             ["900", "Cliente A", "cliente", "alto", "2025-06-30", "2026-11-20", "no", ""], ["901", "Cliente B", "cliente", "bajo", "2025-06-30", "2026-11-20", "no", ""],
             ["902", "Proveedor C", "proveedor", "medio", "2026-01-10", "2026-01-10", "sí", ""], ["903", "Cliente D", "cliente", "medio", "2026-01-10", "", "sí", "Junta 2026-02"]])
        _csv(dd_ / "alertas.csv", [["id", "tercero", "fecha", "estado", "gestion"], ["AL-1", "900", "2026-10-01", "abierta", ""],
             ["AL-2", "901", "2026-10-01", "abierta", "Llamada al cliente"], ["AL-3", "902", "2026-11-25", "abierta", ""], ["AL-4", "903", "2026-09-01", "cerrada", ""]])
        rd = diligencia({"_docs": Path(td), "due_diligence": {"update_months": {"alto": 12, "medio": 24, "bajo": 36}, "screening_days": 90, "alert_days": 30}}, dt.date(2026, 12, 1))
        ok("debida diligencia: actualización vencida, listas viejas o sin consulta, PEP sin aprobación y alerta sin gestión",
           sorted((a["signal"], a["key"]) for a in rd["alertas"]),
           [("aml_alert_unattended", "alerta:AL1"), ("kyc_update_overdue", "actualizacion:900"), ("pep_without_approval", "pep:902"),
            ("screening_overdue", "listas:902"), ("screening_overdue", "listas:903")])
    print(f"\n{'OK' if not fallas else str(len(fallas)) + ' FALLAS'}")
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main())
