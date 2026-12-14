#!/usr/bin/env python3
# ─────────────────────────────────────────────────────────────────────────────
# COPIA. No se edita aquí.
#
# La fuente es plugins/criterio-data-governance/scripts/datos.py. Este archivo lo escribe
# scripts/sincronizar.py, y tests/coherencia.py falla si las dos versiones se
# separan. Se copia en vez de importarse porque un plugin instalado tiene que
# correr solo: un import a la ruta del otro plugin funciona en el repositorio y
# falla en el equipo de quien lo instaló.
# ─────────────────────────────────────────────────────────────────────────────
# ─────────────────────────────────────────────────────────────────────────────
# COPIA. No se edita aquí.
#
# La fuente es plugins/criterio-data-governance/scripts/datos.py. Este archivo lo escribe
# scripts/sincronizar.py, y tests/coherencia.py falla si las dos versiones se
# separan. Se copia en vez de importarse porque un plugin instalado tiene que
# correr solo: un import a la ruta del otro plugin funciona en el repositorio y
# falla en el equipo de quien lo instaló.
# ─────────────────────────────────────────────────────────────────────────────
# -*- coding: utf-8 -*-
"""El motor de la familia CDO: lo que calcula el código para Custodia y Ariadna.

    python3 datos.py <acción> [opciones]       python3 datos.py --help

Custodia (criterio-data-governance) procesa el gobierno de los datos: cada conjunto del catálogo contra
su dueño y su clasificación, cada política contra su fecha de revisión, lo que se conserva contra el
plazo de la política, cada término de los informes contra el glosario de negocio y cada conjunto con
datos personales contra el registro de bases de la organización. Ariadna (criterio-data-quality), la
calidad y el linaje: cada cifra de un informe de dirección contra su fuente, su corte y su linaje, y
cada regla de calidad contra su umbral y su corrida. Las dos comparten este motor, que vive en
criterio-data-governance y se copia al otro con scripts/sincronizar.py, y el núcleo común de las
familias (`nucleo.py`).

**El modelo de lenguaje (LLM) extrae; este archivo calcula.** Las tablas —el catálogo, el registro de
bases de datos personales, el glosario, el linaje, las cifras de la fuente, las reglas de calidad, sus
resultados y los datos críticos— las procesa el código. Lo que solo trae un documento escrito —las
políticas con su fecha de revisión, los plazos de conservación, los términos y las cifras de cada
informe— lo extrae el agente a su ficha, con la cita, y el código lo cruza.

**Nunca se conecta a una base ni a un sistema, y nunca procesa un dato personal** (decisión 0034):
procesa exportaciones, y de una base con datos personales solo sus metadatos. **Las tolerancias, los
umbrales y los plazos los fija la organización**, en su política de datos: el código calcula y la
persona decide.

Librería estándar, sin dependencias.
"""
from __future__ import annotations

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
SUB = {"custodia": "gobierno", "ariadna": "calidad"}
NOMBRE = {"custodia": "Custodia", "ariadna": "Ariadna"}
SI = ("si", "sí", "x", "yes", "true", "1", "s", "sim")


def _si(v) -> bool:
    return norm(v) in SI


def _lista(v) -> list[str]:
    return [x.strip() for x in re.split(r"[;,/|]", str(v or "")) if x.strip()]


# ================================================================ las tablas

def _sin_fecha(cabecera) -> tuple[str, str | None]:
    """Una cabecera sin la fecha que lleva al final, y esa fecha: «Valor na Fonte (2026-09-30)» → (valor_na_fonte, 2026-09-30)."""
    n = norm(cabecera)
    m = re.search(r"_(\d{4})_(\d{2})_(\d{2})$", n) or re.search(r"_(\d{2})_(\d{2})_(\d{4})$", n)
    if not m:
        return n, None
    g = m.groups()
    f = f"{g[0]}-{g[1]}-{g[2]}" if len(g[0]) == 4 else f"{g[2]}-{g[1]}-{g[0]}"
    return n[:m.start()], f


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
            if any(set(cand[c]) & ({norm(x) for x in f} | {_sin_fecha(x)[0] for x in f}) for c in requeridas):
                inicio = i
                break
        cab = [norm(x) for x in filas[inicio]]
        # «Valor na Fonte (2026-09-30)», «Resultado Corte 2026-09-30 (%)»: la fecha del corte va en la cabecera.
        base = [_sin_fecha(x) for x in filas[inicio]]
        self.fecha_cabecera = next((f for _, f in base if f), None)
        for campo, cs in cand.items():
            for c in cs:
                j = cab.index(c) if c in cab else next((k for k, (b, f) in enumerate(base) if f and b == c), None)
                if j is not None and j not in self.mapa.values():
                    self.mapa[campo] = j
                    break
        # Sin columna de corte, el corte es el de la cabecera.
        virtual = {c: self.fecha_cabecera for c in ("corte", "periodo") if c in cand and c not in self.mapa and self.fecha_cabecera}
        self.faltan = [c for c in requeridas if c not in self.mapa and c not in virtual]
        if self.faltan:
            return
        for k, f in enumerate(filas[inicio + 1:], start=inicio + 2):
            if not any(str(x).strip() for x in f):
                continue
            d = {c: (str(f[i]).strip() if i < len(f) and f[i] is not None else "") for c, i in self.mapa.items()}
            d.update(virtual)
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


PERSONAL_CLASES = {"personal", "personales", "sensible", "sensibles", "sensitive", "dato_personal", "datos_personales", "pii", "dato_sensible"}
# Una clasificación es de datos personales si alguna de sus palabras lo dice: «Confidencial / Pessoal», «Sensível (Biometria / CPF)».
PERSONAL_PALABRAS = {"personal", "personales", "pessoal", "pessoais", "sensible", "sensibles", "sensivel", "sensiveis", "sensitive", "pii"}


def _es_personal(clasificacion) -> bool:
    n = norm(clasificacion)
    return n in PERSONAL_CLASES or bool(set(n.split("_")) & PERSONAL_PALABRAS)


# Lo que en una base legal o un plazo quiere decir que no lo hay.
SIN_DEFINIR = {"", "n_a", "na", "nd", "pendente", "pendiente", "a_definir", "por_definir", "sin_definir", "nao_definida", "nao_definido",
               "tbd", "indefinido", "indefinida", "indeterminado", "indeterminada", "indefinite", "undefined", "none", "nenhuma", "ninguna"}

ALIAS = {
    "catalogo": {"conjunto": ["conjunto", "conjunto_de_datos", "conjunto_id", "id_conjunto", "dataset", "id", "codigo", "tabla", "asset", "asset_id"],
                 "nombre": ["nombre", "descripcion", "nome_conjunto", "nome", "nome_tecnico", "nombre_tecnico", "name", "technical_name", "description", "full_name"],
                 "dueno": ["dueno", "dueno_de_negocio", "dono_negocio", "dono", "propietario", "responsable", "owner", "data_owner", "business_owner"],
                 "clasificacion": ["clasificacion", "confidencialidad", "nivel_de_clasificacion", "classificacao", "classification", "sensitivity", "data_classification"],
                 "tipo": ["tipo", "tipo_de_dato", "tipo_dado", "tipo_de_dado", "categoria", "type", "category", "asset_type"],
                 "personales": ["datos_personales", "personales", "contiene_datos_personales", "contem_dados_pessoais", "dados_pessoais", "pii", "personal_data"],
                 "antiguo": ["dato_mas_antiguo", "registro_mas_antiguo", "desde", "fecha_mas_antigua", "data_registro_mais_antigo", "registro_mais_antigo", "oldest_record"],
                 # Si el propio catálogo dice que el conjunto está en el registro de bases personales (Collibra) (CDO-12).
                 "en_registro": ["en_registro", "registrado", "in_personal_data_registry", "in_registry", "registered"],
                 "sistema": ["sistema", "sistema_de_origen", "sistema_origem", "fuente", "system", "source_system"],
                 # La fecha de la última revisión del registro del conjunto en el catálogo (requerimiento 6.5).
                 "revision": ["data_ultima_revisao", "fecha_ultima_revision", "fecha_de_ultima_revision", "ultima_revision", "last_review", "last_reviewed"]},
    "registro": {"conjunto": ["conjunto", "conjunto_de_datos", "base", "base_de_datos", "dataset", "nombre_base_de_datos", "nombre_de_la_base_de_datos", "database_name"],
                 "numero": ["numero_de_registro", "registro", "radicado", "registration_number", "radicado_rnbd"],
                 "fecha": ["fecha_de_registro", "fecha", "registered_on", "fecha_actualizacion_sic"]},
    "glosario": {"termino": ["termino", "termino_de_negocio", "termo_de_negocio", "termo", "indicador", "concepto", "term", "term_id", "name"],
                 "definicion": ["definicion", "definicion_oficial", "definicao_oficial", "definicao", "descripcion", "definition"],
                 "estado": ["estado", "estado_de_aprobacion", "status_aprovacao", "status", "approval_status"],
                 "dueno": ["dueno", "dono", "responsable", "data_owner", "owner"]},
    "linaje": {"indicador": ["indicador", "cifra_id", "indicador_informe", "indicador_del_informe", "cifra", "metrica", "indicator", "metric"],
               "paso": ["paso", "passo", "orden", "ordem", "step"],
               "sistema": ["sistema_de_origen", "sistema", "sistema_origem", "fuente_origen", "fonte_origem", "origen", "source_system", "system"],
               "conjunto": ["conjunto", "conjunto_de_datos", "conjunto_de_dados", "conjunto_id", "tabla", "dataset"]},
    "fuente": {"indicador": ["indicador", "cifra_id", "indicador_informe", "indicador_del_informe", "cifra", "metrica", "indicator", "metric"],
               "corte": ["corte", "fecha_de_corte", "data_corte", "data_de_corte", "periodo", "cutoff", "as_of"],
               "valor": ["valor", "valor_fonte", "cifra_fuente", "valor_fuente", "valor_en_la_fuente", "valor_na_fonte", "value", "source_value"]},
    "reglas": {"regla": ["regla", "regla_id", "regra_id", "id", "codigo", "rule", "rule_id", "id_regla", "regra", "id_regra", "id_dado_critico", "id_dato_critico", "id_cde"],
               "dato": ["dato", "dado", "campo", "elemento", "dato_critico", "dado_critico", "dado_critico_cde", "data_element", "field", "target_asset", "target", "asset", "conjunto_id", "conjunto"],
               "umbral": ["umbral", "umbral_minimo", "umbral_porcentual", "limiar_percentual", "minimo", "limiar", "limiar_minimo", "meta", "threshold", "threshold_pct", "threshold_"]},
    "resultados": {"regla": ["regla", "regla_id", "regra_id", "id_regla", "regra", "id_regra", "id_dado_critico", "id_dato_critico", "id_cde", "rule", "rule_id"],
                   "periodo": ["periodo", "mes", "corte", "data_execucao", "fecha_de_ejecucion", "period", "execution_date", "run_date"],
                   "resultado": ["resultado", "resultado_corte", "percentual_cumprimento", "porcentaje_cumplimiento", "porcentaje", "cumplimiento", "score", "result", "pass_rate", "pass_rate_pct"]},
    "criticos": {"dato": ["dato", "dato_critico", "dado_critico", "dado_critico_cde", "elemento", "campo", "critical_data_element", "data_element", "conjunto_id", "conjunto"],
                 "dueno": ["dueno", "responsable", "data_owner", "owner"]},
    # El registro de las operaciones de tratamiento (LGPD art. 37; RAT en otros países): cada operación con su base legal y su plazo.
    "operaciones": {"operacion": ["operacion", "id_operacion", "operacion_id", "id_operacao", "operacao_id", "id_ropa", "ropa_id", "operation_id", "id"],
                    "conjunto": ["conjunto", "conjunto_de_datos", "conjunto_de_dados", "conjunto_id", "dataset"],
                    "proceso": ["proceso", "processo", "processo_operacao", "proceso_operacion", "operacion_nombre", "process", "operation"],
                    "finalidad": ["finalidad", "finalidade", "purpose"],
                    "base": ["base_legal", "base_legal_lgpd", "base_de_licitud", "base_juridica", "fundamento_legal", "legal_basis", "lawful_basis"],
                    "plazo": ["plazo_de_conservacion", "plazo_conservacion", "prazo_conservacao", "prazo_de_conservacao", "conservacion", "retention", "retention_period"],
                    "revision": ["data_revisao", "fecha_revision", "fecha_de_revision", "ultima_revision", "last_review", "review_date"]},
    # La tabla de conservación (requerimiento 6.3): cada tipo de dato con su plazo y desde cuándo se cuenta.
    "conservacion": {"tipo": ["tipo_dado", "tipo_de_dato", "tipo_de_dado", "tipo", "tipo_dato", "data_type"],
                     "anos": ["prazo_conservacao_anos", "plazo_conservacion_anos", "plazo_anos", "anos", "years", "retention_years"],
                     "meses": ["prazo_conservacao_meses", "plazo_conservacion_meses", "plazo_meses", "meses", "months", "retention_months"],
                     "desde": ["contado_desde", "desde", "counted_from", "inicio_del_plazo"],
                     "fuente": ["fonte", "fuente", "norma", "source"]},
    "usos_ia": {"uso": ["uso", "uso_ia", "uso_de_ia", "id_uso", "uso_id", "caso_de_uso", "id_caso_de_uso", "ai_use", "ai_use_id", "use_case", "use_case_id", "id", "codigo"],
                "datos_personales": ["datos_personales", "dados_pessoais", "procesa_datos_personales", "personal_data", "pii"],
                "sistema": ["sistema", "plataforma", "system", "platform"],
                "datos": ["datos", "dados", "datos_que_procesa", "conjuntos", "data", "datasets"],
                "base_legal": ["base_legal", "base_juridica", "base_de_licitud", "fundamento_legal", "legal_basis", "lawful_basis"],
                "evaluacion_impacto": ["evaluacion_impacto", "evaluacion_de_impacto", "eipd", "dpia", "pia", "ripd", "avaliacao_de_impacto", "impact_assessment"],
                "dueno": ["dueno", "dono", "responsable", "propietario", "owner", "business_owner"]},
}
REQ = {"usos_ia": ["uso", "datos_personales"], "catalogo": ["conjunto"], "registro": ["conjunto"], "glosario": ["termino"], "linaje": ["indicador"],
       "fuente": ["indicador", "corte", "valor"], "reglas": ["regla", "dato"], "resultados": ["regla", "resultado"], "criticos": ["dato"],
       "operaciones": ["operacion"], "conservacion": ["tipo"]}
PATRONES = {"catalogo": ("catalogo", "catalog"), "registro": ("registro_de_bases", "registro_bases", "bases_personales", "rnbd"),
            "glosario": ("glosario", "glossario", "glossary"), "linaje": ("linaje", "linhagem", "lineage"),
            "fuente": ("cifras_fuente", "valores_fuente", "cifras_fonte", "valores_fonte", "source_figures"),
            "reglas": ("reglas_calidad", "reglas_de_calidad", "regras_qualidade", "regras_de_qualidade", "quality_rules", "regras", "reglas"),
            "resultados": ("resultados_calidad", "resultados_de_calidad", "resultados_qualidade", "resultados_de_qualidade", "quality_results", "resultados"),
            "criticos": ("datos_criticos", "dados_criticos", "critical_data"),
            "conservacion": ("conservacao", "conservacion", "plazos_de_conservacion", "retencion", "retention"),
            "operaciones": ("ropa", "operacoes_tratamento", "operacoes_de_tratamento", "operaciones_tratamiento", "operaciones_de_tratamiento",
                            "actividades_de_tratamiento", "registro_de_actividades", "processing_activities", "records_of_processing")}
# Cada tabla en su carpeta; la segunda es la que le da el requerimiento de la fase 3 (sección 6, en portugués).
CARPETA = {"catalogo": ("10-catalogo",), "registro": ("10-catalogo",), "glosario": ("00-referencia", "00-marco"), "linaje": ("30-calidad", "30-linhagem"),
           "fuente": ("30-calidad", "30-linhagem"), "reglas": ("30-calidad", "40-qualidade"), "resultados": ("30-calidad", "40-qualidade"),
           "criticos": ("30-calidad", "40-qualidade"), "operaciones": ("10-catalogo",), "conservacion": ("00-referencia", "00-marco")}
ALTERNAS = {"00-referencia": ("00-marco",), "30-calidad": ("30-linhagem", "40-qualidade")}


def tabla(cfg: dict, que: str, no_proc: list) -> Hoja | None:
    docs = cfg["_docs"]
    rutas = next((r for c in CARPETA[que] if (r := hallar(docs / c, *PATRONES[que]))), [])
    if not rutas:
        return None
    t = Hoja(rutas[-1], REQ[que], [c for c in ALIAS[que] if c not in REQ[que]], ALIAS[que], (cfg.get("columns") or {}).get(que))
    if t.faltan:
        no_proc.append({"archivo": rel(t.ruta, docs), "motivo": tx('{0}: no trae una columna reconocible para {1}; di cuál es en la configuración (columns.{2})', que, ', '.join(t.faltan), que)})
        return None
    return t


def tabla_en(cfg: dict, que: str, otra: Hoja | None) -> Hoja | None:
    """La tabla `que` leída de otra que la trae junto con lo suyo —el linaje con las cifras de la fuente, las reglas con su
    resultado—, cuando no viene aparte. Si esa otra no trae sus columnas, no hay tabla y no se dice nada: falta la de siempre."""
    if otra is None:
        return None
    t = Hoja(otra.ruta, REQ[que], [c for c in ALIAS[que] if c not in REQ[que]], ALIAS[que], (cfg.get("columns") or {}).get(que))
    return None if t.faltan else t


# ================================================================ la configuración

DEFECTOS = {"report": {"language": "es"}, "methodology": {"tolerance_pct": 0.5}}
SEVERIDAD = {
    "figure_differs_from_source": 1, "personal_data_unregistered": 1, "figure_without_source": 1,
    "dataset_without_owner": 2, "retention_exceeded": 2, "cutoff_mismatch": 2, "lineage_broken": 2, "quality_rule_below_threshold": 2,
    "quality_rule_not_run": 2, "critical_data_without_rule": 2,
    "dataset_without_classification": 3, "policy_review_overdue": 3, "term_not_in_glossary": 3,
    "processing_without_legal_basis": 1, "processing_without_retention_term": 2, "catalog_review_overdue": 3, "processing_review_overdue": 3,
    "regulatory_report_late": 1, "regulatory_figure_differs": 1, "regulatory_report_due": 2,
    "ai_use_personal_data_without_basis": 1, "ai_use_without_impact_assessment": 2, "ai_use_without_owner": 2,
}
N.SEVERIDAD.update(SEVERIDAD)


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
    if not re.fullmatch(r"\d{4}-\d{2}", str(cfg.get("period") or "")):
        p.append(tx('period vacío: el periodo que se evalúa, AAAA-MM'))
    if rol == "ariadna" and numero(metodologia(cfg).get("tolerance_pct")) is None:
        p.append(tx('methodology.tolerance_pct vacío: la diferencia, en porcentaje, que la política de datos tolera entre una cifra y su fuente'))
    return p


def _ficha(cfg: dict, rol: str, periodo: str) -> dict:
    return leer_json(cfg["_estado"] / SUB[rol] / periodo / "ficha.json", {}) or {}


def _archivo(src) -> str:
    return str(src or "").split(",")[0].strip()


def _cita(src) -> dict | None:
    return {"archivo": _archivo(src)} if src else None


def _informe(src) -> str:
    """El identificador de un informe en una clave: el nombre de su archivo, sin extensión."""
    return norm(Path(_archivo(src)).stem)


def _sin_ficha(docs: Path, carpeta: str, citadas: set, aviso: str) -> list[str]:
    """Los documentos escritos de una carpeta que la ficha no cita: se le dice a quien la escribe."""
    out = []
    citadas = {_archivo(s) for s in citadas}
    for p in sorted(x for c in (carpeta,) + ALTERNAS.get(carpeta, ()) if (docs / c).is_dir() for x in (docs / c).rglob("*")
                    if x.is_file() and not x.name.startswith(".")):
        if p.suffix.lower() in (".csv", ".xlsx"):
            continue
        if rel(p, docs) not in citadas:
            out.append(tx('{0} no está en la ficha: {1}', rel(p, docs), aviso))
    return out


def _meses_atras(d: dt.date, n: float) -> dt.date:
    m = d.year * 12 + d.month - 1 - int(n)
    return dt.date(m // 12, m % 12 + 1, min(d.day, 28))


# ================================================================ Custodia · el gobierno

def custodia(cfg: dict, periodo: str, hoy: dt.date) -> dict:
    N._PAIS[0] = N.pais_de(cfg)
    docs = cfg["_docs"]
    ficha = _ficha(cfg, "custodia", periodo)
    al: list[dict] = []
    no_proc: list[dict] = []
    cat, reg, glo, ops, cons = (tabla(cfg, q, no_proc) for q in ("catalogo", "registro", "glosario", "operaciones", "conservacion"))
    if cat is None and not any(x["motivo"].startswith("catalogo") for x in no_proc):
        no_proc.append({"archivo": "10-catalogo", "motivo": tx('no está la exportación del catálogo de datos: sin ella no se calcula el gobierno de los conjuntos')})
    politicas, plazos, terminos = ficha.get("policies") or [], ficha.get("retention") or [], ficha.get("report_terms") or []
    citadas = {str(x.get("source")) for x in politicas + plazos + terminos} | {str(s) for s in ficha.get("reviewed") or []}
    problemas = _sin_ficha(docs, "00-referencia", citadas, tx('es una política o un documento de referencia; corre governance-scan'))
    problemas += _sin_ficha(docs, "20-informes", citadas, tx('es un informe con términos que el glosario tiene que definir; corre governance-scan'))
    for x in politicas:
        if not (x.get("name") and x.get("source")):
            problemas.append(tx('una política de la ficha no trae nombre o cita: {0}', json.dumps(x, ensure_ascii=False)[:160]))
    filas = cat.filas if cat else []
    conjuntos = []
    # 1 y 2 · Cada conjunto con su dueño y su clasificación.
    for x in filas:
        cid, cita = x["conjunto"], cat.cita(x, docs)
        nom = f"{cid} · {x.get('nombre') or ''}".strip(" ·")
        conjuntos.append({"conjunto": cid, "nombre": x.get("nombre"), "dueno": x.get("dueno"), "clasificacion": x.get("clasificacion"),
                          "tipo": x.get("tipo"), "personales": _si(x.get("personales")), "antiguo": iso(fecha(x.get("antiguo")))})
        if not x.get("dueno"):
            al.append(alerta("dataset_without_owner", tx('{0}: el catálogo no le asigna un dueño de negocio', nom), cita, clave=f"dueno:{cid}"))
        if not x.get("clasificacion"):
            al.append(alerta("dataset_without_classification", tx('{0}: el catálogo no trae su clasificación de confidencialidad', nom), cita,
                             responsable=x.get("dueno") or None, clave=f"clasificacion:{cid}"))
        # 2b · El registro del conjunto contra la periodicidad de revisión del catálogo que fija la política (requerimiento 6.2).
        rev, cada = fecha(x.get("revision")), numero(ficha.get("catalog_review_months"))
        if rev and cada and _meses_atras(hoy, cada) > rev:
            al.append(alerta("catalog_review_overdue", tx('{0}: su registro en el catálogo se revisó el {1} y la política pide revisarlo cada {2} meses', nom, iso(rev), int(cada)),
                             [cita] + ([_cita(ficha.get("catalog_review_source"))] if ficha.get("catalog_review_source") else []),
                             responsable=x.get("dueno") or None, dias=(hoy - rev).days, clave=f"revision:{cid}"))
    # 3 · Cada política contra su fecha de revisión.
    revisiones = []
    for x in politicas:
        prox = fecha(x.get("next_review"))
        revisiones.append({"politica": x.get("name"), "aprobada": iso(fecha(x.get("approved"))), "revision": iso(prox), "fuente": _archivo(x.get("source"))})
        if prox and prox < hoy:
            al.append(alerta("policy_review_overdue", tx('{0}: su revisión tocaba el {1} y no hay una versión posterior', x.get('name'), iso(prox)), _cita(x.get("source")),
                             dias=(hoy - prox).days, clave=f"politica:{norm(x.get('name'))}"))
        elif not prox:
            no_proc.append({"archivo": _archivo(x.get("source")) or "ficha", "motivo": tx('{0}: la ficha no trae su fecha de revisión', x.get('name'))})
    # 4 · Lo que se conserva contra el plazo de la política.
    meses = {norm(x.get("type")): numero(x.get("months")) for x in plazos if numero(x.get("months")) is not None}
    fuente_plazo = {norm(x.get("type")): x.get("source") for x in plazos}
    # La tabla de conservación (requerimiento 6.3): cuenta el plazo que corre desde el registro del dato; el que corre desde un
    # evento que el catálogo no trae —el fin de la relación— no se calcula.
    for x in cons.filas if cons else []:
        t = norm(x["tipo"])
        m = numero(x.get("meses")) or ((numero(x.get("anos")) or 0) * 12) or None
        desde = norm(x.get("desde"))
        if t in meses or not m:
            continue
        if desde and not any(k in desde for k in ("registro", "record", "criacao", "creacion", "coleta", "recoleccion", "captura", "creation")):
            continue
        meses[t] = m
        fuente_plazo[t] = cons.cita(x, docs)
    # Cuando el catálogo no trae el tipo de dato, la ficha dice qué conjuntos cubre cada plazo de la política (`datasets`).
    por_conjunto = {norm(c): norm(x.get("type")) for x in plazos if numero(x.get("months")) is not None for c in (x.get("datasets") or [])}
    conservacion = []

    def _tipo_de_politica(t):
        # El catálogo suele nombrar el tipo corto («Leads») y la política largo («Prospectos y Leads Comerciales»):
        # vale el único plazo cuyas palabras contienen todas las del catálogo (prefijo de 5 letras, por variantes de escritura).
        pal = lambda v: {w[:5] for w in re.split(r"[^a-z0-9]+", v) if len(w) >= 3 and w not in ("de", "del", "los", "las", "and", "the")}
        q = pal(t)
        cand = [k for k in meses if q and q <= pal(k)] if t else []
        return cand[0] if len(cand) == 1 else t

    for x in filas:
        tipo, antiguo = norm(x.get("tipo")), fecha(x.get("antiguo"))
        if tipo and tipo not in meses:
            tipo = _tipo_de_politica(tipo)
        if tipo not in meses and norm(x["conjunto"]) in por_conjunto:
            tipo = por_conjunto[norm(x["conjunto"])]
            x = {**x, "tipo": next((y.get("type") for y in plazos if norm(y.get("type")) == tipo), x.get("tipo"))}
        if not tipo or tipo not in meses or not antiguo:
            continue
        limite = _meses_atras(hoy, meses[tipo])
        conservacion.append({"conjunto": x["conjunto"], "tipo": x.get("tipo"), "meses": meses[tipo], "antiguo": iso(antiguo), "limite": iso(limite)})
        if antiguo < limite:
            al.append(alerta("retention_exceeded", tx('{0} · {1}: conserva registros desde el {2}, y la política fija {3} meses para «{4}»: todo lo anterior al {5} pasó su plazo', x['conjunto'], x.get('nombre') or '', iso(antiguo), int(meses[tipo]), x.get('tipo'), iso(limite)),
                             [cat.cita(x, docs)] + ([fuente_plazo[tipo] if isinstance(fuente_plazo[tipo], dict) else _cita(fuente_plazo[tipo])]
                                                   if fuente_plazo.get(tipo) else []),
                             responsable=x.get("dueno") or None, dias=(limite - antiguo).days, clave=f"conservacion:{x['conjunto']}"))
    # 5 · Cada término de los informes contra el glosario.
    glosario = {norm(x["termino"]) for x in (glo.filas if glo else [])}
    if terminos and glo is None:
        no_proc.append({"archivo": "00-referencia", "motivo": tx('no está el glosario de negocio: sin él no se sabe qué término de los informes está definido')})
    vistos = set()
    lista_terminos = []
    for x in terminos:
        t = norm(x.get("term"))
        if not t or t in vistos:
            continue
        vistos.add(t)
        # El glosario puede definir el término con otras palabras: la ficha dice cuál de sus términos es (`glossary_term`), y ese tiene que estar.
        g = norm(x.get("glossary_term"))
        definido = (g in glosario) if g else (t in glosario)
        lista_terminos.append({"termino": x.get("term"), "informe": _archivo(x.get("source")), "definido": definido,
                               "en_glosario": x.get("glossary_term") or None})
        if glo is not None and not definido:
            al.append(alerta("term_not_in_glossary", tx('«{0}»: el informe lo usa y el glosario de negocio no lo define', x.get('term')), _cita(x.get("source")),
                             clave=f"termino:{t}"))
    # 6 · Cada conjunto con datos personales contra el registro de bases de la organización.
    # Sin registro de bases, el de la organización es el de las operaciones de tratamiento (LGPD art. 37): un conjunto con datos
    # personales que ninguna operación trata no está registrado.
    registro = reg if reg is not None else ops
    registrados = {norm(x.get("conjunto")) for x in (registro.filas if registro else []) if x.get("conjunto")}
    nombre_registro = (tx('registro de bases de datos personales de la organización') if reg is not None
                       else tx('registro de las operaciones de tratamiento de la organización'))
    personales = []
    for x in filas:
        # Datos personales: lo dice la columna, o la clasificación (personal, sensible) (CDO-12).
        if not (_si(x.get("personales")) or _es_personal(x.get("clasificacion"))):
            continue
        dentro = norm(x["conjunto"]) in registrados or _si(x.get("en_registro"))
        personales.append({"conjunto": x["conjunto"], "nombre": x.get("nombre"), "registrado": dentro})
        if registro is None:
            continue
        if not dentro:
            al.append(alerta("personal_data_unregistered", tx('{0} · {1}: el catálogo dice que tiene datos personales y no está en el {2}', x['conjunto'], x.get('nombre') or '', nombre_registro), [cat.cita(x, docs), {"archivo": rel(registro.ruta, docs)}],
                             responsable=x.get("dueno") or None, clave=f"personales:{x['conjunto']}"))
    # 7 · Cada operación de tratamiento con su base legal y su plazo de conservación.
    operaciones = []
    for x in ops.filas if ops else []:
        oid, cita = x["operacion"], ops.cita(x, docs)
        nom = f"{oid} · {x.get('proceso') or x.get('finalidad') or ''}".strip(" ·")
        sin_base, sin_plazo = norm(x.get("base")) in SIN_DEFINIR, norm(x.get("plazo")) in SIN_DEFINIR
        operaciones.append({"operacion": oid, "proceso": x.get("proceso"), "conjunto": x.get("conjunto"), "finalidad": x.get("finalidad"),
                            "base": x.get("base") or None, "plazo": x.get("plazo") or None})
        if sin_base:
            al.append(alerta("processing_without_legal_basis", tx('{0}: el registro de operaciones de tratamiento no le asigna una base legal', nom)
                             + (tx(' (dice «{0}»)', x.get('base')) if x.get("base") else ""), cita, clave=f"base:{oid}"))
        if sin_plazo:
            al.append(alerta("processing_without_retention_term", tx('{0}: el registro de operaciones de tratamiento no fija cuánto se conservan sus datos', nom)
                             + (tx(' (dice «{0}»)', x.get('plazo')) if x.get("plazo") else ""), cita, clave=f"plazo_tratamiento:{oid}"))
        rev, cada = fecha(x.get("revision")), numero(ficha.get("processing_review_months"))
        if rev and cada and _meses_atras(hoy, cada) > rev:
            al.append(alerta("processing_review_overdue", tx('{0}: la operación se revisó el {1} y la política pide revisar el registro cada {2} meses', nom, iso(rev), int(cada)),
                             [cita] + ([_cita(ficha.get("processing_review_source"))] if ficha.get("processing_review_source") else []),
                             dias=(hoy - rev).days, clave=f"revision_operacion:{oid}"))
    if personales and registro is None:
        no_proc.append({"archivo": "10-catalogo", "motivo": tx('no está el registro de bases de datos personales de la organización: sin él no se sabe qué base con datos personales falta')})
    ia_ = usos_ia(cfg)
    al += ia_["alertas"]
    no_proc += ia_["no_procesado"]
    partes = {
        "ai-use-check": {"usos": ia_["usos"]},
        "governance-scan": {"conjuntos": len(conjuntos), "politicas": len(politicas), "terminos": len(lista_terminos), "personales": len(personales),
                            "operaciones": len(operaciones), "fuentes": ["F-01"]},
        "catalog-check": {"conjuntos": conjuntos, "fuentes": ["F-01"]},
        "retention-check": {"politicas": revisiones, "conservacion": conservacion, "operaciones": operaciones, "fuentes": ["F-01"]},
        "glossary-check": {"terminos": lista_terminos, "personales": personales, "operaciones": operaciones,
                           "registro": nombre_registro if registro is not None else None, "fuentes": ["F-01"]},
    }
    vence = sorted(({"fecha": r["revision"], "que": tx('{0} · revisión', r['politica']), "caso": r["politica"], "estado": "pendiente", "comando": "retention-check"}
                    for r in revisiones if r["revision"] and 0 <= (fecha(r["revision"]) - hoy).days <= 30), key=lambda v: (v["fecha"], v["que"]))
    return {"agente": "custodia", "entidad": cfg.get("entity"), "periodo": periodo, "corte": iso(hoy), "hoy": iso(hoy), "partes": partes,
            "alertas": ordenar(al), "no_procesado": no_proc, "record_issues": problemas, "preguntas": ficha.get("questions") or [], "vence": vence}


# ================================================================ Ariadna · la calidad y el linaje

def _iguales(a: float, b: float, tol_pct: float) -> bool:
    base = max(abs(a), abs(b))
    return base == 0 or abs(a - b) <= base * tol_pct / 100


SI = ("si", "sí", "yes", "x", "true", "verdadero", "sim")


def usos_ia(cfg: dict) -> dict:
    """El registro de usos de inteligencia artificial (ai-use-register), en `50-ia/registro.*`: uso,
    sistema, datos, datos_personales, base_legal, evaluacion_impacto y dueno. Un uso sin dueño, uno que
    procesa datos personales sin base legal o sin evaluación de impacto es una señal. Los datos que
    procesa cada uso los dice el registro de la organización; el código no los deduce."""
    docs = cfg["_docs"]
    out = {"usos": [], "alertas": [], "no_procesado": []}
    f = N.buscar(docs / "50-ia", "registro") or N.buscar(docs / "50-ia", "usos")
    if not f:
        return out
    t = Hoja(f[0], REQ["usos_ia"], [c for c in ALIAS["usos_ia"] if c not in REQ["usos_ia"]], ALIAS["usos_ia"], (cfg.get("columns") or {}).get("ai_uses"))
    if t.faltan:
        out["no_procesado"].append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        return out
    for x in t.filas:
        pers = norm(x["datos_personales"]) in SI
        k, cita = norm(x["uso"]), t.cita(x, docs)
        out["usos"].append({"uso": x["uso"], "sistema": x.get("sistema") or None, "datos": x.get("datos") or None, "personales": pers,
                            "base_legal": x.get("base_legal") or None, "evaluacion_impacto": x.get("evaluacion_impacto") or None, "dueno": x.get("dueno") or None})
        if not (x.get("dueno") or "").strip():
            out["alertas"].append(alerta("ai_use_without_owner", tx('{0}: el uso de IA no tiene dueño', x['uso']), cita, clave=f"ia_dueno:{k}"))
        if pers and not (x.get("base_legal") or "").strip():
            out["alertas"].append(alerta("ai_use_personal_data_without_basis", tx('{0}: procesa datos personales y el registro no le asigna una base legal', x['uso']),
                                         cita, responsable=x.get("dueno") or None, clave=f"ia_base:{k}"))
        if pers and not (x.get("evaluacion_impacto") or "").strip():
            out["alertas"].append(alerta("ai_use_without_impact_assessment", tx('{0}: procesa datos personales y no tiene evaluación de impacto', x['uso']),
                                         cita, responsable=x.get("dueno") or None, clave=f"ia_impacto:{k}"))
    return out


def reportes_regulatorios(cfg: dict, hoy: dt.date, tol: float) -> dict:
    """Los reportes a los supervisores, en `40-reportes/`: `calendario.*` (reporte, supervisor,
    fecha_limite, transmitido, responsable, formato) y `cifras.*` (reporte, rubro, valor_reportado,
    valor_contable, fuente). Cada reporte contra su fecha límite y cada cifra reportada contra la de la
    contabilidad, con la tolerancia de la metodología."""
    docs = cfg["_docs"]
    out = {"reportes": [], "cifras": 0, "alertas": [], "no_procesado": []}
    carpeta = docs / "40-reportes"
    aviso = numero((cfg.get("regulatory") or {}).get("warning_days"))
    aviso = 10 if aviso is None else aviso
    fc = N.buscar(carpeta, "calendario")
    if fc:
        t = N.Tabla(fc[0], ["reporte", "fecha_limite"], ["supervisor", "transmitido", "responsable", "formato"], (cfg.get("columns") or {}).get("regulatory_calendar"))
        if t.faltan:
            out["no_procesado"].append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        else:
            for x in t.filas:
                lim, f_tx = fecha(x["fecha_limite"]), fecha(x.get("transmitido"))
                cita = t.cita(x, docs)
                quien = x.get("responsable") or None
                out["reportes"].append({"reporte": x["reporte"], "supervisor": x.get("supervisor"), "limite": iso(lim), "transmitido": iso(f_tx), "responsable": quien})
                if lim and f_tx and f_tx > lim:
                    out["alertas"].append(alerta("regulatory_report_late", tx('{0} ({1}): se transmitió el {2} y vencía el {3}', x['reporte'], x.get('supervisor') or 'supervisor', iso(f_tx), iso(lim)),
                                                 cita, responsable=quien, dias=(f_tx - lim).days, clave=f"reporte:{norm(x['reporte'])}:{iso(lim)}"))
                elif lim and not f_tx and lim < hoy:
                    out["alertas"].append(alerta("regulatory_report_late", tx('{0} ({1}): vencía el {2} y no tiene fecha de transmisión', x['reporte'], x.get('supervisor') or 'supervisor', iso(lim)),
                                                 cita, responsable=quien, dias=(hoy - lim).days, clave=f"reporte:{norm(x['reporte'])}:{iso(lim)}"))
                elif lim and not f_tx and (lim - hoy).days <= aviso:
                    out["alertas"].append(alerta("regulatory_report_due", tx('{0} ({1}): vence el {2}, en {3} días', x['reporte'], x.get('supervisor') or 'supervisor', iso(lim), (lim - hoy).days),
                                                 cita, responsable=quien, dias=(lim - hoy).days, clave=f"reporte:{norm(x['reporte'])}:{iso(lim)}"))
    ff = N.buscar(carpeta, "cifras")
    if ff:
        t = N.Tabla(ff[0], ["reporte", "rubro", "valor_reportado", "valor_contable"], ["fuente"], (cfg.get("columns") or {}).get("regulatory_figures"))
        if t.faltan:
            out["no_procesado"].append({"archivo": rel(t.ruta, docs), "motivo": tx('faltan las columnas {0}', ', '.join(t.faltan))})
        else:
            for x in t.filas:
                out["cifras"] += 1
                vr, vc = numero(x["valor_reportado"]), numero(x["valor_contable"])
                if vr is None or vc is None:
                    continue
                dif_pct = abs(vr - vc) / abs(vc) * 100 if vc else (0.0 if vr == vc else 100.0)
                if dif_pct > tol:
                    out["alertas"].append(alerta("regulatory_figure_differs", tx('{0} · {1}: se reportó {2} y la contabilidad dice {3} ({4:.2f} %, la tolerancia es {5:g} %)', x['reporte'], x['rubro'], _n(vr), _n(vc), dif_pct, tol),
                                                 t.cita(x, docs), vr - vc, clave=f"cifra:{norm(x['reporte'])}:{norm(x['rubro'])}"))
    return out


def ariadna(cfg: dict, periodo: str, hoy: dt.date) -> dict:
    N._PAIS[0] = N.pais_de(cfg)
    docs = cfg["_docs"]
    ficha = _ficha(cfg, "ariadna", periodo)
    al: list[dict] = []
    no_proc: list[dict] = []
    tol = numero(metodologia(cfg).get("tolerance_pct"))
    tol = 0.0 if tol is None else tol
    lin, fue, reglas, res, crit = (tabla(cfg, q, no_proc) for q in ("linaje", "fuente", "reglas", "resultados", "criticos"))
    # Una exportación que trae el linaje con la cifra de la fuente, o la regla con su resultado, en la misma tabla (Informatica, Collibra).
    fue = fue or tabla_en(cfg, "fuente", lin)
    res = res or tabla_en(cfg, "resultados", reglas)
    cifras = ficha.get("figures") or []
    citadas = {str(x.get("source")) for x in cifras} | {str(s) for s in ficha.get("reviewed") or []}
    problemas = _sin_ficha(docs, "20-informes", citadas, tx('es un informe con cifras; corre lineage-scan'))
    for x in cifras:
        if not (x.get("indicator") and x.get("source")) or numero(x.get("value")) is None:
            problemas.append(tx('una cifra de la ficha no trae indicador, valor o cita: {0}', json.dumps(x, ensure_ascii=False)[:160]))
    pasos = {}
    for x in lin.filas if lin else []:
        pasos.setdefault(norm(x["indicador"]), []).append(x)
    valores = {}
    for x in fue.filas if fue else []:
        v, c = numero(x.get("valor")), fecha(x.get("corte"))
        if v is not None and c:
            valores.setdefault(norm(x["indicador"]), []).append((c, v, x))
    if cifras and lin is None and fue is None:
        no_proc.append({"archivo": "30-calidad", "motivo": tx('no están el linaje ni las cifras de la fuente: sin ellos no se contrasta ninguna cifra')})
    # 1, 2 y 3 · Cada cifra del informe contra su fuente, su corte y su linaje.
    revisadas = []
    for x in cifras:
        ind, v, corte = norm(x.get("indicator")), numero(x.get("value")), fecha(x.get("cutoff"))
        if not ind or v is None:
            continue
        inf = _informe(x.get("source"))
        nom = tx('«{0}» del informe {1}', x.get('indicator'), _archivo(x.get('source')))
        tiene = ind in pasos or ind in valores
        en_corte = next(((c, w, y) for c, w, y in valores.get(ind, []) if c == corte), None)
        otro = next(((c, w, y) for c, w, y in valores.get(ind, []) if c != corte and _iguales(v, w, tol)), None)
        estado = "coincide"
        if not tiene:
            estado = "sin fuente"
            al.append(alerta("figure_without_source", tx('{0}: {1} no tiene fuente en el linaje ni en las cifras de la fuente exportadas', nom, _n(v)), _cita(x.get("source")),
                             monto=v, clave=f"fuente:{inf}:{ind}"))
        elif en_corte and _iguales(v, en_corte[1], tol):
            estado = "coincide"
        elif otro:
            estado = "otro corte"
            al.append(alerta("cutoff_mismatch", tx('{0}: el informe declara el corte {1}, y su cifra, {2}, es la de la fuente al {3}', nom, iso(corte) or tx('sin fecha'), _n(v), iso(otro[0])),
                             [_cita(x.get("source")), fue.cita(otro[2], docs)], monto=v, clave=f"corte:{inf}:{ind}"))
        elif en_corte:
            estado = "distinta"
            dif = v - en_corte[1]
            al.append(alerta("figure_differs_from_source", tx('{0}: el informe trae {1} y la fuente {2} al mismo corte, {3}: una diferencia de {4}, más allá de la tolerancia del {5:g} %', nom, _n(v), _n(en_corte[1]), iso(corte), _n(dif), tol), [_cita(x.get("source")), fue.cita(en_corte[2], docs)],
                             monto=abs(dif), clave=f"cifra:{inf}:{ind}"))
        else:
            estado = "sin cifra al corte"
            no_proc.append({"archivo": _archivo(x.get("source")), "motivo": tx('«{0}»: las cifras de la fuente no traen su valor al corte {1}', x.get('indicator'), iso(corte) or tx('sin fecha'))})
        revisadas.append({"informe": _archivo(x.get("source")), "indicador": x.get("indicator"), "valor": v, "corte": iso(corte),
                          "fuente": en_corte[1] if en_corte else None, "estado": estado})
    # 4 · Cada paso del linaje con su sistema de origen.
    linaje = []
    for ind, ps in sorted(pasos.items()):
        # Sin columna de sistema (requerimiento 6.8), el origen de la cifra es su conjunto.
        rotos = [p for p in ps if not (p.get("sistema") if "sistema" in lin.mapa else p.get("conjunto"))]
        linaje.append({"indicador": ps[0]["indicador"], "pasos": len(ps), "rotos": [p.get("paso") or str(p["_fila"]) for p in rotos]})
        for p in rotos:
            al.append(alerta("lineage_broken", tx('«{0}»: el paso {1} del linaje no tiene su ', p['indicador'], p.get('paso') or tx('(sin número)'))
                             + ("sistema" if "sistema" in lin.mapa else "conjunto") + tx(' de origen'), lin.cita(p, docs),
                             clave=f"linaje:{ind}:{norm(p.get('paso') or p['_fila'])}"))
    # 5, 6 y 7 · Cada regla de calidad contra su umbral y su corrida, y cada dato crítico con su regla.
    criticos = {norm(x["dato"]): x for x in (crit.filas if crit else [])}
    resultado = {}
    for x in res.filas if res else []:
        if not x.get("periodo") or str(x.get("periodo"))[:7] == periodo:
            resultado[norm(x["regla"])] = x
    lista_reglas = []
    for x in reglas.filas if reglas else []:
        rid = x["regla"]
        r = resultado.get(norm(rid))
        valor, umbral = numero(r.get("resultado")) if r else None, numero(x.get("umbral"))
        critico = norm(x.get("dato")) in criticos
        lista_reglas.append({"regla": rid, "dato": x.get("dato"), "critico": critico, "umbral": umbral, "resultado": valor})
        if r is None:
            if critico:
                al.append(alerta("quality_rule_not_run", tx('{0} sobre {1}, un dato crítico: no tiene resultado en el periodo {2}', rid, x.get('dato'), periodo), reglas.cita(x, docs),
                                 responsable=criticos[norm(x.get("dato"))].get("dueno") or None, clave=f"corrida:{rid}"))
            continue
        if valor is not None and umbral is not None and valor < umbral:
            al.append(alerta("quality_rule_below_threshold", tx('{0} sobre {1}: dio {2:g} en el periodo y su umbral es {3:g}', rid, x.get('dato'), valor, umbral),
                             [reglas.cita(x, docs), res.cita(r, docs)], clave=f"umbral:{rid}"))
    con_regla = {norm(x.get("dato")) for x in (reglas.filas if reglas else [])}
    sin_regla = []
    for k, x in criticos.items():
        if reglas is not None and k not in con_regla:
            sin_regla.append(x["dato"])
            al.append(alerta("critical_data_without_rule", tx('{0}: está marcado como dato crítico y ninguna regla de calidad lo mide', x['dato']), crit.cita(x, docs),
                             responsable=x.get("dueno") or None, clave=f"critico:{k}"))
    fuentes = ["F-01", "F-03"] + (["F-02"] if any(a["signal"] in ("figure_differs_from_source", "cutoff_mismatch", "figure_without_source") for a in al) else [])
    reg = reportes_regulatorios(cfg, hoy, tol)
    al += reg.pop("alertas")
    no_proc += reg.pop("no_procesado")
    partes = {
        "regulatory-reports": reg,
        "lineage-scan": {"cifras": len(revisadas), "indicadores": len(linaje), "reglas": len(lista_reglas), "fuentes": fuentes},
        "figure-check": {"cifras": revisadas, "tolerancia": tol, "fuentes": ["F-01", "F-02"]},
        "lineage-check": {"linaje": linaje, "fuentes": ["F-01"]},
        "rule-check": {"reglas": lista_reglas, "sin_regla": sin_regla, "fuentes": ["F-01", "F-03"]},
    }
    return {"agente": "ariadna", "entidad": cfg.get("entity"), "periodo": periodo, "corte": iso(hoy), "hoy": iso(hoy), "partes": partes,
            "alertas": ordenar(al), "no_procesado": no_proc, "record_issues": problemas, "preguntas": ficha.get("questions") or [], "vence": []}


# ================================================================ el reporte

SENALES_DE = {
    "catalog-check": {"dataset_without_owner", "dataset_without_classification", "catalog_review_overdue"},
    "retention-check": {"policy_review_overdue", "retention_exceeded", "processing_without_retention_term"},
    "glossary-check": {"term_not_in_glossary", "personal_data_unregistered", "processing_without_legal_basis", "processing_review_overdue"},
    "figure-check": {"figure_without_source", "figure_differs_from_source", "cutoff_mismatch"},
    "lineage-check": {"lineage_broken"},
    "rule-check": {"quality_rule_below_threshold", "quality_rule_not_run", "critical_data_without_rule"},
    "regulatory-reports": {"regulatory_report_late", "regulatory_report_due", "regulatory_figure_differs"},
    "ai-use-check": {"ai_use_without_owner", "ai_use_personal_data_without_basis", "ai_use_without_impact_assessment"},
}


def reporte(r: dict, comando: str, version: str) -> str:
    return marco_reporte(r, comando, version, agente=NOMBRE.get(r.get("agente"), r.get("agente")), senales=SENALES_DE.get(comando),
                         alcance=tx('periodo {0}', r['periodo']), cuerpo=_cuerpo, familia="criterio-cdo")


def _sn(b) -> str:
    return "sí" if b else "no"


def _n(v) -> str:
    """Una cifra con sus decimales cuando los tiene: 1,485,200,000 · 3.42 · -0.16."""
    if v is None:
        return "—"
    return f"{v:,.0f}" if float(v).is_integer() or abs(v) >= 1000 else f"{v:,.4f}".rstrip("0").rstrip(".")


def _cuerpo(r: dict, comando: str, p: dict | None) -> list[str]:
    l: list[str] = []
    if comando == "ai-use-check" and p:
        if p["usos"]:
            l += [tx('| Uso | Sistema | Datos | Datos personales | Base legal | Evaluación de impacto | Dueño |'), "|---|---|---|---|---|---|---|"]
            l += [f"| {x['uso']} | {x['sistema'] or '—'} | {x['datos'] or '—'} | {'sí' if x['personales'] else 'no'} | {x['base_legal'] or '—'} | "
                  f"{x['evaluacion_impacto'] or '—'} | {x['dueno'] or '—'} |" for x in p["usos"]]
            l.append("")
        else:
            l += [tx('No hay registro de usos de inteligencia artificial en `50-ia/`.'), ""]
        return l
    if comando == "regulatory-reports" and p:
        if p["reportes"]:
            l += [tx('| Reporte | Supervisor | Vence | Transmitido | Responsable |'), "|---|---|---|---|---|"]
            l += [f"| {x['reporte']} | {x['supervisor'] or '—'} | {x['limite'] or '—'} | {x['transmitido'] or '—'} | {x['responsable'] or '—'} |" for x in sorted(p["reportes"], key=lambda x: x["limite"] or "9999")]
            l.append("")
        l += [tx('**Cifras reportadas cruzadas con la contabilidad:** {0}', p['cifras']), ""]
        return l
    if not p:
        return l
    if comando == "governance-scan":
        l += [tx('**Conjuntos en el catálogo:** {0} · **Con datos personales:** {1} · **Políticas en la ficha:** {2} · **Términos de los informes:** {3}.', p['conjuntos'], p['personales'], p['politicas'], p['terminos']), ""]
    elif comando == "catalog-check":
        l += [tx('| Conjunto | Dueño | Clasificación | Tipo | Datos personales |'), "|---|---|---|---|---|"]
        l += [f"| {x['conjunto']} · {x['nombre'] or ''} | {x['dueno'] or '—'} | {x['clasificacion'] or '—'} | {x['tipo'] or '—'} | {_sn(x['personales'])} |" for x in p["conjuntos"]]
        l += ["", tx('El dueño y la clasificación los asigna el área: aquí se dice cuál falta.'), ""]
    elif comando == "retention-check":
        l += [tx('| Política | Aprobada | Revisión | Documento |'), "|---|---|---|---|"]
        l += [f"| {x['politica']} | {x['aprobada'] or '—'} | {x['revision'] or '—'} | `{x['fuente']}` |" for x in p["politicas"]]
        if p["conservacion"]:
            l += ["", tx('| Conjunto | Tipo | Plazo | Registro más antiguo | Lo que vence antes del |'), "|---|---|---|---|---|"]
            l += [tx('| {0} | {1} | {2} meses | {3} | {4} |', x['conjunto'], tv(x['tipo']), int(x['meses']), x['antiguo'], x['limite']) for x in p["conservacion"]]
        if p.get("operaciones"):
            l += ["", tx('| Operación de tratamiento | Conjunto | Plazo de conservación |'), "|---|---|---|"]
            l += [f"| {x['operacion']} · {x['proceso'] or ''} | {x['conjunto'] or '—'} | {x['plazo'] or '—'} |" for x in p["operaciones"]]
        l += ["", tx('Qué se borra o se archiva lo decide el dueño del dato con la política: aquí se dice qué pasó su plazo.'), ""]
    elif comando == "glossary-check":
        if p["terminos"]:
            l += [tx('| Término | Informe | En el glosario |'), "|---|---|---|"] + [f"| {x['termino']} | `{x['informe']}` | {_sn(x['definido'])} |" for x in p["terminos"]]
            l.append("")
        if p["personales"]:
            col = tx('En el registro de operaciones') if (p.get("registro") or "").startswith("registro de las operaciones") else tx('En el registro de bases')
            l += [tx('| Conjunto con datos personales | {0} |', col), "|---|---|"] + [f"| {x['conjunto']} · {x['nombre'] or ''} | {_sn(x['registrado'])} |" for x in p["personales"]]
            l.append("")
        if p.get("operaciones"):
            l += [tx('| Operación de tratamiento | Conjunto | Finalidad | Base legal |'), "|---|---|---|---|"]
            l += [f"| {x['operacion']} · {x['proceso'] or ''} | {x['conjunto'] or '—'} | {x['finalidad'] or '—'} | {x['base'] or '—'} |" for x in p["operaciones"]]
            l.append("")
        l += [tx('Lo que exige la ley de cada país sobre el registro de bases de datos personales y sobre las bases legales lo confirma el área: aquí se compara el catálogo con el registro de la organización y se dice qué operación no tiene base legal o plazo.'), ""]
    elif comando == "lineage-scan":
        l += [tx('**Cifras de los informes en la ficha:** {0} · **Indicadores con linaje:** {1} · **Reglas de calidad:** {2}.', p['cifras'], p['indicadores'], p['reglas']), ""]
    elif comando == "figure-check":
        l += [tx('**Tolerancia de la política de datos:** {0:g} %.', p['tolerancia']), "", tx('| Informe | Indicador | Corte | En el informe | En la fuente | Estado |'), "|---|---|---|---|---|---|"]
        l += [f"| `{x['informe']}` | {x['indicador']} | {x['corte'] or '—'} | {_n(x['valor'])} | {_n(x['fuente'])} | {tv(x['estado'])} |" for x in p["cifras"]]
        l += ["", tx('Cuál cifra es la correcta lo decide quien firma el informe: aquí se dice cuál no coincide con su fuente.'), ""]
    elif comando == "lineage-check":
        l += [tx('| Indicador | Pasos | Pasos sin sistema de origen |'), "|---|---|---|"]
        l += [f"| {x['indicador']} | {x['pasos']} | {', '.join(x['rotos']) or '—'} |" for x in p["linaje"]]
        l.append("")
    elif comando == "rule-check":
        l += [tx('| Regla | Dato | Crítico | Umbral | Resultado del periodo |'), "|---|---|---|---|---|"]
        g = lambda v, vacio: vacio if v is None else format(v, "g")  # noqa: E731
        l += [f"| {tv(x['regla'])} | {x['dato'] or '—'} | {_sn(x['critico'])} | {g(x['umbral'], '—')} | {g(x['resultado'], tx('sin corrida'))} |" for x in p["reglas"]]
        if p["sin_regla"]:
            l += ["", tx('**Datos críticos sin regla:** ') + ", ".join(p["sin_regla"]) + "."]
        l += ["", tx('Los umbrales los fija la política de datos de la organización.'), ""]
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
    nueva = lambda carpeta, desde: [p for c in (carpeta,) + ALTERNAS.get(carpeta, ()) if (docs / c).is_dir() for p in (docs / c).rglob("*")
                                    if p.is_file() and (not desde or dt.date.fromtimestamp(p.stat().st_mtime) >= desde)]  # noqa: E731
    scan = {"custodia": "governance-scan", "ariadna": "lineage-scan"}[rol]
    carpetas = {"custodia": ("10-catalogo", "20-informes"), "ariadna": ("20-informes", "30-calidad")}[rol]
    u = ultima(scan)
    if not u or (hoy - u).days >= 7 or any(nueva(c, u) for c in carpetas) or nueva("00-referencia", u):
        toca.append(scan)
        motivo.append(tx('documentos nuevos o la revisión semanal'))
    r = AGENTE[rol](cfg, periodo, hoy)
    for cmd, senales in SENALES_DE.items():
        if cmd in r["partes"] and any(a["signal"] in senales for a in r["alertas"]) and ultima(cmd) != hoy:
            toca.append(cmd)
            motivo.append(tx('{0} señales abiertas en {1}', sum(1 for a in r['alertas'] if a['signal'] in senales), N.nombre_comando(cmd).lower()))
    return {"toca": toca, "motivo": motivo, "hoy": iso(hoy), "callado": not toca}


AGENTE = {"custodia": custodia, "ariadna": ariadna}


# ================================================================ la línea de comandos

def _rol() -> str:
    return {"criterio-data-quality": "ariadna"}.get(N.plugin(AQUI)["name"], "custodia")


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
    ap = N.argumentos(tx('El motor de Custodia y Ariadna.'))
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

    hoy = dt.date(2026, 11, 25)
    ok("la tolerancia: dentro y fuera", [_iguales(1000, 1004, 0.5), _iguales(1000, 1010, 0.5), _iguales(0, 0, 0)], [True, False, True])
    ok("los meses hacia atrás", [iso(_meses_atras(hoy, 60)), iso(_meses_atras(dt.date(2026, 1, 31), 1))], ["2021-11-25", "2025-12-28"])
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        docs, est = t / "datos" / "e1", t / "estado" / "e1"
        _x(docs / "10-catalogo" / "catalogo_datos.xlsx", [
            ["Conjunto", "Nombre", "Dueño", "Clasificación", "Tipo", "Datos personales", "Dato más antiguo", "Sistema"],
            ["DS-01", "Clientes", "Gerencia comercial", "Confidencial", "Clientes", "Sí", "2015-03-01", "CRM"],
            ["DS-02", "Cartera", "", "Restringida", "Transaccional", "No", "2019-01-01", "Core"],
            ["DS-03", "Proveedores", "Compras", "", "Proveedores", "Sí", "2024-01-01", "ERP"],
            ["DS-04", "Empleados", "Gestión humana", "Confidencial", "Empleados", "Sí", "2023-01-01", "Nómina"]])
        _x(docs / "10-catalogo" / "registro_de_bases_personales.xlsx", [["Conjunto", "Número de registro", "Fecha de registro"],
                                                                         ["DS-01", "RNBD-1", "2020-05-01"], ["DS-04", "RNBD-2", "2023-02-01"]])
        _x(docs / "00-referencia" / "glosario.xlsx", [["Término", "Definición", "Dueño"], ["Cartera vencida", "Saldo con más de 30 días de mora", "Riesgo"]])
        for f in ("00-referencia/politica_de_datos.pdf", "00-referencia/politica_de_conservacion.pdf", "20-informes/informe_junta_2026-10.pdf"):
            (docs / f).parent.mkdir(parents=True, exist_ok=True)
            (docs / f).write_text("doc", encoding="utf-8")
        escribir_json(est / "gobierno" / "2026-11" / "ficha.json", {
            "policies": [{"name": "Política de datos", "approved": "2023-06-01", "next_review": "2025-06-01", "source": "00-referencia/politica_de_datos.pdf"},
                         {"name": "Política de conservación", "approved": "2025-08-01", "next_review": "2027-08-01", "source": "00-referencia/politica_de_conservacion.pdf"}],
            "retention": [{"type": "Clientes", "months": 120, "source": "00-referencia/politica_de_conservacion.pdf"},
                          {"type": "Transaccional", "months": 120, "source": "00-referencia/politica_de_conservacion.pdf"}],
            "report_terms": [{"term": "Cartera vencida", "source": "20-informes/informe_junta_2026-10.pdf"},
                             {"term": "Margen financiero", "source": "20-informes/informe_junta_2026-10.pdf"}]})
        cfg = {"entity": {"id": "900000000", "name": "Prueba", "country": "CO"}, "period": "2026-11", "_docs": docs, "_estado": est,
               "methodology": {"tolerance_pct": 0.5}}
        ok("la configuración de Custodia pasa", revisar_config(cfg, "custodia"), [])
        r = custodia(cfg, "2026-11", hoy)
        ok("Custodia: las señales donde se sembraron, y ninguna de más", sorted((a["signal"], a["key"]) for a in r["alertas"]),
           [("dataset_without_classification", "clasificacion:DS-03"), ("dataset_without_owner", "dueno:DS-02"),
            ("personal_data_unregistered", "personales:DS-03"), ("policy_review_overdue", "politica:politica_de_datos"),
            ("retention_exceeded", "conservacion:DS-01"), ("term_not_in_glossary", "termino:margen_financiero")])
        ok("Custodia: la ficha cita sus documentos", r["record_issues"], [])

        _x(docs / "30-calidad" / "linaje.xlsx", [["Indicador", "Paso", "Sistema de origen", "Conjunto"],
                                                 ["Cartera vencida", "1", "Core", "DS-02"], ["Cartera vencida", "2", "Bodega", "DM-01"],
                                                 ["Clientes activos", "1", "CRM", "DS-01"], ["Clientes activos", "2", "", "DM-02"],
                                                 ["Margen financiero", "1", "ERP", "DS-09"]])
        _x(docs / "30-calidad" / "cifras_fuente.xlsx", [["Indicador", "Corte", "Valor"],
                                                        ["Cartera vencida", "2026-10-31", "1250000000"], ["Cartera vencida", "2026-09-30", "1180000000"],
                                                        ["Clientes activos", "2026-10-31", "84200"], ["Margen financiero", "2026-10-31", "3400000000"],
                                                        ["Margen financiero", "2026-09-30", "3150000000"]])
        _x(docs / "30-calidad" / "reglas_calidad.xlsx", [["Regla", "Dato", "Umbral"], ["RQ-01", "Cliente.documento", "99"], ["RQ-02", "Crédito.saldo", "98"],
                                                        ["RQ-03", "Crédito.fecha_desembolso", "97"]])
        _x(docs / "30-calidad" / "resultados_calidad.xlsx", [["Regla", "Periodo", "Resultado"], ["RQ-01", "2026-11", "99.6"], ["RQ-02", "2026-11", "96.1"]])
        _x(docs / "30-calidad" / "datos_criticos.xlsx", [["Dato", "Dueño"], ["Cliente.documento", "Comercial"], ["Crédito.fecha_desembolso", "Crédito"],
                                                        ["Crédito.calificación", "Riesgo"]])
        escribir_json(est / "calidad" / "2026-11" / "ficha.json", {"figures": [
            {"indicator": "Cartera vencida", "value": 1180000000, "cutoff": "2026-10-31", "source": "20-informes/informe_junta_2026-10.pdf, p. 2"},
            {"indicator": "Clientes activos", "value": 84200, "cutoff": "2026-10-31", "source": "20-informes/informe_junta_2026-10.pdf, p. 3"},
            {"indicator": "Margen financiero", "value": 3520000000, "cutoff": "2026-10-31", "source": "20-informes/informe_junta_2026-10.pdf, p. 3"},
            {"indicator": "Índice de solvencia", "value": 14, "cutoff": "2026-10-31", "source": "20-informes/informe_junta_2026-10.pdf, p. 4"}]})
        ok("la configuración de Ariadna pasa", revisar_config(cfg, "ariadna"), [])
        r = ariadna(cfg, "2026-11", hoy)
        ok("Ariadna: las señales donde se sembraron, y ninguna de más", sorted((a["signal"], a["key"]) for a in r["alertas"]),
           [("critical_data_without_rule", "critico:credito_calificacion"), ("cutoff_mismatch", "corte:informe_junta_2026_10:cartera_vencida"),
            ("figure_differs_from_source", "cifra:informe_junta_2026_10:margen_financiero"),
            ("figure_without_source", "fuente:informe_junta_2026_10:indice_de_solvencia"), ("lineage_broken", "linaje:clientes_activos:2"),
            ("quality_rule_below_threshold", "umbral:RQ-02"), ("quality_rule_not_run", "corrida:RQ-03")])
        ok("Ariadna: la ficha cita sus documentos", r["record_issues"], [])
        md = reporte(r, "figure-check", "0.0.0")
        ok("el reporte sigue el orden común", [x for x in md.splitlines() if x.startswith("## ")],
           ["## Lo que hay que atender", "## El resultado", "## Lo que no se pudo procesar", "## Las preguntas que hizo", "## Fuentes"])
        sin_tol = dict(cfg, methodology={})
        ok("la configuración de Ariadna pide la tolerancia", any("tolerance_pct" in x for x in revisar_config(sin_tol, "ariadna")), True)

    # El catálogo nombra el tipo corto («Leads») y la política, largo («Prospectos y Leads Comerciales»).
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        docs, est = t / "datos", t / "estado"
        _x(docs / "10-catalogo" / "catalogo.xlsx", [
            ["conjunto", "nombre", "dueno", "clasificacion", "tipo", "datos_personales", "dato_mas_antiguo"],
            ["DS-1", "leads", "OWN-1", "Confidencial", "Leads", "Sí", "2024-02-01"],
            ["DS-2", "candidatos", "OWN-2", "Confidencial", "Candidatos", "Sí", "2025-06-01"],
            ["DS-3", "pagos", "OWN-3", "Interna", "Transacional", "No", "2020-01-01"]])
        (docs / "00-referencia").mkdir(parents=True)
        (docs / "00-referencia" / "politica.pdf").write_text("doc", encoding="utf-8")
        escribir_json(est / "gobierno" / "2026-09" / "ficha.json", {"retention": [
            {"type": "Prospectos y Leads Comerciales", "months": 12, "source": "00-referencia/politica.pdf"},
            {"type": "Candidatos de Selección", "months": 24, "source": "00-referencia/politica.pdf"},
            {"type": "Transaccional Operativo", "months": 84, "source": "00-referencia/politica.pdf"}]})
        cfg = {"entity": {"id": "1", "name": "Prueba", "country": "PE"}, "period": "2026-09", "_docs": docs, "_estado": est}
        r = custodia(cfg, "2026-09", dt.date(2026, 10, 15))
        ok("el tipo corto del catálogo toma el plazo de la política con nombre largo, y solo el que pasó su plazo alerta",
           ([a["key"] for a in r["alertas"] if a["signal"] == "retention_exceeded"], sorted(x["conjunto"] for x in r["partes"]["retention-check"]["conservacion"])),
           (["conservacion:DS-1"], ["DS-1", "DS-2", "DS-3"]))

    # Brasil: el registro de operaciones de tratamiento (LGPD art. 37) en lugar del registro de bases, la clasificación en portugués,
    # el plazo de la política por conjunto, el término del glosario con otras palabras, y las tablas que traen dos cosas juntas.
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        docs, est = t / "dados" / "br", t / "estado" / "br"
        titulo = [["BANCO PRUEBA S.A.", None, None], [None, None, None]]
        _x(docs / "10-catalogo" / "catalogo-dados-collibra.xlsx", [
            ["ID Conjunto", "Nome Técnico", "Data Owner", "Classificação", "Data Registro Mais Antigo"],
            ["DS-A", "tb_contratos", "OWN-1", "Confidencial / Pessoal", "2019-03-10"],
            ["DS-B", "dm_indicadores", "OWN-2", "Confidencial", "2020-01-15"],
            ["DS-C", "tb_leads", "OWN-3", "Pessoal", "2024-02-10"],
            ["DS-D", "tb_candidatos", "OWN-4", "Sensível (Biometria)", "2025-05-12"]])
        _x(docs / "10-catalogo" / "registro-operacoes-tratamento-ropa.xlsx", titulo + [
            ["ID Operação", "Processo / Operação", "Conjunto de Dados", "Finalidade", "Base Legal (LGPD)", "Prazo Conservação"],
            ["ROPA-1", "Crédito", "DS-A", "Análise de crédito", "Execução de contrato (Art. 7º, V)", "5 anos após quitação"],
            ["ROPA-2", "Campanhas", "DS-C", "Ofertas", "Legítimo interesse (Art. 7º, IX)", "6 meses"],
            ["ROPA-3", "Score comportamental", "DS-A", "Perfilamento", None, "Indefinido"]])
        _x(docs / "00-referencia" / "glossario-negocio.xlsx", titulo + [["ID Termo", "Termo de Negócio", "Definição Oficial"],
                                                                         ["G-1", "Carteira de Crédito Ativa", "Saldo vigente"]])
        (docs / "20-informes").mkdir(parents=True)
        (docs / "20-informes" / "informe.pdf").write_text("doc", encoding="utf-8")
        (docs / "00-referencia" / "politica.pdf").write_text("doc", encoding="utf-8")
        escribir_json(est / "gobierno" / "2026-09" / "ficha.json", {
            "retention": [{"type": "Leads", "months": 6, "datasets": ["DS-C"], "source": "00-referencia/politica.pdf"}],
            "report_terms": [{"term": "Carteira de Crédito Ativa Total", "glossary_term": "Carteira de Crédito Ativa", "source": "20-informes/informe.pdf"},
                             {"term": "Ticket médio", "glossary_term": "Ticket médio", "source": "20-informes/informe.pdf"}]})
        cfg = {"entity": {"id": "1", "name": "Prueba", "country": "BR"}, "period": "2026-09", "_docs": docs, "_estado": est, "methodology": {"tolerance_pct": 0.5}}
        r = custodia(cfg, "2026-09", dt.date(2026, 10, 15))
        ok("Brasil · Custodia: base legal, plazo, registro y conservación desde el ROPA, y ninguna de más",
           sorted((a["signal"], a["key"]) for a in r["alertas"]),
           [("personal_data_unregistered", "personales:DS-D"), ("processing_without_legal_basis", "base:ROPA-3"),
            ("processing_without_retention_term", "plazo_tratamiento:ROPA-3"), ("retention_exceeded", "conservacion:DS-C"),
            ("term_not_in_glossary", "termino:ticket_medio")])
        ok("Brasil · «Confidencial» sola no es dato personal; «Pessoal» y «Sensível» sí",
           [x["conjunto"] for x in r["partes"]["glossary-check"]["personales"]], ["DS-A", "DS-C", "DS-D"])
        ok("Brasil · el reporte dice que el registro es el de las operaciones",
           "En el registro de operaciones" in reporte(r, "glossary-check", "0.0.0"), True)

        _x(docs / "30-calidad" / "linhagem-e-reconciliacao-fontes.xlsx", titulo + [
            ["Indicador Informe", "Fonte Origem", "Valor no Informe", "Valor na Fonte (2026-09-30)", "Diferença"],
            ["Carteira de Crédito Ativa Total", "DS-A", 1485200000, 1485200000, 0],
            ["Índice de Inadimplência >90 dias (%)", "DS-B", 3.42, 3.58, -0.16]])
        _x(docs / "30-calidad" / "regras-qualidade-dados-criticos.xlsx", titulo + [
            ["ID Dado Crítico", "Dado Crítico (CDE)", "Conjunto", "Limiar Mínimo (%)", "Resultado Corte 2026-09-30 (%)"],
            ["CDE-01", "CPF do Titular", "DS-A", 99, 99.85], ["CDE-03", "Data de Nascimento", "DS-A", 99, 96.2]])
        escribir_json(est / "calidad" / "2026-09" / "ficha.json", {"figures": [
            {"indicator": "Carteira de Crédito Ativa Total", "value": 1485200000, "cutoff": "2026-09-30", "source": "20-informes/informe.pdf"},
            {"indicator": "Índice de Inadimplência >90 dias (%)", "value": 3.42, "cutoff": "2026-09-30", "source": "20-informes/informe.pdf"}]})
        r = ariadna(cfg, "2026-09", dt.date(2026, 10, 15))
        ok("Brasil · Ariadna: la cifra de la fuente y el resultado de la regla salen de la misma tabla, con el corte de la cabecera",
           sorted((a["signal"], a["key"]) for a in r["alertas"]),
           [("figure_differs_from_source", "cifra:informe:indice_de_inadimplencia_90_dias"), ("quality_rule_below_threshold", "umbral:CDE-03")])
        dif = next(a["detail"] for a in r["alertas"] if a["signal"] == "figure_differs_from_source")
        ok("Brasil · una cifra con decimales no se redondea", "trae 3.42 y la fuente 3.58" in dif and "diferencia de -0.16" in dif, True)

    # El requerimiento de la fase 3 (sección 6): sus carpetas (00-marco, 30-linhagem, 40-qualidade), la tabla de conservación,
    # la revisión del catálogo y del ROPA, y el linaje que nombra el conjunto en lugar del sistema.
    with tempfile.TemporaryDirectory() as tmp:
        docs, est = Path(tmp) / "dados", Path(tmp) / "estado"
        _x(docs / "00-marco" / "conservacao.xlsx", [["tipo_dado", "prazo_conservacao_anos", "contado_desde"],
                                                    ["Cadastro", 5, "Fim do relacionamento"], ["Logs", 1, "Data do registro"]])
        _x(docs / "10-catalogo" / "catalogo.xlsx", [["conjunto_id", "nome", "dono_negocio", "classificacao", "tipo_dado", "contem_dados_pessoais",
                                                    "data_registro_mais_antigo", "data_ultima_revisao"],
                                                   ["DS-1", "Clientes", "Varejo", "Confidencial", "Cadastro", "Sim", "2015-01-01", "2026-06-15"],
                                                   ["DS-2", "Logs", "Segurança", "Interna", "Logs", "Não", "2024-05-01", "2025-11-10"]])
        _x(docs / "10-catalogo" / "ropa.xlsx", [["operacao_id", "conjunto_id", "finalidade", "base_legal", "prazo_conservacao", "data_revisao"],
                                                ["OP-1", "DS-1", "Crédito", "Art. 7, V", 5, "2026-04-15"], ["OP-2", "DS-1", "Relatórios", "Art. 7, II", 5, "2025-06-30"]])
        _x(docs / "30-linhagem" / "linhagem.xlsx", [["cifra_id", "informe", "conjunto_id"], ["C-01", "balancete.xlsx", "DS-1"], ["C-02", "balancete.xlsx", ""]])
        _x(docs / "30-linhagem" / "cifras-fonte.xlsx", [["cifra_id", "valor_fonte", "data_corte"], ["C-01", 100, "2026-09-30"], ["C-02", 200, "2026-09-30"]])
        _x(docs / "40-qualidade" / "regras.xlsx", [["regra_id", "conjunto_id", "limiar_percentual"], ["RQ-1", "DS-1", 99.5]])
        _x(docs / "40-qualidade" / "resultados.xlsx", [["regra_id", "data_execucao", "percentual_cumprimento"], ["RQ-1", "2026-09-28", 98.0]])
        _x(docs / "40-qualidade" / "dados-criticos.xlsx", [["conjunto_id", "motivo"], ["DS-1", "Base regulatória"], ["DS-2", "Logs de acesso"]])
        _x(docs / "20-informes" / "balancete.xlsx", [["cifra_id", "valor"], ["C-01", 100], ["C-02", 200]])
        escribir_json(est / "gobierno" / "2026-09" / "ficha.json", {"catalog_review_months": 6, "processing_review_months": 12})
        escribir_json(est / "calidad" / "2026-09" / "ficha.json", {"figures": [
            {"indicator": "C-01", "value": 100, "cutoff": "2026-09-30", "source": "20-informes/balancete.xlsx"},
            {"indicator": "C-02", "value": 200, "cutoff": "2026-09-30", "source": "20-informes/balancete.xlsx"}]})
        cfg = {"entity": {"id": "1", "name": "Prueba", "country": "BR"}, "period": "2026-09", "_docs": docs, "_estado": est, "methodology": {"tolerance_pct": 0.5}}
        hoy6 = dt.date(2026, 10, 15)
        ok("Sección 6 · Custodia: los logs pasan su año desde el registro, el cadastro no se calcula, el catálogo y el ROPA vencidos",
           sorted((a["signal"], a["key"]) for a in custodia(cfg, "2026-09", hoy6)["alertas"]),
           [("catalog_review_overdue", "revision:DS-2"), ("processing_review_overdue", "revision_operacion:OP-2"), ("retention_exceeded", "conservacion:DS-2")])
        ok("Sección 6 · Ariadna: el linaje sin conjunto, la regla bajo el umbral y el dato crítico sin regla, desde 30-linhagem y 40-qualidade",
           sorted((a["signal"], a["key"]) for a in ariadna(cfg, "2026-09", hoy6)["alertas"]),
           [("critical_data_without_rule", "critico:ds_2"), ("lineage_broken", "linaje:c_02:3"), ("quality_rule_below_threshold", "umbral:RQ-1")])
    # Ariadna · los reportes a los supervisores.
    import tempfile as _tfr
    with _tfr.TemporaryDirectory() as tr_:
        dr = Path(tr_)
        rr = dr / "40-reportes"
        rr.mkdir()
        (rr / "calendario.csv").write_text("reporte;supervisor;fecha_limite;transmitido\nFormato 351;SFC;2026-11-15;2026-11-18\nFormato 110;SFC;2026-11-20;\n"
                                           "Formato 220;SFC;2026-12-05;\nFormato 400;SFC;2026-12-30;\nFormato 500;SFC;2026-11-10;2026-11-09\n", encoding="utf-8")
        (rr / "cifras.csv").write_text("reporte;rubro;valor_reportado;valor_contable\nFormato 351;Cartera;1000;1000\nFormato 351;Depósitos;980;1000\n", encoding="utf-8")
        rg = reportes_regulatorios({"_docs": dr}, dt.date(2026, 12, 1), 0.5)
        ok("reportes: tarde, vencido sin transmitir, por vencer y una cifra distinta de la contabilidad",
           sorted((a["signal"], a["key"]) for a in rg["alertas"]),
           [("regulatory_figure_differs", "cifra:formato_351:depositos"), ("regulatory_report_due", "reporte:formato_220:2026-12-05"),
            ("regulatory_report_late", "reporte:formato_110:2026-11-20"), ("regulatory_report_late", "reporte:formato_351:2026-11-15")])
        ri = dr / "50-ia"
        ri.mkdir()
        (ri / "registro.csv").write_text("uso;sistema;datos;datos_personales;base_legal;evaluacion_impacto;dueno\n"
                                         "Asistente de servicio;Modelo de lenguaje (LLM) de un proveedor;consultas de clientes;sí;Autorización del titular;2026-05-10;Canales\n"
                                         "Resumen de actas;LLM interno;actas de comité;no;;;Secretaría general\n"
                                         "Scoring de cobranza;Modelo propio;historial de pagos;sí;;;Cobranza\n"
                                         "Clasificación de correos;LLM de un proveedor;correos;sí;Interés legítimo;2026-03-01;\n", encoding="utf-8")
        ru = usos_ia({"_docs": dr})
        ok("usos de IA: sin dueño, con datos personales sin base legal y sin evaluación de impacto; sin datos personales no pide nada",
           sorted((a["signal"], a["key"]) for a in ru["alertas"]),
           [("ai_use_personal_data_without_basis", "ia_base:scoring_de_cobranza"), ("ai_use_without_impact_assessment", "ia_impacto:scoring_de_cobranza"),
            ("ai_use_without_owner", "ia_dueno:clasificacion_de_correos")])
    print(f"\n{'Todo bien' if not fallas else str(len(fallas)) + ' fallas'}.")
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main())
