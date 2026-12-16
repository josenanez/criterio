"""El material de Mercedes, la nómina, dentro de cuatro entidades de la familia CHRO (intención 0001).

Lo llama generar.py. Cada entidad trae su maestro de empleados, la nómina del periodo, las novedades de
tiempo y las provisiones en `80-nomina/`, y la planilla de la seguridad social en `90-aportes/`. Los
valores salen de las reglas verificadas de `nomina.json`: lo que está bien, está bien al centavo, y cada
defecto sembrado es uno solo y produce una sola señal.

- banca-co (Colombia, junio de 2026): el mes en que vence la prima, para sembrar su pago tardío.
- retail-ec (Ecuador, noviembre de 2026).
- manufactura-pe (Perú, noviembre de 2026): la gratificación causada desde julio contra su provisión.
- control-co (Colombia, junio de 2026): todo bien; no debe salir ninguna señal.

Lo que no se siembra queda dicho: las reglas por verificar no se calculan, y en junio la jornada de
Colombia todavía no está verificada, así que el recargo de las horas extra colombianas no se compara.
"""
from __future__ import annotations

from pathlib import Path


def r2(x: float) -> float:
    return round(x + 1e-9, 2)


def _tabla(ruta: Path, filas: list[list]) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text("\n".join(";".join("" if x is None else str(x) for x in f) for f in filas) + "\n", encoding="utf-8")


def _politica(ruta: Path, texto: str) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(texto, encoding="utf-8")


# ---------------------------------------------------------------- Colombia, junio de 2026
SMMLV, AUX = 1750905, 249095
CO_TASAS = {"salud_empleado": 0.04, "pension_empleado": 0.04, "salud_empleador": 0.085, "pension_empleador": 0.12}
# Los parafiscales, sobre la nómina mensual de salarios (Ley 21 de 1982 art. 17), sin piso ni tope.
CO_PARAFISCALES = {"caja_empleador": 0.04, "sena_empleador": 0.02, "icbf_empleador": 0.03}
# La exoneración del E.T. art. 114-1: por quien devenga menos de 10 SMMLV.
EXONERABLES = {"salud_empleador", "sena_empleador", "icbf_empleador"}
CO_NOMBRES = {"basico": "Sueldo básico", "salud_empleado": "Aporte salud trabajador", "pension_empleado": "Aporte pensión trabajador",
              "salud_empleador": "Aporte salud empleador", "pension_empleador": "Aporte pensión empleador",
              "auxilio_transporte": "Auxilio de transporte", "prima": "Prima de servicios", "extra_diurna": "Horas extra diurnas",
              "salarial": "Bonificación por desempeño", "caja_empleador": "Caja de compensación", "sena_empleador": "Aporte SENA",
              "icbf_empleador": "Aporte ICBF"}


def _co(docs: Path, control: bool) -> tuple[dict, list]:
    """La nómina de junio de una entidad colombiana. Sin `control`, un defecto por empleado. El banco está
    exonerado (E.T. art. 114-1) y el control no: así se prueban los dos caminos."""
    exonerada = not control
    esperado = []
    # empleado: salario, ingreso, retiro, extras salariales (concepto, valor, cantidad)
    E = {"E01": dict(sal=3000000), "E02": dict(sal=1700000 if not control else 1800000), "E03": dict(sal=2500000),
         "E04": dict(sal=2000000, retiro="2026-05-31" if not control else None), "E05": dict(sal=2200000),
         "E06": dict(sal=2600000), "E07": dict(sal=2100000), "E08": dict(sal=2400000), "E09": dict(sal=2300000), "E10": dict(sal=1900000), "E11": dict(sal=20000000)}
    maestro = [["empleado", "salario", "fecha_ingreso", "fecha_retiro", "jornada_semanal", "sistema_pensiones"]]
    nomina = [["empleado", "concepto", "cantidad", "valor", "fecha_pago"]]
    planilla = [["empleado", "dias_cotizados", "ibc"]]
    provis = [["empleado", "concepto", "saldo"]]
    novedades = [["empleado", "fecha", "tipo", "horas"]]
    pago = "2026-06-30"
    for eid, x in E.items():
        maestro.append([eid, x["sal"], "2024-02-01", x.get("retiro"), 44, "rpm"])
        sal = x["sal"]
        filas = [("basico", None, sal)]
        if eid == "E05":
            # Una bonificación salarial liquidada dos veces en el periodo.
            filas += [("salarial", None, 300000)] * (1 if control else 2)
        if eid == "E09":
            # Tres horas extra diurnas cada día de una semana: 15 en la semana, sobre el tope de 2 al día y 12 a la semana.
            horas = 3 if not control else 2
            dias = ["2026-06-15", "2026-06-16", "2026-06-17", "2026-06-18", "2026-06-19"]
            for d in dias:
                novedades.append([eid, d, "Horas extra diurnas", horas])
            # La hora ordinaria con la jornada de 44 horas vigente desde el 15-jul-2025: 44 / 6 × 30 = 220 horas al mes.
            filas += [("extra_diurna", horas * len(dias), r2(sal / 220 * 1.25 * horas * len(dias)))]
        nomina_sal = sum(v for k, _, v in filas)
        base = min(max(nomina_sal, SMMLV), 25 * SMMLV)
        exento = EXONERABLES if (exonerada and nomina_sal < 10 * SMMLV) else set()
        for k, t in CO_PARAFISCALES.items():
            if k not in exento:
                filas.append((k, None, r2(nomina_sal * t)))
        for k, t in CO_TASAS.items():
            if k in exento:
                continue
            v = r2(base * t)
            if eid == "E03" and k == "salud_empleado" and not control:
                v = r2(base * 0.036)          # el aporte a salud del trabajador, mal calculado
            filas.append((k, None, v))
        if sal <= 2 * SMMLV:
            filas.append(("auxilio_transporte", None, AUX))
        activo = not x.get("retiro")
        if activo:
            fecha = "2026-07-03" if (eid == "E10" and not control) else pago
            filas.append(("prima", None, r2((sal + (AUX if sal <= 2 * SMMLV else 0)) / 2)))
            fpago = {"prima": fecha}
        else:
            fpago = {}
        for k, q, v in filas:
            nomina.append([eid, CO_NOMBRES[k], q, v, fpago.get(k, pago)])
        if activo:
            provis.append([eid, "Prima", 0])
            if eid == "E06" and not control:
                pass                              # activo y con pagos, y no está en la planilla
            else:
                dias = 25 if (eid == "E07" and not control) else 30
                ibc = 2000000 if (eid == "E08" and not control) else base
                planilla.append([eid, dias, r2(ibc)])
    _tabla(docs / "80-nomina" / "maestro-empleados.csv", maestro)
    _tabla(docs / "80-nomina" / "nomina-2026-06.csv", nomina)
    _tabla(docs / "80-nomina" / "novedades-tiempo.csv", novedades)
    _tabla(docs / "80-nomina" / "provisiones-2026-06.csv", provis)
    _tabla(docs / "90-aportes" / "pila-2026-06.csv", planilla)
    if not control:
        esperado = [("salary_below_minimum", "minimo:e02"), ("contribution_miscalculated", "aporte:e03:salud_empleado"),
                    ("paid_after_termination", "retirado:e04"), ("duplicate_payment", "doble:e05:bonificacion_por_desempeno"),
                    ("employee_not_affiliated", "afiliacion:e06"), ("filing_mismatch", "planilla:e07"),
                    ("contribution_base_wrong", "base:e08"), ("overtime_over_limit", "tope:e09:2026-25"),
                    ("benefit_paid_late", "pago:e10:prima:2026-06-30")]
    conceptos = {v: k for k, v in CO_NOMBRES.items()}
    return {"period": "2026-06", "payroll": {"concepts": conceptos, "overtime": {}, "exonerated": exonerada, "publish": False}}, esperado


# ---------------------------------------------------------------- Ecuador, noviembre de 2026
EC_NOMBRES = {"basico": "Sueldo", "iess_personal": "Aporte personal IESS", "iess_patronal": "Aporte patronal IESS",
              "suplementaria": "Horas suplementarias"}


def _ec(docs: Path) -> tuple[dict, list]:
    E = {"X01": 800, "X02": 450, "X03": 900, "X04": 800, "X05": 960, "X06": 700}
    maestro = [["empleado", "salario", "fecha_ingreso", "jornada_semanal"]]
    nomina = [["empleado", "concepto", "cantidad", "valor"]]
    novedades = [["empleado", "fecha", "tipo", "horas"]]
    planilla = [["empleado", "dias", "base"]]
    for eid, sal in E.items():
        maestro.append([eid, sal, "2023-03-01", 40])
        filas = [("basico", None, sal)]
        hora = sal / 240
        if eid == "X04":
            # Diez horas suplementarias pagadas con el 25 % en vez del 50 %.
            filas.append(("suplementaria", 10, r2(hora * 1.25 * 10)))
            for d in ("2026-11-09", "2026-11-10", "2026-11-11", "2026-11-12", "2026-11-13"):
                novedades.append([eid, d, "Horas suplementarias", 2])
        if eid == "X05":
            # Un día con cinco horas suplementarias: el tope es de cuatro al día.
            filas.append(("suplementaria", 5, r2(hora * 1.5 * 5)))
            novedades.append([eid, "2026-11-04", "Horas suplementarias", 5])
        base = sum(v for _, _, v in filas)
        filas.append(("iess_personal", None, r2(base * 0.0945)))
        filas.append(("iess_patronal", None, r2(base * (0.1015 if eid == "X03" else 0.1115))))
        for k, q, v in filas:
            nomina.append([eid, EC_NOMBRES[k], q, v])
        if eid != "X06":
            planilla.append([eid, 30, r2(base)])
    _tabla(docs / "80-nomina" / "maestro-empleados.csv", maestro)
    _tabla(docs / "80-nomina" / "nomina-2026-11.csv", nomina)
    _tabla(docs / "80-nomina" / "novedades-tiempo.csv", novedades)
    _tabla(docs / "90-aportes" / "iess-2026-11.csv", planilla)
    esperado = [("salary_below_minimum", "minimo:x02"), ("contribution_miscalculated", "aporte:x03:iess_patronal"),
                ("overtime_rate_wrong", "recargo:x04:suplementaria"), ("overtime_over_limit", "tope:x05:2026-45"),
                ("employee_not_affiliated", "afiliacion:x06")]
    return {"period": "2026-11", "payroll": {"concepts": {v: k for k, v in EC_NOMBRES.items()}, "overtime": {}, "publish": False}}, esperado


# ---------------------------------------------------------------- Perú, noviembre de 2026
PE_NOMBRES = {"basico": "Remuneración básica", "onp": "Aporte ONP", "afp_aporte": "AFP aporte obligatorio", "afp_prima": "AFP prima de seguro",
              "afp_comision": "AFP comisión", "essalud": "EsSalud", "extra_primeras_dos": "Horas extras 25%", "salarial": "Bono de producción"}
RMV = 1230
COMISION = {"integra": 0.0155, "prima": 0.016, "habitat": 0.0147}


def _pe(docs: Path) -> tuple[dict, list]:
    # empleado: salario, sistema, afp
    E = {"P01": (2000, "onp", None), "P02": (3000, "afp", "integra"), "P03": (2500, "onp", None), "P04": (2400, "onp", None),
         "P05": (1800, "afp", "prima"), "P06": (2200, "onp", None), "P07": (2100, "afp", "habitat")}
    maestro = [["empleado", "remuneracion_basica", "fecha_ingreso", "regimen_pensionario", "afp"]]
    nomina = [["empleado", "concepto", "cantidad", "valor"]]
    novedades = [["empleado", "fecha", "tipo", "horas"]]
    planilla = [["empleado", "dias_laborados", "remuneracion_asegurable"]]
    provis = [["empleado", "concepto", "saldo"]]
    for eid, (sal, sis, afp) in E.items():
        maestro.append([eid, sal, "2022-01-03", sis.upper(), afp or ""])
        filas = [("basico", None, sal)]
        if eid == "P04":
            # Diez horas extra al 25 %, pagadas a 11 la hora cuando la hora con su recargo vale 12,50.
            filas.append(("extra_primeras_dos", 10, 110))
            novedades.append([eid, "2026-11-10", "Horas extras 25%", 2])
        if eid == "P06":
            filas += [("salarial", None, 150)] * 2   # el mismo bono, dos veces
        base = sum(v for _, _, v in filas)
        if sis == "onp":
            filas.append(("onp", None, r2(base * 0.13)))
        else:
            filas.append(("afp_aporte", None, r2(base * 0.10)))
            filas.append(("afp_prima", None, r2(min(base, 12672.65) * 0.0137)))
            filas.append(("afp_comision", None, r2(min(base, 12672.65) * COMISION[afp])))
        filas.append(("essalud", None, r2(max(base, RMV) * (0.08 if eid == "P03" else 0.09))))
        for k, q, v in filas:
            nomina.append([eid, PE_NOMBRES[k], q, v])
        planilla.append([eid, 20 if eid == "P07" else 30, r2(base)])
        causado = sal * 5 / 6
        provis.append([eid, "Gratificación", r2(1000 if eid == "P05" else causado)])
    _tabla(docs / "80-nomina" / "maestro-empleados.csv", maestro)
    _tabla(docs / "80-nomina" / "nomina-2026-11.csv", nomina)
    _tabla(docs / "80-nomina" / "novedades-tiempo.csv", novedades)
    _tabla(docs / "80-nomina" / "provisiones-2026-11.csv", provis)
    _tabla(docs / "90-aportes" / "plame-2026-11.csv", planilla)
    esperado = [("contribution_miscalculated", "aporte:p03:essalud"), ("overtime_rate_wrong", "recargo:p04:extra_primeras_dos"),
                ("benefit_underprovisioned", "provision:p05:gratificacion"), ("duplicate_payment", "doble:p06:bono_de_produccion"),
                ("filing_mismatch", "planilla:p07")]
    return {"period": "2026-11", "payroll": {"concepts": {v: k for k, v in PE_NOMBRES.items()}, "overtime": {}, "publish": False}}, esperado


NOMINA = {"banca-co": lambda d: _co(d, False), "control-co": lambda d: _co(d, True), "retail-ec": _ec, "manufactura-pe": _pe}


def nomina(carpeta: str, docs: Path) -> tuple[dict, list] | None:
    """La parte de Mercedes de la configuración y la clave de una entidad, o None si no la tiene."""
    f = NOMINA.get(carpeta)
    return f(docs) if f else None
