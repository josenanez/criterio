#!/usr/bin/env python3
# ─────────────────────────────────────────────────────────────────────────────
# COPIA. No se edita aquí.
#
# La fuente es plugins/criterio-risk-appetite/scripts/riesgos.py. Este archivo lo escribe
# scripts/sincronizar.py, y tests/coherencia.py falla si las dos versiones se
# separan. Se copia en vez de importarse porque un plugin instalado tiene que
# correr solo: un import a la ruta del otro plugin funciona en el repositorio y
# falla en el equipo de quien lo instaló.
# ─────────────────────────────────────────────────────────────────────────────
# -*- coding: utf-8 -*-
"""El motor de la familia CRO: lo que calcula el código para Severo y Casandra.

    python3 riesgos.py <acción> [opciones]       python3 riesgos.py --help

Severo (criterio-risk-appetite) procesa el apetito por riesgo: cada exposición que reportan las áreas
contra su límite, cada límite contra su dueño y su fecha de revisión, cada reporte contra el plazo del
marco, cada riesgo alto o crítico de la matriz contra su límite o su indicador, y la declaración de
apetito contra la revisión de la junta. Casandra (criterio-risk-events), los indicadores y los eventos:
cada indicador clave de riesgo contra sus umbrales y su acción, y cada evento de pérdida contra su causa,
su monto, su proceso, su plazo de registro, su repetición y su riesgo en la matriz. Los dos comparten
este motor, que vive en criterio-risk-appetite y se copia al otro con scripts/sincronizar.py, y el
núcleo común de las familias (`nucleo.py`).

**El modelo de lenguaje (LLM) extrae; este archivo calcula.** Las tablas —la matriz de riesgos, los
límites, los indicadores con sus umbrales, la exposición de cada periodo, los planes de acción, los
valores y las acciones de los indicadores, y la base de eventos de pérdida— las procesa el código. Lo que
solo trae un documento escrito —la fecha en que la junta revisó la declaración de apetito, los excesos
que aprobó el comité y las acciones sobre un indicador que quedaron en un acta— lo extrae el agente a su
ficha, con la cita, y el código lo cruza.

**Nunca fija ni cambia un límite, nunca aprueba un exceso ni acepta un riesgo, y nunca calcula capital,
valor en riesgo ni pérdida esperada** (decisión 0035): procesa las cifras que reportan las áreas y los
modelos de la organización. **El apetito, los límites, los umbrales y los plazos los fija la
organización** en su marco de apetito: el código calcula y la persona decide.

Librería estándar, sin dependencias.
"""
from __future__ import annotations

import calendar
import datetime as dt
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import nucleo as N  # noqa: E402
from nucleo import tx, tv  # noqa: E402,F401
from nucleo import (  # noqa: E402
    _hoy, _xlsx, alerta, escribir_json, fecha, filas_de, iso, leer_json, marco_reporte, norm, numero, ordenar,
    registro_corridas, rel,
)

ESTRUCTURA = AQUI / "estructura.json"
SUB = {"severo": "apetito", "casandra": "eventos"}
NOMBRE = {"severo": "Severo", "casandra": "Casandra"}
ALTOS = {"alto", "alta", "critico", "critica", "extremo", "extrema", "muy_alto", "muy_alta", "high", "critical", "very_high", "extreme"}
MINIMO = {"minimo", "min", "minimum", "piso", "floor", "menor"}
# El sentido escrito con un operador («>=»: la exposición no puede bajar de ahí) se pierde al normalizar.
OPERADOR_MINIMO = (">=", "≥", ">", "=>")


def _es_minimo(sentido) -> bool:
    return norm(sentido) in MINIMO or str(sentido or "").strip() in OPERADOR_MINIMO
# La norma de cada país sobre el apetito y la gestión integral de riesgos, en las entidades vigiladas
# (fuentes.json de la familia): solo se cita la del país de la entidad.
REGULADOR = {"CO": "F-10", "PE": "F-11", "BR": "F-12"}


# ================================================================ las tablas

MONEDA_AL_FINAL = re.compile(r"_(ars|bob|brl|clp|cop|crc|dop|eur|gtq|hnl|mxn|nio|pab|pen|pyg|usd|uyu|ves)$")


class Hoja:
    """Una tabla con sus columnas canónicas, por su cabecera o por el mapeo de la configuración, y la
    fila de origen de cada dato para citarla."""

    def __init__(self, ruta: Path, requeridas: list[str], opcionales: list[str], alias: dict, columnas: dict | None = None):
        self.ruta, self.faltan, self.filas, self.mapa = ruta, [], [], {}
        filas = filas_de(ruta)
        fijas = {k: norm(v) for k, v in (columnas or {}).items() if v}
        cand = {c: ([fijas[c]] if c in fijas else [norm(x) for x in alias.get(c, [c])]) for c in list(requeridas) + list(opcionales)}
        if not filas:
            self.faltan = list(requeridas)
            return
        inicio = 0
        for i, f in enumerate(filas[:15]):
            if any(set(cand[c]) & {norm(x) for x in f} for c in requeridas):
                inicio = i
                break
        cab = [norm(x) for x in filas[inicio]]
        # «Monto pérdida (ARS)»: la moneda entre paréntesis no cambia la columna.
        sin_moneda = [MONEDA_AL_FINAL.sub("", c) for c in cab]
        for campo, cs in cand.items():
            for c in cs:
                i = cab.index(c) if c in cab else (sin_moneda.index(c) if c in sin_moneda else None)
                if i is not None and i not in self.mapa.values():
                    self.mapa[campo] = i
                    break
        self.faltan = [c for c in requeridas if c not in self.mapa]
        if self.faltan:
            return
        for k, f in enumerate(filas[inicio + 1:], start=inicio + 2):
            if not any(str(x).strip() for x in f):
                continue
            d = {c: (str(f[i]).strip() if i < len(f) and f[i] is not None else "") for c, i in self.mapa.items()}
            if not all(d.get(c) for c in requeridas):
                continue
            d["_fila"] = k
            self.filas.append(d)

    def cita(self, x: dict, docs: Path) -> dict:
        return {"archivo": rel(self.ruta, docs), "fila": x.get("_fila")}


def hallar(carpeta: Path, *patrones: str) -> list[Path]:
    """Las tablas de una carpeta cuyo nombre lleva alguno de los patrones."""
    if not carpeta.is_dir():
        return []
    return sorted(p for p in carpeta.rglob("*") if p.is_file() and p.suffix.lower() in (".csv", ".xlsx")
                  and not p.name.startswith((".", "~$")) and any(x in norm(p.stem) for x in patrones))


ALIAS = {
    "matriz": {"riesgo": ["riesgo", "id_riesgo", "riesgo_id", "codigo", "id", "risk_id", "risk", "risco"],
               "nombre": ["nombre", "descripcion", "nombre_del_riesgo", "descripcion_del_riesgo", "name", "description", "nome"],
               "calificacion": ["calificacion_residual", "calificacion", "nivel", "riesgo_residual", "nivel_residual", "severidad", "rating", "residual_rating", "level", "classificacao", "nivel_de_risco"],
               "proceso": ["proceso", "area", "proceso_unidad", "process", "processo"],
               "dueno": ["dueno", "dueno_del_riesgo", "dueno_riesgo", "responsable", "propietario", "owner", "risk_owner", "responsavel"],
               # La matriz que trae el límite y el indicador de cada riesgo (cuentan si existen en el marco).
               "limite_asociado": ["limite_id", "limite_asociado", "limite_asociado_id", "limite_relacionado", "associated_limit", "linked_limit", "limite_associado"],
               "kri_asociado": ["kri_id", "kri_asociado", "kri_asociado_id", "indicador_asociado", "associated_kri", "linked_kri", "kri_associado"]},
    "limites": {"limite": ["limite", "id_limite", "limite_id", "codigo", "codigo_id", "id", "limit_id", "limit"],
                "valor": ["valor_del_limite", "valor_limite", "nivel_del_limite", "maximo", "limit_value", "valor_do_limite", "valor", "value"],
                "riesgo": ["riesgo", "riesgo_id", "id_riesgo", "riesgo_asociado", "riesgo_indicador_asociado", "risk_id", "risk", "risco"],
                "metrica": ["metrica", "indicador", "medida", "nombre_del_limite", "nombre", "metric", "limit_name"],
                "sentido": ["sentido", "tipo", "tipo_de_limite", "direccion", "direccion_limite", "operador", "direction", "operator", "type"],
                "dueno": ["dueno", "responsable", "propietario", "owner", "responsavel"],
                "revision": ["proxima_revision", "fecha_de_revision", "revision", "next_review", "review_date", "proxima_revisao", "data_de_revisao"],
                # La fecha de la última revisión, cuando el marco no trae la próxima: vence a los meses del marco.
                "ultima_revision": ["fecha_ultima_revision", "fecha_de_ultima_revision", "ultima_revision", "last_review", "last_review_date",
                                    "data_da_ultima_revisao", "ultima_revisao"],
                "unidad": ["unidad", "unidad_de_medida", "unit", "unit_of_measure", "unidade"],
                # Límites e indicadores en un solo catálogo, con una columna que dice cuál es cada fila.
                "clase": ["tipo_de_fila", "clase", "tipo_registro", "tipo"]},
    "indicadores": {"indicador": ["indicador", "id_indicador", "kri", "id_kri", "kri_id", "codigo", "codigo_id", "id", "indicator"],
                    "clase": ["tipo_de_fila", "clase", "tipo_registro", "tipo"],
                    "nombre": ["nombre", "descripcion", "nombre_kri", "nombre_del_indicador", "name", "description", "nome"],
                    "riesgo": ["riesgo", "riesgo_id", "id_riesgo", "riesgo_asociado", "risk_id", "risk", "risco"],
                    "alerta": ["umbral_de_alerta", "umbral_alerta", "alerta", "amber", "warning_threshold", "limiar_de_alerta"],
                    "limite": ["umbral_de_limite", "umbral_limite", "limite", "red", "limit_threshold", "limiar_de_limite",
                               # El catálogo que trae límites e indicadores juntos: el umbral de límite del indicador es el valor del límite.
                               "valor_limite", "valor_del_limite"],
                    "sentido": ["sentido", "direccion", "direction"],
                    "dueno": ["dueno", "responsable", "owner", "responsavel"]},
    "exposicion": {"limite": ["limite", "id_limite", "limite_id", "codigo", "limit_id", "limit"],
                   "valor": ["exposicion", "valor", "valor_reportado", "valor_medido", "valor_expuesto", "exposicion_reportada", "exposicion_actual", "exposure", "value", "measured_value", "exposicao"],
                   "periodo": ["periodo", "corte", "fecha_de_corte", "fecha_corte", "corte_trimestre", "mes", "period", "as_of", "data_de_corte"],
                   "reporte": ["fecha_de_reporte", "fecha_reporte", "reportado_el", "reported_on", "report_date", "data_do_reporte", "data_de_reporte"],
                   "area": ["area", "reporta", "area_que_reporta", "unidad", "business_unit"]},
    "planes": {"limite": ["limite", "id_limite", "limite_id", "limit_id", "limit"],
               "id": ["id_plan", "plan_id", "codigo_plan", "id_do_plano", "id_plan_exceso", "id_del_plan", "plan_accion_id"],
               "plan": ["plan", "plan_de_accion", "descripcion_del_plan_de_accion", "descripcion", "accion", "action_plan", "action", "plano_de_acao", "plano", "acao"],
               "responsable": ["responsable", "dueno", "owner", "responsavel"],
               "fecha": ["fecha_compromiso", "fecha_comprometida", "fecha_comprometida_plan", "fecha", "vence", "due_date", "data_compromisso", "prazo"],
               # El exceso al que responde el plan, su estado y quién lo aprobó, si la tabla los trae.
               # En la tabla de exposición con sus planes, el exceso es el del corte de la fila.
               "exceso": ["fecha_corte_exceso", "fecha_del_exceso", "fecha_exceso", "breach_date", "data_do_excesso", "fecha_corte", "fecha_de_corte"],
               "estado": ["estado_plan", "estado_del_plan", "estado", "status", "situacion", "situacao"],
               "aprobacion": ["aprobado_por", "aprobador", "aprobador_del_exceso_dispensa", "aprobacion", "approved_by", "aprovado_por"]},
    "valores": {"indicador": ["indicador", "id_indicador", "kri", "kri_id", "indicator"],
                "valor": ["valor", "valor_medido", "valor_registrado", "resultado", "value", "measured_value"],
                "periodo": ["periodo", "fecha_corte", "mes", "corte", "periodo_corte", "period"]},
    "acciones": {"indicador": ["indicador", "id_indicador", "kri", "kri_id", "indicator"],
                 "accion": ["accion", "accion_registrada", "accion_acordada", "plan", "action", "acao", "acao_registrada"],
                 "periodo": ["periodo", "fecha_corte", "mes", "periodo_corte", "period"],
                 "responsable": ["responsable", "dueno", "owner", "responsavel"]},
    "eventos": {"evento": ["evento", "id_evento", "evento_id", "codigo", "id", "event_id", "event"],
                "ocurrencia": ["fecha_de_ocurrencia", "fecha_ocurrencia", "ocurrencia", "occurrence_date", "data_de_ocorrencia"],
                "descubrimiento": ["fecha_de_descubrimiento", "fecha_descubrimiento", "descubrimiento", "discovery_date", "data_de_descoberta"],
                "registro": ["fecha_de_registro", "fecha_registro", "registro", "registered_on", "registration_date", "data_de_registro"],
                "proceso": ["proceso", "area", "process", "processo"],
                "tipo": ["tipo", "tipo_de_evento", "tipo_de_evento_basilea", "tipo_evento_basilea", "categoria_basilea", "tipo_basilea", "clase_basilea", "categoria",
                         "event_type", "basel_event_type", "type"],
                "causa": ["causa", "causa_raiz", "categoria_causa", "cause", "root_cause"],
                "monto": ["monto", "monto_perdida_bruta", "perdida", "monto_de_perdida", "monto_perdida", "monto_de_la_perdida", "perdida_bruta", "gross_loss", "amount", "loss", "valor_da_perda", "perda"],
                "riesgo": ["riesgo", "riesgo_id", "id_riesgo", "riesgo_asociado", "id_riesgo_asociado", "riesgo_matriz_id", "risk_id", "risk", "risco"]},
}
# En el catálogo único, qué filas son límites y cuáles indicadores.
ES_LIMITE = ("limite", "limit", "apetito")
ES_INDICADOR = ("kri", "indicador", "indicator", "kpi")
REQ = {"matriz": ["riesgo"], "limites": ["limite", "valor"], "indicadores": ["indicador"], "exposicion": ["limite", "valor"],
       "planes": ["limite"], "valores": ["indicador", "valor"], "acciones": ["indicador"], "eventos": ["evento"]}
PATRONES = {"matriz": ("matriz", "risk_register", "mapa_de_riesgos"), "limites": ("limites", "limits"),
            "indicadores": ("indicadores", "kri", "key_risk_indicators"), "exposicion": ("exposicion", "exposure", "exposicao"),
            "planes": ("planes", "action_plans", "planos"), "valores": ("valores", "kri_values"), "acciones": ("acciones", "kri_actions", "acoes"),
            "eventos": ("eventos", "loss_events", "perdidas")}
# El tablero de indicadores que trae en un solo archivo los umbrales, el valor de cada periodo y la acción:
# si la carpeta no tiene la tabla propia, sirve el tablero.
TABLERO = ("indicadores", "kri", "tablero", "key_risk_indicators")
CARPETA = {"matriz": "00-marco", "limites": "00-marco", "indicadores": "00-marco", "exposicion": "10-exposicion", "planes": "10-exposicion",
           "valores": "20-indicadores", "acciones": "20-indicadores", "eventos": "30-eventos"}
# Los documentos escritos que van a la ficha: la declaración y las políticas del marco, y las actas.
ESCRITOS = ("00-marco", "40-actas")


def tabla(cfg: dict, que: str, no_proc: list, periodo: str | None = None) -> Hoja | None:
    """La tabla de `que`. Si hay varias, la del periodo —por su nombre— o la más reciente."""
    docs = cfg["_docs"]
    rutas = hallar(docs / CARPETA[que], *PATRONES[que])
    if not rutas and que in ("valores", "acciones", "indicadores"):
        rutas = hallar(docs / "20-indicadores", *TABLERO)
    if not rutas:
        return None
    if periodo:
        del_periodo = [r for r in rutas if norm(periodo) in norm(r.stem)]
        rutas = del_periodo or rutas
    t = Hoja(rutas[-1], REQ[que], [c for c in ALIAS[que] if c not in REQ[que]], ALIAS[que], (cfg.get("columns") or {}).get(que))
    if t.faltan:
        no_proc.append({"archivo": rel(t.ruta, docs), "motivo": tx('{0}: no trae una columna reconocible para {1}; di cuál es en la configuración (columns.{2})', que, ', '.join(t.faltan), que)})
        return None
    # Un catálogo con límites e indicadores, y una columna que dice cuál es cada fila: cada tabla toma las suyas.
    if que in ("limites", "indicadores") and "clase" in t.mapa and any(norm(x.get("clase")).startswith(ES_LIMITE + ES_INDICADOR) for x in t.filas):
        suyas = ES_LIMITE if que == "limites" else ES_INDICADOR
        t.filas = [x for x in t.filas if norm(x.get("clase")).startswith(suyas)]
    return t


TRIMESTRE = re.compile(r"(\d{4})\s*[-_/ ]?\s*[QqTt]\s*([1-4])\b|\b[QqTt]\s*([1-4])\s*[-_/ ]?\s*(\d{4})")


def mes_de(p) -> str:
    """El mes de un periodo: «2026-09-30», «2026-09» o un trimestre («2026-Q3», «T3 2026»), que es su último mes."""
    p = str(p or "").strip()
    d = fecha(p)
    if d:
        return iso(d)[:7]
    m = TRIMESTRE.search(p)
    if m:
        a, q = (m[1], m[2]) if m[1] else (m[4], m[3])
        return f"{a}-{int(q) * 3:02d}"
    return p[:7]


def _del_periodo(x: dict, periodo: str) -> bool:
    """Una fila sin periodo es del periodo de su archivo; una con periodo, solo si es el que se evalúa."""
    p = str(x.get("periodo") or "").strip()
    return not p or mes_de(p) == periodo


# ================================================================ la configuración

DEFECTOS = {"report": {"language": "es"}, "methodology": {"report_days": 10, "statement_review_months": 12,
                                                           "registration_days": 30, "repeat_window_months": 12}}
# Opcionales: limit_review_months (cada cuántos meses se revisa un límite, cuando la tabla trae la última
# revisión; si falta, statement_review_months); registration_business_days (el plazo de registro en días
# hábiles, con los feriados de `holidays`); repeat_window_days y repeat_same_cause (la ventana en días entre
# un evento y el anterior, y si cuenta también la misma causa).
SIN_ACCION = ("sin_accion", "ninguna", "ninguno", "no_aplica", "n_a", "na", "none", "no_action", "sem_acao", "nenhuma")
CERRADO = ("cerrado", "cerrada", "closed", "completado", "completada", "cumplido", "cumplida", "finalizado", "finalizada", "concluido", "fechado")
SEVERIDAD = {
    "limit_breached_without_plan": 1, "breach_plan_overdue": 1, "kri_alert_without_action": 1, "risk_without_limit": 1,
    "appetite_statement_outdated": 2, "exposure_report_late": 2, "limit_without_owner": 2, "loss_event_repeated": 2,
    "loss_event_registered_late": 2, "loss_event_risk_unmapped": 2, "kri_not_reported": 2,
    "limit_review_overdue": 3, "loss_event_incomplete": 3,
    "model_validation_overdue": 1, "model_validation_not_independent": 2, "model_without_owner": 2,
    "rcsa_effective_despite_losses": 2, "rcsa_risk_unassessed": 2,
}
N.SEVERIDAD.update(SEVERIDAD)
PARAMETROS = {
    "severo": (("report_days", "los días después del cierre del periodo que el marco da a las áreas para reportar su exposición"),
               ("statement_review_months", "cada cuántos meses la junta revisa la declaración de apetito, según el marco")),
    "casandra": (("registration_days", "los días que la política da para registrar un evento desde que se descubre"),
                 ("repeat_window_months", "la ventana, en meses, en que dos eventos del mismo tipo en el mismo proceso cuentan como repetidos")),
}
# Un parámetro que se cumple con otro: la ventana de repetición en días en lugar de meses.
EQUIVALE = {"repeat_window_months": "repeat_window_days"}


def metodologia(cfg: dict) -> dict:
    return cfg.get("methodology") or {}


def revisar_config(cfg: dict, rol: str) -> list[str]:
    p = []
    ent = cfg.get("entity") or {}
    for k in ("name", "country"):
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
    if not _periodo_ok(cfg.get("period")):
        p.append(tx('period vacío: el periodo que se evalúa, AAAA-MM, el último cerrado'))
    for k, que in PARAMETROS.get(rol, ()):
        v = numero(metodologia(cfg).get(k))
        if (v is None or v < 0) and k in EQUIVALE:
            v = numero(metodologia(cfg).get(EQUIVALE[k]))
        if v is None or v < 0:
            p.append(tx('methodology.{0} vacío: {1}', k, que))
    return p


def _periodo_ok(p) -> bool:
    try:
        dt.date.fromisoformat(f"{p}-01")
        return len(str(p)) == 7
    except (TypeError, ValueError):
        return False


def _fin(periodo: str) -> dt.date:
    a, m = int(periodo[:4]), int(periodo[5:7])
    return dt.date(a, m, calendar.monthrange(a, m)[1])


def _meses_atras(d: dt.date, n: float) -> dt.date:
    m = d.year * 12 + d.month - 1 - int(n)
    return dt.date(m // 12, m % 12 + 1, min(d.day, 28))


def _ficha(cfg: dict, rol: str, periodo: str) -> dict:
    return leer_json(cfg["_estado"] / SUB[rol] / periodo / "ficha.json", {}) or {}


def _archivo(src) -> str:
    return str(src or "").split(",")[0].strip()


def _cita(src) -> dict | None:
    return {"archivo": _archivo(src)} if src else None


def _sin_ficha(docs: Path, carpetas: tuple, citadas: set, aviso: str) -> list[str]:
    """Los documentos escritos de unas carpetas que la ficha no cita: se le dice a quien la escribe."""
    out = []
    citadas = {_archivo(s) for s in citadas}
    for carpeta in carpetas:
        base = docs / carpeta
        for p in sorted(x for x in base.rglob("*") if x.is_file() and not x.name.startswith(".")) if base.is_dir() else []:
            if p.suffix.lower() in (".csv", ".xlsx"):
                continue
            if rel(p, docs) not in citadas:
                out.append(tx('{0} no está en la ficha: {1}', rel(p, docs), aviso))
    return out


def _pais(cfg: dict) -> str:
    return str((cfg.get("entity") or {}).get("country") or "").upper()


def _alto(calificacion) -> bool:
    return norm(calificacion) in ALTOS


def _num(v: float | None) -> str:
    return "—" if v is None else f"{v:,.2f}".rstrip("0").rstrip(".")


# ================================================================ Severo · el apetito

def _meses(d: dt.date, m: int) -> dt.date:
    k = d.month - 1 + m
    a_, k = d.year + k // 12, k % 12 + 1
    import calendar
    return dt.date(a_, k, min(d.day, calendar.monthrange(a_, k)[1]))


def autoevaluacion(cfg: dict, eventos: list[dict], matriz: set | None = None) -> dict:
    """La autoevaluación de riesgos y controles (rcsa-record), en `60-autoevaluacion/rcsa.*`: riesgo,
    control, calificacion y fecha. Un control calificado efectivo cuando el mismo riesgo tuvo eventos
    de pérdida después de la calificación, o un riesgo con eventos que la autoevaluación no evaluó, es
    una señal. La calificación no se cambia: se muestra contra lo que pasó."""
    docs = cfg["_docs"]
    out = {"controles": [], "alertas": [], "no_procesado": []}
    f = N.buscar(docs / "60-autoevaluacion", "rcsa") or N.buscar(docs / "60-autoevaluacion", "autoevaluacion")
    if not f:
        return out
    t = N.Tabla(f[0], ["riesgo", "control", "calificacion"], ["fecha"], (cfg.get("columns") or {}).get("rcsa"))
    if t.faltan:
        out["no_procesado"].append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        return out
    por_riesgo: dict[str, list] = {}
    for e in eventos:
        if e.get("riesgo"):
            por_riesgo.setdefault(norm(e["riesgo"]), []).append(e)
    evaluados = set()
    for x in t.filas:
        r, ff = norm(x["riesgo"]), fecha(x.get("fecha"))
        evaluados.add(r)
        efectivo = norm(x["calificacion"]).startswith(("efectiv", "fuerte", "effective", "strong", "eficaz"))
        despues = [e for e in por_riesgo.get(r, []) if e.get("ocurrencia") and (not ff or fecha(e["ocurrencia"]) >= ff)]
        out["controles"].append({"riesgo": x["riesgo"], "control": x["control"], "calificacion": x["calificacion"], "fecha": iso(ff),
                                 "eventos_despues": [e["evento"] for e in despues]})
        if efectivo and despues:
            out["alertas"].append(alerta("rcsa_effective_despite_losses", tx('{0} · {1}: calificado {2} el {3}, y el riesgo tuvo {4} evento{5} de pérdida después ({6})', x['riesgo'], x['control'], x['calificacion'], iso(ff) or tx('sin fecha'), len(despues), 's' if len(despues) != 1 else '', ', '.join(e['evento'] for e in despues)),
                                         t.cita(x, docs), monto=sum(e.get("monto") or 0 for e in despues), clave=f"rcsa:{r}:{norm(x['control'])}"))
    for r, es in sorted(por_riesgo.items()):
        # Un riesgo que no está en la matriz ya es su propia señal (loss_event_risk_unmapped).
        if r not in evaluados and (matriz is None or r in matriz):
            out["alertas"].append(alerta("rcsa_risk_unassessed", tx('{0}: tuvo {1} evento{2} de pérdida y la autoevaluación no lo evalúa', es[0]['riesgo'], len(es), 's' if len(es) != 1 else ''),
                                         None, monto=sum(e.get("monto") or 0 for e in es), clave=f"rcsa_sin:{r}"))
    return out


def modelos(cfg: dict, hoy: dt.date) -> dict:
    """El inventario de modelos, incluidos los de IA, en `50-modelos/inventario.*`: modelo, tipo, uso,
    dueno, desarrollador, riesgo, en_produccion, ultima_validacion y validador. Cada cuántos meses se
    valida un modelo según su riesgo lo fija la organización en `models.validation_months`; el código
    compara la última validación con ese plazo, pide un dueño y que quien valida no sea quien desarrolló."""
    docs = cfg["_docs"]
    out = {"modelos": [], "alertas": [], "no_procesado": []}
    f = N.buscar(docs / "50-modelos", "inventario")
    if not f:
        return out
    t = N.Tabla(f[0], ["modelo", "riesgo"], ["tipo", "uso", "dueno", "desarrollador", "en_produccion", "ultima_validacion", "validador"], (cfg.get("columns") or {}).get("models"))
    if t.faltan:
        out["no_procesado"].append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        return out
    plazos = {norm(k): numero(v) for k, v in ((cfg.get("models") or {}).get("validation_months") or {}).items() if numero(v)}
    if not plazos:
        out["no_procesado"].append({"archivo": "50-modelos/", "motivo": tx('la configuración no trae cada cuántos meses se valida un modelo por su riesgo (models.validation_months): las validaciones no se comparan')})
    for x in t.filas:
        cita = t.cita(x, docs)
        nombre = x["modelo"]
        clave = norm(nombre)
        prod = norm(x.get("en_produccion") or "si") in ("si", "s", "yes", "true", "x", "1", "produccion")
        uv = fecha(x.get("ultima_validacion"))
        m = plazos.get(norm(x["riesgo"]))
        tope = _meses(uv, int(m)) if uv and m else None
        out["modelos"].append({"modelo": nombre, "tipo": x.get("tipo"), "riesgo": x.get("riesgo"), "dueno": x.get("dueno"), "en_produccion": prod,
                               "ultima_validacion": iso(uv), "vence": iso(tope), "validador": x.get("validador")})
        if not prod:
            continue
        if m and not uv:
            out["alertas"].append(alerta("model_validation_overdue", tx('{0} ({1}, riesgo {2}): está en producción y nunca se ha validado', nombre, x.get('tipo') or 'modelo', x['riesgo']),
                                         cita, responsable=x.get("dueno") or None, clave=f"modelo:{clave}:validacion"))
        elif tope and tope < hoy:
            out["alertas"].append(alerta("model_validation_overdue", tx('{0} ({1}, riesgo {2}): la última validación es del {3} y la política la pide cada {4} meses', nombre, x.get('tipo') or 'modelo', x['riesgo'], iso(uv), int(m)),
                                         cita, responsable=x.get("dueno") or None, dias=(hoy - tope).days, clave=f"modelo:{clave}:validacion"))
        if not (x.get("dueno") or "").strip():
            out["alertas"].append(alerta("model_without_owner", tx('{0}: está en producción y no tiene dueño en el inventario', nombre), cita, clave=f"modelo:{clave}:dueno"))
        if (x.get("validador") or "").strip() and norm(x.get("validador")) == norm(x.get("desarrollador") or ""):
            out["alertas"].append(alerta("model_validation_not_independent", tx('{0}: lo validó {1}, que también lo desarrolló', nombre, x['validador']),
                                         cita, responsable=x.get("dueno") or None, clave=f"modelo:{clave}:independencia"))
    return out


def severo(cfg: dict, periodo: str, hoy: dt.date) -> dict:
    N._PAIS[0] = N.pais_de(cfg)
    docs = cfg["_docs"]
    met = metodologia(cfg)
    dias_reporte = int(numero(met.get("report_days")) or 0)
    meses_decl = numero(met.get("statement_review_months"))
    ficha = _ficha(cfg, "severo", periodo)
    al: list[dict] = []
    no_proc: list[dict] = []
    mat, lim, kri = (tabla(cfg, q, no_proc) for q in ("matriz", "limites", "indicadores"))
    exp, pla = tabla(cfg, "exposicion", no_proc, periodo), tabla(cfg, "planes", no_proc)
    if lim is None and not any(x["motivo"].startswith("limites") for x in no_proc):
        no_proc.append({"archivo": "00-marco", "motivo": tx('no está la tabla de límites del marco de apetito: sin ella no se contrasta ninguna exposición')})
    decl = ficha.get("statement") or {}
    aprob = ficha.get("approvals") or []
    citadas = {str(decl.get("source"))} | {str(x.get("source")) for x in aprob} | {str(s) for s in ficha.get("reviewed") or []}
    problemas = _sin_ficha(docs, ESCRITOS, citadas, tx('es parte del marco o un acta del comité o de la junta; corre appetite-scan'))
    if not decl.get("source"):
        problemas.append(tx('la ficha no trae la declaración de apetito con la fecha de su última revisión por la junta y su cita'))
    fin = _fin(periodo)
    for x in aprob:
        if not (x.get("limit") and x.get("source")):
            problemas.append(tx('una aprobación de la ficha no trae el límite o la cita: {0}', json.dumps(x, ensure_ascii=False)[:160]))
    plazo = fin + dt.timedelta(days=dias_reporte)
    exposiciones = {}
    for x in exp.filas if exp else []:
        if _del_periodo(x, periodo):
            exposiciones[norm(x["limite"])] = x
    planes: dict[str, list] = {}
    for x in pla.filas if pla else []:
        # En la exposición con sus planes, una fila sin plan no es un plan (CRO-…): solo el límite y su corte.
        if not any(str(x.get(k) or "").strip() for k in ("id", "plan", "fecha")):
            continue
        exc = fecha(x.get("exceso"))
        if exc and exc > fin:                     # un plan de un exceso posterior al periodo no lo cubre
            continue
        planes.setdefault(norm(x["limite"]), []).append(x)
    meses_lim = numero(met.get("limit_review_months"))
    if meses_lim is None:
        meses_lim = meses_decl if meses_decl is not None else 12
    aprobados = {}
    for x in aprob:
        hasta = fecha(x.get("until"))
        if x.get("limit") and (not hasta or hasta >= hoy):
            aprobados[norm(x["limit"])] = x
    filas = lim.filas if lim else []
    if filas and exp is None:
        no_proc.append({"archivo": "10-exposicion", "motivo": tx('no está la exposición de {0}: sin ella no se sabe qué límite está excedido', periodo)})
    limites = []
    for x in filas:
        lid, cita = x["limite"], lim.cita(x, docs)
        nom = f"{lid} · {x.get('metrica') or ''}".strip(" ·")
        valor, minimo = numero(x.get("valor")), _es_minimo(x.get("sentido"))
        e = exposiciones.get(norm(lid))
        v = numero(e.get("valor")) if e else None
        rep = fecha(e.get("reporte")) if e else None
        excedido = v is not None and valor is not None and (v < valor if minimo else v > valor)
        # El plan que cubre el exceso: uno abierto, o uno cerrado de un exceso de este mismo periodo. Un plan
        # cerrado de un exceso anterior no cubre el de ahora.
        ps = planes.get(norm(lid), [])
        abiertos = [y for y in ps if not norm(y.get("estado")).startswith(CERRADO)]
        cerrados = [y for y in ps if y not in abiertos and (not fecha(y.get("exceso")) or iso(fecha(y.get("exceso")))[:7] == periodo)]
        plan = (abiertos or cerrados or [None])[-1]
        cubierto = "plan" if plan else ("aprobado" if norm(lid) in aprobados else None)
        vence_plan = fecha(plan.get("fecha")) if plan and plan in abiertos else None
        rev = fecha(x.get("revision"))
        ultima = fecha(x.get("ultima_revision"))
        if not rev and ultima:
            rev = _meses_atras(ultima, -meses_lim)
        limites.append({"limite": lid, "metrica": x.get("metrica"), "riesgo": x.get("riesgo"), "valor": valor, "sentido": "mínimo" if minimo else "máximo",
                        "unidad": x.get("unidad"), "dueno": x.get("dueno"), "revision": iso(rev), "exposicion": v, "reporte": iso(rep),
                        "area": e.get("area") if e else None, "excedido": excedido, "cubierto": cubierto, "ultima_revision": iso(ultima),
                        "plan": ({"id": plan.get("id") or None, "vence": iso(fecha(plan.get("fecha"))), "estado": plan.get("estado") or None,
                                  "aprobacion": plan.get("aprobacion") or None} if plan else None)})
        # 1 · La exposición contra su límite, y el exceso con su plan o su aprobación.
        if excedido and not cubierto:
            al.append(alerta("limit_breached_without_plan", tx('{0}: la exposición de {1} es {2} {3} y el límite {4} es {5}; no hay plan de acción ni aprobación del exceso', nom, periodo, _num(v), x.get('unidad') or '', 'mínimo' if minimo else 'máximo', _num(valor)),
                             [cita, exp.cita(e, docs)], monto=abs(v - valor), responsable=x.get("dueno") or None, clave=f"limite:{lid}"))
        if excedido and vence_plan and vence_plan < hoy:
            pid = plan.get("id") or tx('el plan')
            al.append(alerta("breach_plan_overdue", tx('{0}: la exposición de {1} sigue excedida ({2} frente a un límite {3} de {4}) y {5} venció el {6} sin cerrarse', nom, periodo, _num(v), 'mínimo' if minimo else 'máximo', _num(valor), pid, iso(vence_plan)), [cita, exp.cita(e, docs), pla.cita(plan, docs)],
                             monto=abs(v - valor), responsable=plan.get("responsable") or x.get("dueno") or None, dias=(hoy - vence_plan).days,
                             clave=f"plan_vencido:{lid}"))
        if e is None and exp is not None:
            no_proc.append({"archivo": rel(exp.ruta, docs), "motivo": tx('{0}: ningún área reportó su exposición de {1}', nom, periodo)})
        # 2 · El reporte de la exposición contra el plazo del marco.
        if e is not None and rep and rep > plazo:
            al.append(alerta("exposure_report_late", tx('{0}: {1} reportó su exposición de {2} el {3}, y el marco da {4} días después del cierre: hasta el {5}', nom, e.get('area') or tx('el área'), periodo, iso(rep), dias_reporte, iso(plazo)), exp.cita(e, docs),
                             responsable=e.get("area") or None, dias=(rep - plazo).days, clave=f"reporte:{lid}"))
        # 3 · El límite con su dueño y su revisión.
        if not x.get("dueno"):
            al.append(alerta("limit_without_owner", tx('{0}: el límite no tiene un dueño que responda por él', nom), cita, clave=f"dueno:{lid}"))
        if rev and rev < hoy:
            al.append(alerta("limit_review_overdue", tx('{0}: su revisión tocaba el {1}', nom, iso(rev))
                             + (tx(' (la última fue el {0}, y el marco la pide cada {1} meses)', iso(ultima), int(meses_lim)) if ultima and not x.get("revision") else ""),
                             cita, responsable=x.get("dueno") or None,
                             dias=(hoy - rev).days, clave=f"revision:{lid}"))
    # 4 · Cada riesgo alto o crítico de la matriz con su límite o su indicador.
    con_limite = {norm(x.get("riesgo")) for x in filas if x.get("riesgo")}
    con_indicador = {norm(x.get("riesgo")) for x in (kri.filas if kri else []) if x.get("riesgo")}
    # La matriz que nombra el límite o el indicador de un riesgo: cuenta si ese límite o ese indicador existe.
    ids_lim = {norm(x["limite"]) for x in filas}
    ids_kri = {norm(x["indicador"]) for x in (kri.filas if kri else [])}
    for x in mat.filas if mat else []:
        if x.get("limite_asociado") and norm(x["limite_asociado"]) in ids_lim:
            con_limite.add(norm(x["riesgo"]))
        if x.get("kri_asociado") and norm(x["kri_asociado"]) in ids_kri:
            con_indicador.add(norm(x["riesgo"]))
    cobertura = []
    if mat is None:
        no_proc.append({"archivo": "00-marco", "motivo": tx('no está la matriz de riesgos: sin ella no se sabe qué riesgo alto no tiene límite ni indicador')})
    for x in mat.filas if mat else []:
        if not _alto(x.get("calificacion")):
            continue
        k = norm(x["riesgo"])
        cobertura.append({"riesgo": x["riesgo"], "nombre": x.get("nombre"), "calificacion": x.get("calificacion"),
                          "limite": k in con_limite, "indicador": k in con_indicador})
        if lim is not None and k not in con_limite and k not in con_indicador:
            al.append(alerta("risk_without_limit", tx('{0} · {1}: calificado {2} en la matriz, sin límite en el marco ni indicador clave que lo mida', x['riesgo'], x.get('nombre') or '', x.get('calificacion')), mat.cita(x, docs), responsable=x.get("dueno") or None, clave=f"riesgo:{x['riesgo']}"))
    # 5 · La declaración de apetito contra la revisión de la junta.
    revisada = fecha(decl.get("board_review"))
    vence_decl = None
    if decl.get("source"):
        if not revisada:
            no_proc.append({"archivo": _archivo(decl.get("source")), "motivo": tx('la ficha no trae la fecha en que la junta revisó la declaración de apetito')})
        elif meses_decl is not None:
            vence_decl = _meses_atras(revisada, -meses_decl)
            if vence_decl < hoy:
                al.append(alerta("appetite_statement_outdated", tx('{0}: la junta la revisó el {1}, y el marco pide revisarla cada {2} meses: tocaba el {3}', decl.get('name') or tx('La declaración de apetito'), iso(revisada), int(meses_decl), iso(vence_decl)), _cita(decl.get("source")),
                                 dias=(hoy - vence_decl).days, clave="declaracion:"))
    excedidos = [x for x in limites if x["excedido"]]
    marco = ["F-01"] + ([REGULADOR[_pais(cfg)]] if _pais(cfg) in REGULADOR else [])
    mod = modelos(cfg, hoy)
    al += mod.pop("alertas")
    no_proc += mod.pop("no_procesado")
    partes = {
        "model-check": mod,
        "appetite-scan": {"limites": len(limites), "excedidos": len(excedidos), "reportados": sum(1 for x in limites if x["exposicion"] is not None),
                          "riesgos_altos": len(cobertura), "aprobaciones": len(aprob), "fuentes": ["F-01"]},
        "limit-check": {"limites": limites, "plazo": iso(plazo), "dias": dias_reporte, "fuentes": marco},
        "framework-check": {"limites": limites, "declaracion": {"nombre": decl.get("name"), "revisada": iso(revisada), "vence": iso(vence_decl),
                                                               "fuente": _archivo(decl.get("source"))}, "fuentes": marco},
        "coverage-check": {"riesgos": cobertura, "fuentes": ["F-01"]},
    }
    vence = sorted(({"fecha": x["revision"], "que": tx('{0} · revisión', x['limite']), "caso": x["limite"], "estado": "pendiente", "comando": "framework-check"}
                    for x in limites if x["revision"] and 0 <= (fecha(x["revision"]) - hoy).days <= 30), key=lambda v: (v["fecha"], v["que"]))
    return {"agente": "severo", "entidad": cfg.get("entity"), "periodo": periodo, "corte": iso(hoy), "hoy": iso(hoy), "partes": partes,
            "alertas": ordenar(al), "no_procesado": no_proc, "record_issues": problemas, "preguntas": ficha.get("questions") or [], "vence": vence}


# ================================================================ Casandra · los indicadores y los eventos

def _en_alerta(v: float, umbral: float | None, menor: bool) -> bool:
    return umbral is not None and (v <= umbral if menor else v >= umbral)


def _zona(v: float, alerta_u: float | None, limite_u: float | None, menor: bool) -> str:
    """Pasado el límite es la zona de límite; en la alerta o más allá, la de alerta. Con la alerta igual al
    límite (un límite de cero, por ejemplo) no hay franja de alerta: el valor en el límite está dentro."""
    if limite_u is not None and (v < limite_u if menor else v > limite_u):
        return "límite"
    if alerta_u is not None and alerta_u != limite_u and _en_alerta(v, alerta_u, menor):
        return "alerta"
    return "normal"


def _habiles(desde: dt.date, hasta: dt.date, feriados: set) -> int:
    """Los días hábiles después de `desde` hasta `hasta`, incluido."""
    n, d = 0, desde
    while d < hasta:
        d += dt.timedelta(days=1)
        if d.weekday() < 5 and d.isoformat() not in feriados:
            n += 1
    return n


def casandra(cfg: dict, periodo: str, hoy: dt.date) -> dict:
    N._PAIS[0] = N.pais_de(cfg)
    docs = cfg["_docs"]
    met = metodologia(cfg)
    dias_registro = int(numero(met.get("registration_days")) or 0)
    habiles = bool(met.get("registration_business_days"))
    feriados = {str(f)[:10] for f in cfg.get("holidays") or []}
    ventana = numero(met.get("repeat_window_months")) or 0
    ventana_dias = int(numero(met.get("repeat_window_days")) or 0)
    misma_causa = bool(met.get("repeat_same_cause"))
    ficha = _ficha(cfg, "casandra", periodo)
    al: list[dict] = []
    no_proc: list[dict] = []
    mat, kri = (tabla(cfg, q, no_proc) for q in ("matriz", "indicadores"))
    val, acc = tabla(cfg, "valores", no_proc, periodo), tabla(cfg, "acciones", no_proc, periodo)
    eve = tabla(cfg, "eventos", no_proc)
    acciones_ficha = ficha.get("actions") or []
    citadas = {str(x.get("source")) for x in acciones_ficha} | {str(s) for s in ficha.get("reviewed") or []}
    problemas = _sin_ficha(docs, ("40-actas",), citadas, tx('es un acta: las acciones sobre un indicador que acordó van a la ficha; corre events-scan'))
    for x in acciones_ficha:
        if not (x.get("indicator") and x.get("source")):
            problemas.append(tx('una acción de la ficha no trae el indicador o la cita: {0}', json.dumps(x, ensure_ascii=False)[:160]))
    if kri is None and not any(x["motivo"].startswith("indicadores") for x in no_proc):
        no_proc.append({"archivo": "00-marco", "motivo": tx('no están los indicadores clave de riesgo con sus umbrales: sin ellos no se sabe cuál está en alerta')})
    # 1 y 2 · Cada indicador con su valor del periodo, y el que está en alerta con su acción.
    valores = {}
    for x in val.filas if val else []:
        if _del_periodo(x, periodo) and numero(x.get("valor")) is not None:
            valores[norm(x["indicador"])] = x
    # Una fila de acciones cuenta si dice una acción: «Sin acción requerida» o la celda vacía no lo es.
    con_accion = {norm(x["indicador"]) for x in (acc.filas if acc else []) if _del_periodo(x, periodo)
                  and ("accion" not in acc.mapa or (norm(x.get("accion")) and not norm(x.get("accion")).startswith(SIN_ACCION)))}
    con_accion |= {norm(x.get("indicator")) for x in acciones_ficha if x.get("indicator")}
    indicadores = []
    # Un tablero repite cada indicador una vez por periodo: vale una vez, con los umbrales de su última fila.
    unicos = {}
    for x in kri.filas if kri else []:
        unicos[norm(x["indicador"])] = x
    for x in unicos.values():
        k, nom = norm(x["indicador"]), f"{x['indicador']} · {x.get('nombre') or ''}".strip(" ·")
        alerta_u, limite_u = numero(x.get("alerta")), numero(x.get("limite"))
        # Sin columna de sentido, lo dicen los umbrales: con la alerta por encima del límite, menor es peor.
        menor = _es_minimo(x.get("sentido")) or (not x.get("sentido") and alerta_u is not None and limite_u is not None and alerta_u > limite_u)
        r = valores.get(k)
        v = numero(r.get("valor")) if r else None
        zona = None
        if v is not None:
            zona = _zona(v, alerta_u, limite_u, menor)
        indicadores.append({"indicador": x["indicador"], "nombre": x.get("nombre"), "riesgo": x.get("riesgo"), "alerta": alerta_u, "limite": limite_u,
                            "sentido": tx('menor es peor') if menor else tx('mayor es peor'), "valor": v, "zona": zona, "accion": k in con_accion})
        if r is None:
            # Un periodo que todavía no cierra no tiene por qué tener su valor.
            if val is not None and _fin(periodo) < hoy:
                al.append(alerta("kri_not_reported", tx('{0}: no tiene valor en {1}', nom, periodo), kri.cita(x, docs), responsable=x.get("dueno") or None,
                                 clave=f"reporte:{x['indicador']}"))
            continue
        if zona in ("alerta", "límite") and k not in con_accion:
            umbral = limite_u if zona == "límite" else alerta_u
            al.append(alerta("kri_alert_without_action", tx('{0}: dio {1} en {2}, en su zona de {3} ({4}), y no hay una acción registrada en la tabla de acciones ni en un acta', nom, _num(v), periodo, zona, _num(umbral)), [kri.cita(x, docs), val.cita(r, docs)],
                             responsable=x.get("dueno") or None, clave=f"alerta:{x['indicador']}"))
    if kri is not None and val is None:
        no_proc.append({"archivo": "20-indicadores", "motivo": tx('no están los valores de los indicadores de {0}', periodo)})
    # 3 a 6 · Cada evento de pérdida contra su causa, su monto, su proceso, su plazo, su repetición y la matriz.
    riesgos = {norm(x["riesgo"]) for x in (mat.filas if mat else [])}
    if eve is not None and mat is None:
        no_proc.append({"archivo": "00-marco", "motivo": tx('no está la matriz de riesgos: sin ella no se sabe qué evento no corresponde a ningún riesgo')})
    eventos, grupos = [], {}
    desde = _meses_atras(hoy, ventana or 12)
    for x in eve.filas if eve else []:
        eid, cita = x["evento"], eve.cita(x, docs)
        ocu, des, reg = fecha(x.get("ocurrencia")), fecha(x.get("descubrimiento")), fecha(x.get("registro"))
        monto = numero(x.get("monto"))
        faltan = [n for n, v in (("causa", x.get("causa")), ("monto", monto), ("proceso", x.get("proceso"))) if v in (None, "")]
        base = des or ocu
        if habiles and reg and base:
            vence_reg = N.dia_habil(base, dias_registro, feriados)
            tarde = _habiles(vence_reg, reg, feriados) if reg > vence_reg else 0
        else:
            tarde = (reg - base).days - dias_registro if reg and base else None
        eventos.append({"evento": eid, "tipo": x.get("tipo"), "proceso": x.get("proceso"), "ocurrencia": iso(ocu), "registro": iso(reg),
                        "monto": monto, "riesgo": x.get("riesgo"), "faltan": faltan, "dias_tarde": tarde if tarde and tarde > 0 else 0})
        if faltan:
            al.append(alerta("loss_event_incomplete", tx('{0} · {1}: la base no trae {2}', eid, x.get('tipo') or tx('sin tipo'), ', '.join(faltan)), cita,
                             monto=monto, clave=f"incompleto:{eid}"))
        if tarde is not None and tarde > 0:
            al.append(alerta("loss_event_registered_late", tx('{0} · {1}: se descubrió el {2} y se registró el {3}; la política da {4} días{5}', eid, x.get('tipo') or tx('sin tipo'), iso(des or ocu), iso(reg), dias_registro, ' hábiles' if habiles else '')
                             + (tx(', y vencía el {0}: {1} días hábiles tarde', iso(N.dia_habil(base, dias_registro, feriados)), tarde) if habiles else ""),
                             cita, monto=monto, dias=tarde, clave=f"tarde:{eid}"))
        if mat is not None and (not x.get("riesgo") or norm(x.get("riesgo")) not in riesgos):
            al.append(alerta("loss_event_risk_unmapped", f"{eid} · {x.get('tipo') or tx('sin tipo')}: "
                             + (tx('el riesgo {0} no está en la matriz', x.get('riesgo')) if x.get("riesgo") else tx('no está asociado a ningún riesgo de la matriz')),
                             [cita, {"archivo": rel(mat.ruta, docs)}], monto=monto, clave=f"sin_riesgo:{eid}"))
        if x.get("proceso") and x.get("tipo") and ocu and desde <= ocu <= hoy and (x.get("causa") or not misma_causa):
            g = (norm(x["proceso"]), norm(x["tipo"])) + ((norm(x["causa"]),) if misma_causa else ())
            grupos.setdefault(g, []).append((ocu, x))
    repetidos = []
    for g, xs in sorted(grupos.items()):
        if len(xs) < 2:
            continue
        xs.sort(key=lambda t: t[0])
        # Con la ventana en días, se repite el que ocurre a esos días o menos del anterior; las rachas se separan.
        rachas = [xs]
        if ventana_dias:
            rachas, cur = [], [xs[0]]
            for a, b in zip(xs, xs[1:]):
                if (b[0] - a[0]).days <= ventana_dias:
                    cur.append(b)
                else:
                    rachas.append(cur)
                    cur = [b]
            rachas.append(cur)
        for ys in (r for r in rachas if len(r) >= 2):
            ids = [x["evento"] for _, x in ys]
            total = sum(numero(x.get("monto")) or 0 for _, x in ys)
            primero = ys[0][1]
            repetidos.append({"proceso": primero["proceso"], "tipo": primero["tipo"], "causa": primero.get("causa") if misma_causa else None,
                              "eventos": ids, "monto": total})
            cuando = (tx('a {0} días o menos uno del otro', ventana_dias) if ventana_dias else tx('en los últimos {0} meses', int(ventana)))
            clave = f"repetido:{':'.join(g)}" + (f":{norm(ids[0])}" if len(rachas) > 1 else "")
            al.append(alerta("loss_event_repeated", tx('«{0}» en {1}', primero['tipo'], primero['proceso'])
                             + (tx(', por la misma causa ({0})', primero.get('causa')) if misma_causa else "")
                             + tx(': {0} eventos {1} ({2}), del {3} al {4}', len(ys), cuando, ', '.join(ids), iso(ys[0][0]), iso(ys[-1][0])),
                             [eve.cita(x, docs) for _, x in ys], monto=total, clave=clave))
    rc_ = autoevaluacion(cfg, eventos, riesgos if mat is not None else None)
    al += rc_["alertas"]
    no_proc += rc_["no_procesado"]
    partes = {
        "events-scan": {"indicadores": len(indicadores), "en_alerta": sum(1 for x in indicadores if x["zona"] in ("alerta", "límite")),
                        "eventos": len(eventos), "acciones_ficha": len(acciones_ficha), "fuentes": ["F-01"]},
        "kri-check": {"indicadores": indicadores, "fuentes": ["F-01"]},
        "event-check": {"eventos": eventos, "dias": dias_registro, "habiles": habiles, "fuentes": ["F-01"]},
        "rcsa-check": {"controles": rc_["controles"]},
        "pattern-check": {"repetidos": repetidos, "ventana": ventana, "ventana_dias": ventana_dias,
                          "sin_riesgo": [x["evento"] for x in eventos if mat is not None and (not x["riesgo"] or norm(x["riesgo"]) not in riesgos)],
                          "fuentes": ["F-01"]},
    }
    return {"agente": "casandra", "entidad": cfg.get("entity"), "periodo": periodo, "corte": iso(hoy), "hoy": iso(hoy), "partes": partes,
            "alertas": ordenar(al), "no_procesado": no_proc, "record_issues": problemas, "preguntas": ficha.get("questions") or [], "vence": []}


# ================================================================ el reporte

SENALES_DE = {
    "limit-check": {"limit_breached_without_plan", "breach_plan_overdue", "exposure_report_late"},
    "framework-check": {"limit_without_owner", "limit_review_overdue", "appetite_statement_outdated"},
    "coverage-check": {"risk_without_limit"},
    "model-check": {"model_validation_overdue", "model_without_owner", "model_validation_not_independent"},
    "kri-check": {"kri_alert_without_action", "kri_not_reported"},
    "event-check": {"loss_event_incomplete", "loss_event_registered_late"},
    "pattern-check": {"loss_event_repeated", "loss_event_risk_unmapped"},
    "rcsa-check": {"rcsa_effective_despite_losses", "rcsa_risk_unassessed"},
}


def reporte(r: dict, comando: str, version: str) -> str:
    return marco_reporte(r, comando, version, agente=NOMBRE.get(r.get("agente"), r.get("agente")), senales=SENALES_DE.get(comando),
                         alcance=tx('periodo {0}', r['periodo']), cuerpo=_cuerpo, familia="criterio-cro")


def _cubre(x: dict) -> str:
    """El plan o la aprobación de un límite, con lo que diga la tabla de planes: su vencimiento, su estado y quién lo aprobó."""
    pl = x.get("plan")
    if not pl:
        return x.get("cubierto") or "—"
    partes = [pl.get("id") or "plan"] + [tx('vence {0}', pl['vence']) if pl.get("vence") else ""] + [pl.get("estado") or "", pl.get("aprobacion") or ""]
    return " · ".join(p for p in partes if p)


def _sn(b) -> str:
    return "sí" if b else "no"


def _cuerpo(r: dict, comando: str, p: dict | None) -> list[str]:
    l: list[str] = []
    if not p:
        return l
    if comando == "model-check":
        if p["modelos"]:
            l += [tx('| Modelo | Tipo | Riesgo | Dueño | En producción | Última validación | Vence | Validador |'), "|---|---|---|---|---|---|---|---|"]
            l += [f"| {x['modelo']} | {x['tipo'] or '—'} | {x['riesgo']} | {x['dueno'] or '—'} | {'sí' if x['en_produccion'] else 'no'} | {x['ultima_validacion'] or '—'} | {x['vence'] or '—'} | {x['validador'] or '—'} |" for x in p["modelos"]]
            l += ["", tx('El riesgo de cada modelo y su validación son de la organización: el código compara fechas y nombres.'), ""]
        else:
            l += [tx('No hay inventario de modelos en `50-modelos/`.'), ""]
        return l
    if comando == "appetite-scan":
        l += [tx('**Límites en el marco:** {0} · **Con exposición reportada:** {1} · **Excedidos:** {2} · **Riesgos altos o críticos en la matriz:** {3} · **Excesos aprobados en las actas:** {4}.', p['limites'], p['reportados'], p['excedidos'], p['riesgos_altos'], p['aprobaciones']), ""]
    elif comando == "limit-check":
        l += [tx('**Plazo del marco para reportar:** {0} días después del cierre, hasta el {1}.', p['dias'], p['plazo']), "",
              tx('| Límite | Métrica | Límite | Exposición | Excedido | Plan o aprobación | Área | Reportó |'), "|---|---|---|---|---|---|---|---|"]
        l += [f"| {x['limite']} | {x['metrica'] or '—'} | {x['sentido']} {_num(x['valor'])} {x['unidad'] or ''} | {_num(x['exposicion'])} | {_sn(x['excedido'])} | "
              f"{_cubre(x)} | {x['area'] or '—'} | {x['reporte'] or '—'} |" for x in p["limites"]]
        l += ["", tx('Qué se hace con un exceso lo deciden el comité y la junta: aquí se dice cuál no tiene plan ni aprobación.'), ""]
    elif comando == "framework-check":
        d = p["declaracion"]
        l += [tx('**Declaración de apetito:** {0} · revisada por la junta el {1} · próxima revisión {2}', d['nombre'] or '—', d['revisada'] or '—', d['vence'] or '—')
              + (f" · `{d['fuente']}`" if d["fuente"] else "") + ".", "",
              tx('| Límite | Métrica | Dueño | Próxima revisión |'), "|---|---|---|---|"]
        l += [f"| {x['limite']} | {x['metrica'] or '—'} | {x['dueno'] or '—'} | {x['revision'] or '—'} |" for x in p["limites"]]
        l += ["", tx('Quién es el dueño de un límite y cuándo se revisa lo fija el marco: aquí se dice cuál falta o se venció.'), ""]
    elif comando == "coverage-check":
        l += [tx('| Riesgo | Calificación | Con límite | Con indicador |'), "|---|---|---|---|"]
        l += [f"| {x['riesgo']} · {x['nombre'] or ''} | {tv(x['calificacion'])} | {_sn(x['limite'])} | {_sn(x['indicador'])} |" for x in p["riesgos"]]
        l += ["", tx('Si un riesgo necesita un límite o un indicador lo decide el comité de riesgos.'), ""]
    elif comando == "events-scan":
        l += [tx('**Indicadores clave de riesgo:** {0} · **En alerta o en su límite:** {1} · **Eventos en la base:** {2} · **Acciones tomadas de las actas:** {3}.', p['indicadores'], p['en_alerta'], p['eventos'], p['acciones_ficha']), ""]
    elif comando == "kri-check":
        l += [tx('| Indicador | Sentido | Alerta | Límite | Valor del periodo | Zona | Acción |'), "|---|---|---|---|---|---|---|"]
        l += [f"| {x['indicador']} · {x['nombre'] or ''} | {x['sentido']} | {_num(x['alerta'])} | {_num(x['limite'])} | {_num(x['valor'])} | {x['zona'] or tx('sin valor')} | "
              f"{_sn(x['accion'])} |" for x in p["indicadores"]]
        l += ["", tx('Los umbrales los fija el marco de apetito de la organización.'), ""]
    elif comando == "event-check":
        l += [tx('**Plazo de la política para registrar un evento:** {0} días{1} desde que se descubre.', p['dias'], ' hábiles' if p.get('habiles') else ''), "",
              tx('| Evento | Tipo | Proceso | Ocurrió | Se registró | Monto | Le falta | Días tarde |'), "|---|---|---|---|---|---|---|---|"]
        l += [f"| {x['evento']} | {x['tipo'] or '—'} | {x['proceso'] or '—'} | {x['ocurrencia'] or '—'} | {x['registro'] or '—'} | {_num(x['monto'])} | "
              f"{', '.join(x['faltan']) or '—'} | {x['dias_tarde'] or '—'} |" for x in p["eventos"]]
        l.append("")
    elif comando == "rcsa-check":
        if p["controles"]:
            l += [tx('| Riesgo | Control | Calificación | Fecha | Eventos después |'), "|---|---|---|---|---|"]
            l += [f"| {x['riesgo']} | {x['control']} | {tv(x['calificacion'])} | {x['fecha'] or '—'} | {', '.join(x['eventos_despues']) or '—'} |" for x in p["controles"]]
            l.append("")
        else:
            l += [tx('No hay autoevaluación de riesgos y controles en `60-autoevaluacion/`.'), ""]
    elif comando == "pattern-check":
        if p["repetidos"]:
            l += [tx('| Proceso | Tipo de evento | Eventos {0} | Monto |', 'a ' + str(p['ventana_dias']) + tx(' días o menos') if p.get('ventana_dias') else 'en ' + str(int(p['ventana'])) + ' meses'),
                  "|---|---|---|---|"]
            l += [f"| {x['proceso']} | {tv(x['tipo'])} | {', '.join(x['eventos'])} | {_num(x['monto'])} |" for x in p["repetidos"]]
            l.append("")
        if p["sin_riesgo"]:
            l += [tx('**Eventos sin un riesgo de la matriz:** ') + ", ".join(p["sin_riesgo"]) + ".", ""]
        l += [tx('Si un evento cambia la calificación de un riesgo lo decide el área de riesgos: aquí se dice qué se repite y qué no está en la matriz.'), ""]
    return l


# ================================================================ cuándo toca qué

def despertar(cfg: dict, rol: str, hoy: dt.date) -> dict:
    corr = registro_corridas(cfg["_estado"])
    ultima = lambda que: max((fecha(c["fecha"]) for c in corr if c["comando"] == que), default=None)  # noqa: E731
    periodo = cfg.get("period")
    toca, motivo = [], []
    if not periodo:
        return {"toca": [], "motivo": [tx('falta el periodo en la configuración')], "hoy": iso(hoy), "callado": False}
    docs = cfg["_docs"]
    nueva = lambda carpeta, desde: [p for p in (docs / carpeta).rglob("*") if p.is_file() and (not desde or dt.date.fromtimestamp(p.stat().st_mtime) >= desde)] if (docs / carpeta).is_dir() else []  # noqa: E731
    scan = {"severo": "appetite-scan", "casandra": "events-scan"}[rol]
    carpetas = {"severo": ("00-marco", "10-exposicion", "40-actas"), "casandra": ("20-indicadores", "30-eventos", "40-actas")}[rol]
    u = ultima(scan)
    if not u or (hoy - u).days >= 7 or any(nueva(c, u) for c in carpetas):
        toca.append(scan)
        motivo.append(tx('documentos nuevos o la revisión semanal'))
    r = AGENTE[rol](cfg, periodo, hoy)
    for cmd, senales in SENALES_DE.items():
        if cmd in r["partes"] and any(a["signal"] in senales for a in r["alertas"]) and ultima(cmd) != hoy:
            toca.append(cmd)
            motivo.append(tx('{0} señales abiertas en {1}', sum(1 for a in r['alertas'] if a['signal'] in senales), N.nombre_comando(cmd).lower()))
    return {"toca": toca, "motivo": motivo, "hoy": iso(hoy), "callado": not toca}


AGENTE = {"severo": severo, "casandra": casandra}


# ================================================================ la línea de comandos

def _rol() -> str:
    return {"criterio-risk-events": "casandra"}.get(N.plugin(AQUI)["name"], "severo")


def calcular(cfg: dict, rol: str, a) -> tuple[dict, Path]:
    hoy = _hoy(a)
    periodo = a.period or cfg.get("period")
    if not periodo:
        raise SystemExit(tx('falta el periodo: --period AAAA-MM o `period` en la configuración'))
    r = AGENTE[rol](cfg, periodo, hoy)
    destino = cfg["_estado"] / SUB[rol] / periodo / "resultados.json"
    escribir_json(destino, r)
    return r, destino


def main() -> int:
    ap = N.argumentos(tx('El motor de Severo y Casandra.'))
    ap.add_argument("action", choices=["init", "config", "terminos", "aceptar", "inventario", "convertir", "compute", "reporte", "despertar",
                                       "responder", "corrida", "buscar-raiz", "marcar-raiz", "arranque", "dejar-listo", "selftest"])
    a = ap.parse_args()
    if a.action == "selftest":
        return selftest()
    return N.despachar(a, ap, aqui=AQUI, rol=_rol(), estructura_json=ESTRUCTURA, subcarpetas=tuple(SUB.values()),
                       revisar_config=revisar_config, calcular=calcular, reporte=reporte, despertar=despertar)


# ================================================================ la prueba del motor

def selftest() -> int:
    import tempfile
    fallas = []

    def ok(nombre, obtenido, esperado):
        if obtenido == esperado:
            print(f"  ok  {nombre}")
        else:
            fallas.append(nombre)
            print(f"  FALLA  {nombre}: {obtenido!r} en lugar de {esperado!r}")

    def _x(ruta: Path, filas: list[list]) -> None:
        ruta.parent.mkdir(parents=True, exist_ok=True)
        _xlsx(ruta, filas)

    # Las exportaciones GRC de la fase 3: los trimestres, la moneda en el encabezado y la exposición con sus planes.
    ok("un trimestre es su último mes", [mes_de(x) for x in ("2026-Q3", "T3 2026", "Q2-2026", "2026-09-30", "2026-09")],
       ["2026-09", "2026-09", "2026-06", "2026-09", "2026-09"])
    with tempfile.TemporaryDirectory() as t_:
        f_ = Path(t_) / "eventos.xlsx"
        _x(f_, [["Base de eventos"], [], ["ID Evento", "Tipo Basilea", "Monto Pérdida (ARS)"], ["EVT-01", "Fraude Externo", 65000000]])
        h_ = Hoja(f_, ["evento"], ["tipo", "monto"], ALIAS["eventos"])
        ok("la moneda entre paréntesis no cambia la columna", (h_.faltan, h_.filas[0].get("tipo"), h_.filas[0].get("monto")),
           ([], "Fraude Externo", "65000000"))

    hoy = dt.date(2026, 11, 25)
    ok("el cierre del periodo", [iso(_fin("2026-10")), iso(_fin("2024-02"))], ["2026-10-31", "2024-02-29"])
    ok("la zona de alerta, en los dos sentidos", [_en_alerta(5, 4, False), _en_alerta(3, 4, False), _en_alerta(3, 4, True), _en_alerta(5, None, False)],
       [True, False, True, False])
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        docs, est = t / "riesgos" / "e1", t / "estado" / "e1"
        _x(docs / "00-marco" / "matriz_de_riesgos.xlsx", [
            ["Riesgo", "Nombre", "Calificación", "Proceso", "Dueño"],
            ["R-01", "Crédito de consumo", "Alto", "Crédito", "Vicepresidencia de crédito"],
            ["R-02", "Liquidez", "Crítico", "Tesorería", "Tesorería"],
            ["R-03", "Fraude externo", "Alto", "Canales", "Operaciones"],
            ["R-04", "Continuidad", "Alto", "Tecnología", "Tecnología"],
            ["R-05", "Reputación", "Medio", "Mercadeo", "Mercadeo"]])
        _x(docs / "00-marco" / "limites.xlsx", [
            ["Límite", "Riesgo", "Métrica", "Valor del límite", "Sentido", "Dueño", "Próxima revisión", "Unidad"],
            ["L-01", "R-01", "Cartera vencida de consumo", "6", "Máximo", "Vicepresidencia de crédito", "2027-03-31", "%"],
            ["L-02", "R-02", "Indicador de liquidez", "120", "Mínimo", "", "2026-06-30", "%"],
            ["L-03", "R-01", "Concentración en el mayor deudor", "10", "Máximo", "Vicepresidencia de crédito", "2027-03-31", "%"]])
        _x(docs / "00-marco" / "indicadores_clave.xlsx", [
            ["Indicador", "Nombre", "Riesgo", "Umbral de alerta", "Umbral de límite", "Sentido", "Dueño"],
            ["KRI-01", "Transacciones fraudulentas por millón", "R-03", "40", "60", "Mayor", "Operaciones"],
            ["KRI-02", "Disponibilidad de canales", "R-03", "99.5", "99", "Menor", "Tecnología"],
            ["KRI-03", "Rotación de personal clave", "R-01", "8", "12", "Mayor", "Gestión humana"]])
        _x(docs / "10-exposicion" / "exposicion_2026-10.xlsx", [
            ["Límite", "Exposición", "Periodo", "Fecha de reporte", "Área"],
            ["L-01", "6.4", "2026-10", "2026-11-06", "Crédito"], ["L-02", "131", "2026-10", "2026-11-18", "Tesorería"],
            ["L-03", "11.2", "2026-10", "2026-11-05", "Crédito"]])
        _x(docs / "10-exposicion" / "planes_de_accion.xlsx", [["Límite", "Plan", "Responsable", "Fecha compromiso"]])
        for f in ("00-marco/declaracion_de_apetito.pdf", "40-actas/acta_comite_riesgos_2026-10.pdf"):
            (docs / f).parent.mkdir(parents=True, exist_ok=True)
            (docs / f).write_text("doc", encoding="utf-8")
        escribir_json(est / "apetito" / "2026-10" / "ficha.json", {
            "statement": {"name": "Declaración de apetito por riesgo", "board_review": "2025-08-28", "source": "00-marco/declaracion_de_apetito.pdf, p. 1"},
            "approvals": [{"limit": "L-03", "until": "2027-01-31", "source": "40-actas/acta_comite_riesgos_2026-10.pdf, p. 3"}]})
        cfg = {"entity": {"id": "900000000", "name": "Prueba", "country": "CO"}, "period": "2026-10", "_docs": docs, "_estado": est,
               "methodology": {"report_days": 10, "statement_review_months": 12, "registration_days": 30, "repeat_window_months": 12}}
        ok("la configuración de Severo pasa", revisar_config(cfg, "severo"), [])
        r = severo(cfg, "2026-10", hoy)
        ok("Severo: las señales donde se sembraron, y ninguna de más", sorted((a["signal"], a["key"]) for a in r["alertas"]),
           [("appetite_statement_outdated", "declaracion:"), ("exposure_report_late", "reporte:L-02"), ("limit_breached_without_plan", "limite:L-01"),
            ("limit_review_overdue", "revision:L-02"), ("limit_without_owner", "dueno:L-02"), ("risk_without_limit", "riesgo:R-04")])
        ok("Severo: la ficha cita sus documentos", r["record_issues"], [])

        _x(docs / "20-indicadores" / "valores_indicadores_2026-10.xlsx", [["Indicador", "Periodo", "Valor"], ["KRI-01", "2026-10", "52"], ["KRI-02", "2026-10", "99.7"]])
        _x(docs / "20-indicadores" / "acciones_indicadores.xlsx", [["Indicador", "Periodo", "Acción", "Responsable"]])
        _x(docs / "30-eventos" / "base_de_eventos.xlsx", [
            ["Evento", "Fecha de ocurrencia", "Fecha de descubrimiento", "Fecha de registro", "Proceso", "Tipo", "Causa", "Monto", "Riesgo"],
            ["EV-01", "2026-03-10", "2026-03-12", "2026-03-20", "Canales", "Fraude con tarjeta", "Clonación", "18500000", "R-03"],
            ["EV-02", "2026-08-02", "2026-08-04", "2026-10-15", "Canales", "Fraude con tarjeta", "Clonación", "22100000", "R-03"],
            ["EV-03", "2026-09-14", "2026-09-14", "2026-09-30", "Tesorería", "Error de liquidación", "", "4300000", "R-02"],
            ["EV-04", "2026-10-03", "2026-10-03", "2026-10-10", "Mercadeo", "Multa por publicidad", "Pieza sin revisión", "9800000", "R-09"],
            ["EV-05", "2024-05-01", "2024-05-02", "2024-05-10", "Crédito", "Error de desembolso", "Digitación", "1200000", "R-01"],
            ["EV-06", "2024-06-01", "2024-06-02", "2024-06-10", "Crédito", "Error de desembolso", "Digitación", "900000", "R-01"]])
        escribir_json(est / "eventos" / "2026-10" / "ficha.json", {"reviewed": ["40-actas/acta_comite_riesgos_2026-10.pdf"]})
        ok("la configuración de Casandra pasa", revisar_config(cfg, "casandra"), [])
        r = casandra(cfg, "2026-10", hoy)
        ok("Casandra: las señales donde se sembraron, y ninguna de más", sorted((a["signal"], a["key"]) for a in r["alertas"]),
           [("kri_alert_without_action", "alerta:KRI-01"), ("kri_not_reported", "reporte:KRI-03"), ("loss_event_incomplete", "incompleto:EV-03"),
            ("loss_event_registered_late", "tarde:EV-02"), ("loss_event_repeated", "repetido:canales:fraude_con_tarjeta"),
            ("loss_event_risk_unmapped", "sin_riesgo:EV-04")])
        escribir_json(est / "eventos" / "2026-10" / "ficha.json", {"actions": [
            {"indicator": "KRI-01", "action": "Bloqueo preventivo de BIN comprometidos", "source": "40-actas/acta_comite_riesgos_2026-10.pdf, p. 2"}]})
        r = casandra(cfg, "2026-10", hoy)
        ok("Casandra: la acción del acta cubre el indicador", any(a["signal"] == "kri_alert_without_action" for a in r["alertas"]), False)
        ok("Casandra: la ficha cita sus documentos", r["record_issues"], [])
        md = reporte(r, "event-check", "0.0.0")
        ok("el reporte sigue el orden común", [x for x in md.splitlines() if x.startswith("## ")],
           ["## Lo que hay que atender", "## El resultado", "## Lo que no se pudo procesar", "## Las preguntas que hizo", "## Fuentes"])
        sin = dict(cfg, methodology={})
        ok("la configuración pide los plazos del marco", [sum("methodology." in x for x in revisar_config(sin, r)) for r in ("severo", "casandra")], [2, 2])

    # Una exportación de herramienta GRC: títulos antes de la cabecera, la última revisión del límite en lugar
    # de la próxima, planes con estado, un solo tablero de indicadores y el registro en días hábiles.
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        docs, est = t / "riesgos" / "e2", t / "estado" / "e2"
        tit = [["ENTIDAD DE PRUEBA S.A."], ["Sistema de administración de riesgos"], []]
        _x(docs / "00-marco" / "matriz_de_riesgos.xlsx", tit + [
            ["ID Riesgo", "Descripción del Riesgo", "Proceso / Unidad", "Calificación Inherente", "Calificación Residual", "Dueño del Riesgo", "Límite Asociado", "KRI Asociado"],
            ["RSK-01", "Cartera", "Crédito", "Crítico", "Alto", "OWN-01", "LIM-01", "KRI-01"],
            ["RSK-02", "Modelos de IA", "Analítica", "Alto", "Alto", "OWN-02", "", ""],
            ["RSK-03", "Reportes", "Cumplimiento", "Alto", "Bajo", "OWN-03", "", ""],
            ["RSK-04", "Fraude", "Canales", "Crítico", "Alto", "OWN-04", "LIM-04", ""]])
        _x(docs / "00-marco" / "limites_apetito.xlsx", tit + [
            ["ID Límite", "Riesgo / Indicador Asociado", "Nombre del Límite", "Valor Límite", "Umbral de Alerta", "Unidad de Medida", "Dirección Límite", "Dueño",
             "Fecha Última Revisión", "Estado"],
            ["LIM-01", "RSK-01", "Cartera vencida", "4.5", "3.8", "%", "<=", "OWN-01", "2026-09-15", "Vigente"],
            ["LIM-02", "RSK-01", "Liquidez", "1.25", "1.35", "x", ">=", "OWN-01", "2025-11-10", "Vigente"],
            ["LIM-03", "RSK-01", "Posición en divisas", "4500", "3800", "COP", "<=", "OWN-01", "2026-10-10", "Vigente"]])
        _x(docs / "10-exposicion" / "exposicion_contra_limites.xlsx", tit + [
            ["ID Límite", "Valor Medido", "Fecha de Corte", "Área que Reporta", "Fecha de Reporte"],
            ["LIM-01", "3.6", "2026-10-31", "Crédito", "2026-11-04"], ["LIM-02", "1.42", "2026-10-31", "Tesorería", "2026-11-03"],
            ["LIM-03", "3950", "2026-10-31", "Tesorería", "2026-11-03"],
            ["LIM-01", "4.72", "2026-11-30", "Crédito", "2026-12-01"], ["LIM-02", "1.20", "2026-11-30", "Tesorería", "2026-12-01"],
            ["LIM-03", "4680", "2026-11-30", "Tesorería", "2026-12-01"]])
        _x(docs / "10-exposicion" / "planes_accion_excesos.xlsx", tit + [
            ["ID Plan", "ID Límite", "Fecha del Exceso", "Plan de Acción", "Responsable", "Fecha Comprometida", "Estado", "Aprobado Por"],
            ["PA-01", "LIM-03", "2026-04-30", "Coberturas", "OWN-01", "2026-06-30", "Cerrado", "Comité"],
            ["PA-02", "LIM-02", "2026-11-30", "Captaciones a plazo", "OWN-01", "2026-11-20", "Vencido / Abierto", "Comité"],
            ["PA-03", "LIM-01", "2026-11-30", "Originación", "OWN-01", "2027-01-31", "Abierto", "CRO (pendiente ratificación)"]])
        _x(docs / "20-indicadores" / "indicadores_clave_riesgo.xlsx", tit + [
            ["ID Indicador", "Riesgo Asociado", "Periodo", "Valor Medido", "Umbral de Alerta", "Límite", "Estado Semáforo", "Acción Registrada"],
            ["KRI-01", "RSK-01", "2026-11", "4.72", "3.8", "4.5", "Crítico", "Escalamiento al comité"],
            ["KRI-02", "RSK-04", "2026-11", "4680", "3800", "4500", "Crítico", ""],
            ["KRI-03", "RSK-01", "2026-11", "1.31", "1.35", "1.25", "Alerta", "Captaciones a plazo"],
            ["KRI-04", "RSK-04", "2026-11", "0", "0", "0", "Normal", "Sin acción requerida"],
            ["KRI-05", "RSK-04", "2026-11", "1", "1", "2", "Alerta", "Sin acción requerida"]])
        _x(docs / "30-eventos" / "base_eventos_perdida.xlsx", tit + [
            ["ID Evento", "Fecha Ocurrencia", "Fecha Descubrimiento", "Fecha Registro", "Proceso", "Causa", "Tipo de Evento (Basilea)", "Pérdida Bruta",
             "ID Riesgo Asociado"],
            ["EV-1", "2026-04-20", "2026-04-22", "2026-05-08", "Canales", "Clonación", "Fraude Externo", "112", "RSK-04"],
            ["EV-2", "2026-10-04", "2026-10-05", "2026-10-08", "Canales", "Relleno de credenciales", "Fraude Externo", "135", "RSK-04"],
            ["EV-3", "2026-10-20", "2026-10-21", "2026-10-23", "Canales", "Relleno de credenciales", "Fraude Externo", "118", "RSK-04"],
            ["EV-4", "2026-11-17", "2026-11-18", "2026-11-20", "Canales", "Suplantación", "Fraude Externo", "92", "RSK-04"],
            ["EV-5", "2026-04-23", "2026-04-23", "2026-04-30", "Sucursales", "Clonación", "Fraude Externo", "10", "RSK-04"]])
        (docs / "00-marco" / "declaracion.pdf").write_text("doc", encoding="utf-8")
        escribir_json(est / "apetito" / "2026-11" / "ficha.json", {
            "statement": {"name": "Declaración", "board_review": "2026-03-26", "source": "00-marco/declaracion.pdf, p. 1"}})
        escribir_json(est / "eventos" / "2026-11" / "ficha.json", {"reviewed": []})
        cfg = {"entity": {"id": "900000001", "name": "Prueba", "country": "CO"}, "period": "2026-11", "_docs": docs, "_estado": est,
               "holidays": ["2026-05-01"],
               "methodology": {"report_days": 10, "statement_review_months": 12, "registration_days": 5, "registration_business_days": True,
                               "repeat_window_days": 30, "repeat_same_cause": True}}
        ok("exportación GRC: la configuración pasa con la ventana en días", revisar_config(cfg, "casandra"), [])
        r = severo(cfg, "2026-11", dt.date(2026, 12, 3))
        ok("exportación GRC: Severo con planes, revisión por la última fecha y la matriz que nombra su límite",
           sorted((a["signal"], a["key"]) for a in r["alertas"]),
           [("breach_plan_overdue", "plan_vencido:LIM-02"), ("limit_breached_without_plan", "limite:LIM-03"),
            ("limit_review_overdue", "revision:LIM-02"), ("risk_without_limit", "riesgo:RSK-02")])
        r = casandra(cfg, "2026-11", dt.date(2026, 12, 3))
        ok("exportación GRC: Casandra con el tablero, los días hábiles y la repetición por causa en 30 días",
           sorted((a["signal"], a["key"]) for a in r["alertas"]),
           [("kri_alert_without_action", "alerta:KRI-02"), ("kri_alert_without_action", "alerta:KRI-05"),
            ("loss_event_registered_late", "tarde:EV-1"), ("loss_event_repeated", "repetido:canales:fraude_externo:relleno_de_credenciales")])
        ok("exportación GRC: los días hábiles tarde, sin el feriado", [a["age_days"] for a in r["alertas"] if a["signal"] == "loss_event_registered_late"], [6])
    # Severo · el inventario de modelos.
    import tempfile as _tfm
    with _tfm.TemporaryDirectory() as tm_:
        dm = Path(tm_) / "50-modelos"
        dm.mkdir()
        (dm / "inventario.csv").write_text("modelo;tipo;riesgo;dueno;desarrollador;en_produccion;ultima_validacion;validador\n"
                                           "Scoring de originación;crédito;alto;Riesgo de crédito;Analítica;sí;2025-05-01;Validación independiente\n"
                                           "Asistente de servicio;IA generativa;medio;;Canales digitales;sí;;\n"
                                           "Alertas de fraude;fraude;alto;Fraude;Analítica;sí;2026-06-01;Analítica\n"
                                           "Piloto de cobranza;IA generativa;bajo;Cobranza;Analítica;no;;\n", encoding="utf-8")
        rm_ = modelos({"_docs": Path(tm_), "models": {"validation_months": {"alto": 12, "medio": 24, "bajo": 36}}}, dt.date(2026, 12, 1))
        ok("modelos: la validación vencida, el que nunca se validó, el que no tiene dueño y la validación de quien lo desarrolló; el piloto no cuenta",
           sorted((a["signal"], a["key"]) for a in rm_["alertas"]),
           [("model_validation_not_independent", "modelo:alertas_de_fraude:independencia"), ("model_validation_overdue", "modelo:asistente_de_servicio:validacion"),
            ("model_validation_overdue", "modelo:scoring_de_originacion:validacion"), ("model_without_owner", "modelo:asistente_de_servicio:dueno")])
    with tempfile.TemporaryDirectory() as ta_:
        da = Path(ta_) / "60-autoevaluacion"
        da.mkdir()
        (da / "rcsa.csv").write_text("riesgo;control;calificacion;fecha\nR-01;Conciliación diaria;Efectivo;2026-06-30\nR-02;Doble firma;Efectivo;2026-06-30\n"
                                     "R-03;Monitoreo;Inefectivo;2026-06-30\n", encoding="utf-8")
        ev_ = [{"evento": "EV-1", "riesgo": "R-01", "ocurrencia": "2026-08-10", "monto": 100.0}, {"evento": "EV-2", "riesgo": "R-02", "ocurrencia": "2026-05-01", "monto": 50.0},
               {"evento": "EV-3", "riesgo": "R-03", "ocurrencia": "2026-08-01", "monto": 30.0}, {"evento": "EV-4", "riesgo": "R-09", "ocurrencia": "2026-09-01", "monto": 10.0}]
        ra_ = autoevaluacion({"_docs": Path(ta_)}, ev_)
        ok("autoevaluación: el control efectivo con pérdidas después y el riesgo con eventos sin evaluar; antes de la calificación o inefectivo no cuenta",
           sorted((a["signal"], a["key"]) for a in ra_["alertas"]), [("rcsa_effective_despite_losses", "rcsa:r_01:conciliacion_diaria"), ("rcsa_risk_unassessed", "rcsa_sin:r_09")])
    print(f"\n{'Todo bien' if not fallas else str(len(fallas)) + ' fallas'}.")
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main())
