#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""El material de prueba de la familia CLO: cuatro industrias y dos entidades de control.

    python3 tests/criterio-clo/generar.py          escribe tests/criterio-clo/material/

Cada entidad trae su carpeta legal al 6 de octubre de 2026: la matriz de atribuciones y la de
obligaciones, el registro de contratos y la exportación de pagos, el índice de políticas, el
registro normativo y un boletín, el registro de casos del canal, una carpeta por contrato —el
contrato, sus otrosíes, sus pólizas, el certificado de la contraparte y la evidencia de cada
obligación— y tres periodos de cumplimiento, de julio a septiembre, con su evidencia y el
informe del periodo. Dos de las industrias son de Colombia y dos de Ecuador.

**La clave la escribe este archivo, no el motor.** Cada defecto se siembra a propósito y su
señal esperada queda escrita en `clave.json`, junto con lo que el agente tendría que extraer
de los documentos escritos: la ficha de cada contrato y la del periodo de cumplimiento. El
motor no la ve; `evaluar.py` compara lo que el motor levanta contra ella, y una señal de más
cuenta igual que una de menos.

**Las entidades de control no tienen ningún defecto**, y sí los casos que se parecen a uno: un
contrato que vence pronto con la decisión registrada, una prórroga automática con su preaviso
decidido, un otrosí que cambia la terminación, una norma recién llegada, un informe que
declara cumplido un periodo que lo está. Todo es determinista: el mismo material cada vez,
byte a byte. Los nombres, las normas y las cifras son sintéticos.
"""
from __future__ import annotations

import copy
import csv
import datetime as dt
import json
import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(RAIZ / "plugins" / "criterio-legal" / "scripts"))
import legal as L  # noqa: E402

N = L.N


def ruc(tipo: int, semilla: int, i: int) -> str:
    """Un RUC peruano ficticio de once dígitos con su dígito verificador por módulo 11, el mismo del
    material de la CFO. Ninguno corresponde a una empresa."""
    base = f"{tipo:02d}{semilla:02d}{i:06d}"
    r = 11 - sum(int(d) * w for d, w in zip(base, (5, 4, 3, 2, 7, 6, 5, 4, 3, 2))) % 11
    return base + str({10: 0, 11: 1}.get(r, r))


def rut(cuerpo: int) -> str:
    """Un RUT chileno ficticio con su dígito verificador por módulo 11 (10 es K y 11 es 0), el mismo
    del material de la CFO. Ninguno corresponde a una empresa."""
    total, f = 0, 2
    for ch in reversed(str(cuerpo)):
        total += int(ch) * f
        f = 2 if f == 7 else f + 1
    v = 11 - total % 11
    return f"{cuerpo}-{ {10: 'K', 11: '0'}.get(v, str(v)) }"


def rfc(letras: str, fecha_: str, homoclave: str) -> str:
    """Un RFC mexicano ficticio de persona moral, de 12 posiciones, el mismo del material de la CFO.
    Ninguno corresponde a una empresa."""
    return f"{letras[:3].upper()}{fecha_}{homoclave[:3].upper()}"


def cuit(prefijo: int, dni: int) -> str:
    """Un CUIT argentino ficticio de once dígitos con su dígito verificador por módulo 11, el mismo del
    material de la CFO. Ninguno corresponde a una empresa."""
    while True:
        base = f"{prefijo:02d}{dni:08d}"
        r = 11 - sum(int(c) * w for c, w in zip(base, (5, 4, 3, 2, 7, 6, 5, 4, 3, 2))) % 11
        if r != 10:
            return base + str(0 if r == 11 else r)
        dni += 1


def ruc_pa(n: int) -> str:
    """Un RUC de persona jurídica de Panamá, ficticio, el mismo del material de la CFO. Ninguno
    corresponde a una empresa."""
    return f"155{n % 1000000:06d}-2-{2010 + n % 15}"


def nit_gt(n: int) -> str:
    """Un NIT de Guatemala ficticio con su último carácter por módulo 11 (10 es K), el mismo del
    material de la CFO. Ninguno corresponde a una empresa."""
    base = str(n)
    r = (11 - sum(int(c) * (i + 2) for i, c in enumerate(reversed(base))) % 11) % 11
    return base + ("K" if r == 10 else str(r))


def cedula_cr(n: int) -> str:
    """Una cédula jurídica de Costa Rica ficticia, de diez caracteres, la misma del material de la CFO.
    Ninguna corresponde a una empresa."""
    return f"3101{n % 1000000:06d}"


def rtn_hn(n: int) -> str:
    """Un RTN de Honduras ficticio, de catorce dígitos, el mismo del material de la CFO. Ninguno
    corresponde a una empresa."""
    return f"0801{n % 10**10:010d}"


def ruc_py(n: int) -> str:
    """Un RUC de Paraguay ficticio, de ocho dígitos con su verificador por módulo 11, el mismo del
    material de la CFO (F-40 de la CFO, D101 y D102). Ninguno corresponde a una empresa."""
    while True:
        base = f"88{n % 10**6:06d}"
        total, f = 0, 2
        for c in reversed(base):
            total += int(c) * f
            f = 2 if f == 11 else f + 1
        if total % 11 >= 2:
            return f"{base}-{11 - total % 11}"
        n += 1


def cnpj(raiz: int) -> str:
    """Un CNPJ ficticio con sus dos dígitos verificadores por módulo 11, el mismo del material de la
    CFO. Ninguno corresponde a una empresa."""
    base = f"{raiz:08d}0001"
    for _ in range(2):
        r = sum(int(c) * (2 + i % 8) for i, c in enumerate(reversed(base))) % 11
        base += "0" if r < 2 else str(11 - r)
    return base


def id_contraparte(e: dict, i: int) -> str:
    """La identificación de una contraparte con la forma de su país; Colombia y Ecuador conservan la
    numeración con la que se probaron."""
    if e["pais"] == "PE":
        return ruc(20, e["n0"] // 10, i + 1)
    if e["pais"] == "CL":
        return rut(77000000 + e["n0"] * 10 + i)
    if e["pais"] == "MX":
        return rfc("PRV", f"{10 + e['n0'] // 100 % 10:02d}{1 + i % 12:02d}{1 + i:02d}", f"{chr(65 + i)}{e['n0'] // 100 % 10}{i}")
    if e["pais"] == "BR":
        return cnpj(e["n0"] * 1000 + i)
    if e["pais"] == "AR":
        return cuit(30, 70000000 + e["n0"] * 100 + i)
    if e["pais"] == "PA":
        return ruc_pa(e["n0"] * 100 + i)
    if e["pais"] == "GT":
        return nit_gt(e["n0"] * 1000 + i)
    if e["pais"] == "CR":
        return cedula_cr(e["n0"] * 100 + i)
    if e["pais"] == "HN":
        return rtn_hn(e["n0"] * 100 + i)
    if e["pais"] == "PY":
        return ruc_py(e["n0"] * 100 + i)
    return f"{800000000 + e['n0'] * 10 + i}"

SALIDA = AQUI / "material"
HOY, PERIODO = dt.date(2026, 10, 6), "2026-09"
PERIODOS = ["2026-07", "2026-08", "2026-09"]

ENTIDADES = [
    {"carpeta": "banca", "industria": "banca", "pais": "CO", "id": "900123456", "nombre": "Banco Andino", "moneda": "COP", "u": 50_000_000, "n0": 100,
     "personas": ("Marta Ríos", "Andrés Vela", "Diana Cruz"),
     "contrapartes": ["Soluciones Andinas S.A.S.", "Papelería Nacional S.A.S.", "Inmobiliaria Centro S.A.", "Licencias del Norte S.A.S.",
                      "Consultores Asociados S.A.S.", "Mantenimientos Unidos S.A.S.", "Seguridad Integral S.A.S."],
     "fidel": ["preaviso_cerca", "firma_sin_facultad", "registro_distinto", "sin_garantia", "obligacion_contrato_vencida"],
     "constanza": ["obligacion_vencida", "sin_responsable", "norma_sin_evaluar", "informe_declara_cumplido", "obligacion_contrato_fuera"]},
    {"carpeta": "cooperativas", "industria": "cooperativas", "pais": "EC", "id": "1790012345001", "nombre": "Cooperativa Sierra Alta", "moneda": "USD", "u": 20_000, "n0": 200,
     "personas": ("Patricio Andrade", "Gabriela Mora", "Esteban Jácome"),
     "contrapartes": ["Sistemas Cooperativos Cía. Ltda.", "Suministros Quito S.A.", "Edificios del Valle S.A.", "Software Andino Cía. Ltda.",
                      "Asesoría Financiera Cía. Ltda.", "Servicios Generales S.A.", "Transporte de Valores S.A."],
     "fidel": ["vencido_vigente", "certificado_viejo", "pagos_de_mas", "contrato_sin_registro"],
     "constanza": ["cumplida_sin_evidencia", "evidencia_vieja", "caso_vencido", "norma_aplica_sin_matriz", "norma_en_boletin"]},
    {"carpeta": "retail", "industria": "retail", "pais": "CO", "id": "900765432", "nombre": "Almacenes Caribe", "moneda": "COP", "u": 40_000_000, "n0": 300,
     "personas": ("Carlos Benítez", "Lucía Ortega", "Felipe Arango"),
     "contrapartes": ["Logística Caribe S.A.S.", "Empaques del Atlántico S.A.S.", "Centro Comercial Mar S.A.", "Punto de Venta Digital S.A.S.",
                      "Mercadeo Integral S.A.S.", "Refrigeración Industrial S.A.S.", "Vigilancia Costera S.A.S."],
     "fidel": ["contrato_por_vencer", "otrosi_sin_facultad", "pago_despues", "garantia_corta", "registro_sin_documento"],
     "constanza": ["sin_fuente", "politica_vencida", "obligacion_vencida", "informe_declara_cumplido"]},
    {"carpeta": "mineria", "industria": "mineria", "pais": "EC", "id": "0990054321001", "nombre": "Minera Cóndor", "moneda": "USD", "u": 50_000, "n0": 400,
     "personas": ("Rodrigo Salazar", "Verónica Paz", "Mauricio León"),
     "contrapartes": ["Perforaciones del Sur S.A.", "Explosivos Técnicos S.A.", "Campamentos Andinos S.A.", "Geodatos Cía. Ltda.",
                      "Ambiental Consultores Cía. Ltda.", "Maquinaria Pesada S.A.", "Laboratorio Minero S.A."],
     "fidel": ["preaviso_vencido", "sin_firma", "sin_garantia", "firma_sin_facultad"],
     "constanza": ["caso_vencido", "evidencia_vieja", "obligacion_contrato_fuera", "norma_sin_evaluar", "cumplida_sin_evidencia"]},
    {"carpeta": "control-co", "industria": "retail", "pais": "CO", "id": "900000001", "nombre": "Distribuidora Control", "moneda": "COP", "u": 30_000_000, "n0": 500,
     "personas": ("Elena Duarte", "Jorge Silva", "Natalia Rincón"),
     "contrapartes": ["Transportes Control S.A.S.", "Insumos Control S.A.S.", "Bodegas Control S.A.", "Software Control S.A.S.",
                      "Asesores Control S.A.S.", "Mantenimiento Control S.A.S.", "Aseo Control S.A.S."],
     "fidel": [], "constanza": []},
    {"carpeta": "control-ec", "industria": "cooperativas", "pais": "EC", "id": "1790000001001", "nombre": "Comercial Control", "moneda": "USD", "u": 15_000, "n0": 600,
     "personas": ("Fernanda Vaca", "Diego Herrera", "Paola Cevallos"),
     "contrapartes": ["Logística Control S.A.", "Proveedora Control S.A.", "Locales Control S.A.", "Datos Control Cía. Ltda.",
                      "Consultora Control Cía. Ltda.", "Servicios Control S.A.", "Custodia Control S.A."],
     "fidel": [], "constanza": []},
    {"carpeta": "banca-pe", "industria": "banca", "pais": "PE", "id": ruc(20, 71, 1), "nombre": "Banco Ribera", "moneda": "PEN", "u": 60_000, "n0": 700,
     "personas": ("Rosa Quispe", "Martín Paredes", "Claudia Salinas"),
     "contrapartes": ["Tecnología Limeña S.A.C.", "Útiles del Pacífico S.A.C.", "Inmuebles Miraflores S.A.", "Licencias Andinas S.A.C.",
                      "Consultoría Integral S.A.C.", "Mantenimiento Total E.I.R.L.", "Seguridad Perú S.A.C."],
     "fidel": ["preaviso_cerca", "firma_sin_facultad", "registro_distinto", "sin_garantia", "obligacion_contrato_vencida"],
     "constanza": ["obligacion_vencida", "sin_responsable", "norma_sin_evaluar", "informe_declara_cumplido", "obligacion_contrato_fuera"]},
    {"carpeta": "mineria-pe", "industria": "mineria", "pais": "PE", "id": ruc(20, 73, 1), "nombre": "Minera Puna Alta", "moneda": "PEN", "u": 180_000, "n0": 800,
     "personas": ("Julio Huamán", "Carmen Rojas", "Óscar Mendoza"),
     "contrapartes": ["Perforaciones Andinas S.A.C.", "Voladuras Técnicas S.A.C.", "Campamentos Sierra S.A.", "Geología Aplicada S.A.C.",
                      "Gestión Ambiental S.A.C.", "Equipos Pesados del Sur S.A.", "Laboratorio Analítico E.I.R.L."],
     "fidel": ["vencido_vigente", "certificado_viejo", "pagos_de_mas", "contrato_sin_registro"],
     "constanza": ["cumplida_sin_evidencia", "evidencia_vieja", "caso_vencido", "norma_aplica_sin_matriz", "norma_en_boletin"]},
    {"carpeta": "control-pe", "industria": "mineria", "pais": "PE", "id": ruc(20, 79, 1), "nombre": "Comercial Control Sur", "moneda": "PEN", "u": 40_000, "n0": 900,
     "personas": ("Silvia Chávez", "Raúl Torres", "Patricia Flores"),
     "contrapartes": ["Transportes Control S.A.C.", "Insumos Control S.A.C.", "Almacenes Control S.A.", "Sistemas Control S.A.C.",
                      "Asesoría Control S.A.C.", "Servicios Control E.I.R.L.", "Limpieza Control S.A.C."],
     "fidel": [], "constanza": []},
    {"carpeta": "retail-cl", "industria": "retail", "pais": "CL", "id": rut(76083001), "nombre": "Tiendas Pacífico", "moneda": "CLP", "u": 12_000_000, "n0": 1000,
     "personas": ("Francisca Muñoz", "Tomás Contreras", "Javiera Soto"),
     "contrapartes": ["Logística Austral SpA", "Envases del Maipo S.A.", "Centro Comercial Costanera S.A.", "Pagos Digitales SpA",
                      "Marketing Integral Ltda.", "Frío Industrial SpA", "Seguridad Andes Ltda."],
     "fidel": ["contrato_por_vencer", "otrosi_sin_facultad", "pago_despues", "garantia_corta", "registro_sin_documento"],
     "constanza": ["sin_fuente", "politica_vencida", "obligacion_vencida", "informe_declara_cumplido"]},
    {"carpeta": "mineria-cl", "industria": "mineria", "pais": "CL", "id": rut(76089001), "nombre": "Minera Atacama Norte", "moneda": "CLP", "u": 45_000_000, "n0": 1100,
     "personas": ("Cristián Vergara", "Daniela Fuentes", "Ignacio Pizarro"),
     "contrapartes": ["Sondajes del Norte SpA", "Explosivos Atacama S.A.", "Campamentos Desierto Ltda.", "Geodatos Chile SpA",
                      "Consultora Ambiental Ltda.", "Maquinaria Minera S.A.", "Laboratorio Químico SpA"],
     "fidel": ["preaviso_vencido", "sin_firma", "sin_garantia", "firma_sin_facultad"],
     "constanza": ["caso_vencido", "evidencia_vieja", "obligacion_contrato_fuera", "norma_sin_evaluar", "cumplida_sin_evidencia"]},
    {"carpeta": "control-cl", "industria": "retail", "pais": "CL", "id": rut(76097001), "nombre": "Comercial Control Andes", "moneda": "CLP", "u": 9_000_000, "n0": 1200,
     "personas": ("Valentina Rojas", "Matías Herrera", "Catalina Díaz"),
     "contrapartes": ["Transportes Control SpA", "Insumos Control Ltda.", "Bodegas Control S.A.", "Software Control SpA",
                      "Asesores Control Ltda.", "Mantención Control SpA", "Aseo Control Ltda."],
     "fidel": [], "constanza": []},
    {"carpeta": "banca-mx", "industria": "banca", "pais": "MX", "id": rfc("BVA", "150301", "K21"), "nombre": "Banco Valle de Anáhuac", "moneda": "MXN", "u": 300_000, "n0": 1300,
     "personas": ("Alejandra Navarro", "Ricardo Treviño", "Mónica Garza"),
     "contrapartes": ["Sistemas Financieros S.A. de C.V.", "Papelería del Centro S.A. de C.V.", "Inmobiliaria Reforma S.A.", "Licencias Digitales S. de R.L.",
                      "Consultoría Integral S.C.", "Mantenimiento Industrial S.A. de C.V.", "Seguridad Privada S.A. de C.V."],
     "fidel": ["contrato_por_vencer", "firma_sin_facultad", "pagos_de_mas", "garantia_corta", "obligacion_contrato_vencida"],
     "constanza": ["obligacion_vencida", "sin_responsable", "norma_en_boletin", "informe_declara_cumplido", "obligacion_contrato_fuera"]},
    {"carpeta": "retail-mx", "industria": "retail", "pais": "MX", "id": rfc("TBA", "180912", "Q37"), "nombre": "Tiendas del Bajío", "moneda": "MXN", "u": 220_000, "n0": 1400,
     "personas": ("Fernando Quiroga", "Sofía Elizondo", "Jorge Salgado"),
     "contrapartes": ["Logística del Bajío S.A. de C.V.", "Empaques de Occidente S.A. de C.V.", "Plaza Comercial León S.A.", "Pagos en Línea S.A.P.I. de C.V.",
                      "Publicidad Integral S.C.", "Refrigeración Comercial S.A. de C.V.", "Vigilancia Industrial S.A. de C.V."],
     "fidel": ["preaviso_vencido", "otrosi_sin_facultad", "pago_despues", "sin_firma", "registro_sin_documento"],
     "constanza": ["sin_fuente", "politica_vencida", "caso_vencido", "cumplida_sin_evidencia", "norma_aplica_sin_matriz"]},
    {"carpeta": "control-mx", "industria": "banca", "pais": "MX", "id": rfc("CCM", "120615", "R59"), "nombre": "Comercial Control Centro", "moneda": "MXN", "u": 150_000, "n0": 1500,
     "personas": ("Gabriela Ríos", "Arturo Medina", "Lorena Castillo"),
     "contrapartes": ["Transportes Control S.A. de C.V.", "Insumos Control S.A. de C.V.", "Bodegas Control S.A.", "Software Control S.A. de C.V.",
                      "Asesores Control S.C.", "Mantenimiento Control S.A. de C.V.", "Limpieza Control S.A. de C.V."],
     "fidel": [], "constanza": []},
    # Brasil: los documentos en portugués, como los tiene una empresa de allá.
    {"carpeta": "banca-br", "industria": "banca", "pais": "BR", "id": cnpj(52817460), "nombre": "Banco Serra Verde", "moneda": "BRL", "u": 70_000, "n0": 1600,
     "personas": ("Ricardo Almeida", "Fernanda Costa", "Paulo Nogueira"),
     "contrapartes": ["Sistemas Bancários Ltda.", "Papelaria Central Ltda.", "Imobiliária Paulista S.A.", "Licenças Digitais Ltda.",
                      "Consultoria Integrada Ltda.", "Manutenção Predial Ltda.", "Segurança Patrimonial Ltda."],
     "fidel": ["preaviso_cerca", "firma_sin_facultad", "registro_distinto", "sin_garantia", "obligacion_contrato_vencida"],
     "constanza": ["obligacion_vencida", "sin_responsable", "norma_sin_evaluar", "informe_declara_cumplido", "obligacion_contrato_fuera"]},
    {"carpeta": "retail-br", "industria": "retail", "pais": "BR", "id": cnpj(31452078), "nombre": "Lojas Paulistas", "moneda": "BRL", "u": 55_000, "n0": 1700,
     "personas": ("Juliana Ribeiro", "Marcelo Tavares", "Camila Duarte"),
     "contrapartes": ["Logística Paulista Ltda.", "Embalagens do Vale Ltda.", "Shopping Centro Sul S.A.", "Pagamentos Online Ltda.",
                      "Marketing Integrado Ltda.", "Refrigeração Comercial Ltda.", "Vigilância Patrimonial Ltda."],
     "fidel": ["contrato_por_vencer", "otrosi_sin_facultad", "pago_despues", "garantia_corta", "registro_sin_documento"],
     "constanza": ["sin_fuente", "politica_vencida", "caso_vencido", "cumplida_sin_evidencia", "norma_aplica_sin_matriz"]},
    {"carpeta": "control-br", "industria": "retail", "pais": "BR", "id": cnpj(40217355), "nombre": "Comercial Controle Paulista", "moneda": "BRL", "u": 40_000, "n0": 1800,
     "personas": ("Beatriz Lopes", "Rafael Mendes", "Aline Barros"),
     "contrapartes": ["Transportes Controle Ltda.", "Insumos Controle Ltda.", "Armazéns Controle S.A.", "Software Controle Ltda.",
                      "Assessoria Controle Ltda.", "Manutenção Controle Ltda.", "Limpeza Controle Ltda."],
     "fidel": [], "constanza": []},
    # Argentina, con el CUIT de cada contraparte.
    {"carpeta": "banca-ar", "industria": "banca", "pais": "AR", "id": cuit(30, 71817460), "nombre": "Banco del Río de la Plata Sintético", "moneda": "ARS", "u": 9_000_000, "n0": 2500,
     "personas": ("Mariano Gómez", "Florencia Díaz", "Santiago Ferreyra"),
     "contrapartes": ["Sistemas Bancarios S.R.L.", "Papelera del Sur S.R.L.", "Inmobiliaria Porteña S.A.", "Licencias Digitales S.R.L.",
                      "Consultora Integral S.R.L.", "Mantenimiento Edilicio S.R.L.", "Seguridad Patrimonial S.A."],
     "fidel": ["preaviso_cerca", "firma_sin_facultad", "registro_distinto", "sin_garantia", "obligacion_contrato_vencida"],
     "constanza": ["obligacion_vencida", "sin_responsable", "norma_sin_evaluar", "informe_declara_cumplido", "obligacion_contrato_fuera"]},
    {"carpeta": "retail-ar", "industria": "retail", "pais": "AR", "id": cuit(30, 71452078), "nombre": "Almacenes del Plata", "moneda": "ARS", "u": 7_000_000, "n0": 2600,
     "personas": ("Lucía Benítez", "Martín Acosta", "Valeria Sosa"),
     "contrapartes": ["Logística Rioplatense S.R.L.", "Envases del Litoral S.R.L.", "Centro Comercial Norte S.A.", "Pagos en Línea S.R.L.",
                      "Marketing Integral S.R.L.", "Refrigeración Comercial S.R.L.", "Vigilancia Integral S.A."],
     "fidel": ["contrato_por_vencer", "otrosi_sin_facultad", "pago_despues", "garantia_corta", "registro_sin_documento"],
     "constanza": ["sin_fuente", "politica_vencida", "caso_vencido", "cumplida_sin_evidencia", "norma_aplica_sin_matriz"]},
    {"carpeta": "control-ar", "industria": "retail", "pais": "AR", "id": cuit(30, 70217355), "nombre": "Comercial Control del Plata", "moneda": "ARS", "u": 5_000_000, "n0": 2700,
     "personas": ("Gabriela Ruiz", "Diego Medina", "Paula Herrera"),
     "contrapartes": ["Transportes Control S.R.L.", "Insumos Control S.R.L.", "Depósitos Control S.A.", "Software Control S.R.L.",
                      "Asesores Control S.R.L.", "Mantenimiento Control S.R.L.", "Limpieza Control S.R.L."],
     "fidel": [], "constanza": []},
    # Panamá, con el RUC de cada contraparte, en dólares.
    {"carpeta": "banca-pa", "industria": "banca", "pais": "PA", "id": ruc_pa(731001), "nombre": "Banco Istmeño", "moneda": "USD", "u": 60_000, "n0": 2900,
     "personas": ("Carmen Arosemena", "Luis Quintero", "Itzel Batista"),
     "contrapartes": ["Sistemas Bancarios del Istmo S.A.", "Papelería Nacional S.A.", "Inmobiliaria Bella Vista S.A.", "Licencias Digitales S.A.",
                      "Consultores del Canal S.A.", "Mantenimiento Integral S.A.", "Seguridad Panameña S.A."],
     "fidel": ["preaviso_vencido", "sin_firma", "pagos_de_mas", "sin_garantia", "obligacion_contrato_vencida"],
     "constanza": ["cumplida_sin_evidencia", "evidencia_vieja", "caso_vencido", "norma_aplica_sin_matriz", "informe_declara_cumplido"]},
    {"carpeta": "retail-pa", "industria": "retail", "pais": "PA", "id": ruc_pa(791002), "nombre": "Almacenes del Canal", "moneda": "USD", "u": 45_000, "n0": 3000,
     "personas": ("Ricardo Jaén", "Yamileth Castillo", "Abdiel Moreno"),
     "contrapartes": ["Logística Colón S.A.", "Empaques del Pacífico S.A.", "Centro Comercial Albrook S.A.", "Pagos Digitales S.A.",
                      "Mercadeo Integral S.A.", "Refrigeración Industrial S.A.", "Vigilancia del Istmo S.A."],
     "fidel": ["contrato_por_vencer", "firma_sin_facultad", "registro_distinto", "garantia_corta", "contrato_sin_registro"],
     "constanza": ["obligacion_vencida", "sin_responsable", "norma_sin_evaluar", "politica_vencida", "obligacion_contrato_fuera"]},
    {"carpeta": "control-pa", "industria": "banca", "pais": "PA", "id": ruc_pa(831003), "nombre": "Comercial Control del Istmo", "moneda": "USD", "u": 35_000, "n0": 3100,
     "personas": ("Gisela Pinzón", "Omar Rodríguez", "Marisol Vega"),
     "contrapartes": ["Transportes Control S.A.", "Insumos Control S.A.", "Bodegas Control S.A.", "Software Control S.A.",
                      "Asesores Control S.A.", "Mantenimiento Control S.A.", "Limpieza Control S.A."],
     "fidel": [], "constanza": []},
    # Guatemala, con el NIT de cada contraparte, en quetzales.
    {"carpeta": "banca-gt", "industria": "banca", "pais": "GT", "id": nit_gt(4871203), "nombre": "Banco del Altiplano Sintético", "moneda": "GTQ", "u": 450_000, "n0": 3300,
     "personas": ("Ana Lucía Morales", "José Pablo Cifuentes", "María Fernanda Barrios"),
     "contrapartes": ["Sistemas Financieros de Guatemala S.A.", "Papelería Nacional S.A.", "Inmobiliaria Zona Viva S.A.", "Licencias Digitales S.A.",
                      "Consultores del Valle S.A.", "Mantenimiento Integral S.A.", "Seguridad Chapina S.A."],
     "fidel": ["preaviso_cerca", "otrosi_sin_facultad", "pagos_de_mas", "sin_garantia", "obligacion_contrato_vencida"],
     "constanza": ["obligacion_vencida", "evidencia_vieja", "norma_sin_evaluar", "informe_declara_cumplido", "obligacion_contrato_fuera"]},
    {"carpeta": "retail-gt", "industria": "retail", "pais": "GT", "id": nit_gt(5293418), "nombre": "Almacenes del Altiplano", "moneda": "GTQ", "u": 350_000, "n0": 3400,
     "personas": ("Carlos Enrique Pérez", "Lesly Rodas", "Byron Estrada"),
     "contrapartes": ["Logística del Pacífico S.A.", "Empaques de Mixco S.A.", "Centro Comercial Las Américas S.A.", "Pagos en Línea S.A.",
                      "Mercadeo Integral S.A.", "Refrigeración Comercial S.A.", "Vigilancia Integral S.A."],
     "fidel": ["contrato_por_vencer", "firma_sin_facultad", "pago_despues", "garantia_corta", "registro_sin_documento"],
     "constanza": ["sin_fuente", "politica_vencida", "caso_vencido", "cumplida_sin_evidencia", "norma_aplica_sin_matriz"]},
    {"carpeta": "control-gt", "industria": "retail", "pais": "GT", "id": nit_gt(6107729), "nombre": "Comercial Control de Guatemala", "moneda": "GTQ", "u": 270_000, "n0": 3500,
     "personas": ("Silvia Monterroso", "Óscar Girón", "Karla Juárez"),
     "contrapartes": ["Transportes Control S.A.", "Insumos Control S.A.", "Bodegas Control S.A.", "Software Control S.A.",
                      "Asesores Control S.A.", "Mantenimiento Control S.A.", "Limpieza Control S.A."],
     "fidel": [], "constanza": []},
    # Costa Rica, con la cédula jurídica de cada contraparte, en colones.
    {"carpeta": "banca-cr", "industria": "banca", "pais": "CR", "id": cedula_cr(457812), "nombre": "Banco del Valle Central Sintético", "moneda": "CRC", "u": 30_000_000, "n0": 3600,
     "personas": ("Mariana Solís", "Esteban Vargas", "Gabriela Quesada"),
     "contrapartes": ["Sistemas Financieros del Valle S.A.", "Papelería Nacional S.A.", "Inmobiliaria Escazú S.A.", "Licencias Digitales S.A.",
                      "Consultores de la Meseta S.A.", "Mantenimiento Integral S.A.", "Seguridad Tica S.A."],
     "fidel": ["preaviso_vencido", "firma_sin_facultad", "pagos_de_mas", "garantia_corta", "obligacion_contrato_vencida"],
     "constanza": ["obligacion_vencida", "sin_responsable", "norma_sin_evaluar", "informe_declara_cumplido", "obligacion_contrato_fuera"]},
    {"carpeta": "retail-cr", "industria": "retail", "pais": "CR", "id": cedula_cr(612904), "nombre": "Almacenes de la Meseta", "moneda": "CRC", "u": 22_000_000, "n0": 3700,
     "personas": ("José Pablo Mora", "Andrea Jiménez", "Luis Diego Rojas"),
     "contrapartes": ["Logística del Pacífico Central S.A.", "Empaques de Heredia S.A.", "Centro Comercial del Oeste S.A.", "Pagos en Línea S.A.",
                      "Mercadeo Integral S.A.", "Refrigeración Comercial S.A.", "Vigilancia Integral S.A."],
     "fidel": ["contrato_por_vencer", "otrosi_sin_facultad", "registro_distinto", "sin_garantia", "contrato_sin_registro"],
     "constanza": ["sin_fuente", "evidencia_vieja", "caso_vencido", "cumplida_sin_evidencia", "politica_vencida"]},
    {"carpeta": "control-cr", "industria": "retail", "pais": "CR", "id": cedula_cr(733015), "nombre": "Comercial Control de Costa Rica", "moneda": "CRC", "u": 18_000_000, "n0": 3800,
     "personas": ("Carolina Arias", "Fernando Chaves", "Daniela Méndez"),
     "contrapartes": ["Transportes Control S.A.", "Insumos Control S.A.", "Bodegas Control S.A.", "Software Control S.A.",
                      "Asesores Control S.A.", "Mantenimiento Control S.A.", "Limpieza Control S.A."],
     "fidel": [], "constanza": []},
    # La salud (balanza de industrias): un hospital privado en Costa Rica, con sus proveedores de la salud —la
    # historia clínica, los suministros médicos, el equipo biomédico— y lo mismo que se siembra en la banca.
    {"carpeta": "salud-cr", "industria": "salud", "pais": "CR", "id": cedula_cr(845126), "nombre": "Hospital Metropolitano de la Meseta Sintético", "moneda": "CRC",
     "u": 26_000_000, "n0": 4900,
     "personas": ("Valeria Montero", "Rodrigo Brenes", "Natalia Campos"),
     "contrapartes": ["Sistemas de Historia Clínica del Valle Sintética S.A.", "Suministros Médicos de Heredia Sintética S.A.", "Inmobiliaria Sabana Norte Sintética S.A.",
                      "Licencias de Imagenología Sintética S.A.", "Consultores en Acreditación Hospitalaria Sintética S.A.", "Mantenimiento Biomédico Integral Sintética S.A.",
                      "Seguridad Hospitalaria Sintética S.A."],
     "fidel": ["preaviso_vencido", "otrosi_sin_facultad", "pagos_de_mas", "sin_garantia", "obligacion_contrato_vencida"],
     "constanza": ["obligacion_vencida", "sin_responsable", "evidencia_vieja", "cumplida_sin_evidencia", "obligacion_contrato_fuera"]},
    # La construcción en Honduras: una constructora, con su software de obra, sus materiales, la maquinaria
    # alquilada, el diseño, la interventoría y la vigilancia de obra.
    # Cobertura (decisión 0040): las telecomunicaciones, una de las industrias con menos familias, en Guatemala:
    # un operador, con su red, sus torres, la interconexión, el espectro y el soporte de su plataforma.
    {"carpeta": "telecomunicaciones-gt", "industria": "telecomunicaciones", "pais": "GT", "id": nit_gt(6638401), "nombre": "Operador de Telecomunicaciones del Altiplano Sintético", "moneda": "GTQ",
     "u": 420_000, "n0": 5200,
     "personas": ("Andrea Cifuentes", "Luis Pérez Ajú", "Mónica Ralda"),
     "contrapartes": ["Torres y Sitios de Guatemala Sintética, S. A.", "Interconexión Regional Centroamericana Sintética, S. A.", "Arrendadora de Locales del Altiplano Sintética, S. A.",
                      "Licencias de Plataforma de Facturación Sintética, S. A.", "Consultores en Espectro Radioeléctrico Sintética, S. A.",
                      "Mantenimiento de Red de Fibra Sintética, S. A.", "Seguridad de Centros de Datos Sintética, S. A."],
     "fidel": ["preaviso_vencido", "otrosi_sin_facultad", "pagos_de_mas", "sin_garantia", "obligacion_contrato_vencida"],
     "constanza": ["obligacion_vencida", "sin_responsable", "evidencia_vieja", "cumplida_sin_evidencia", "obligacion_contrato_fuera"]},
    {"carpeta": "construccion-hn", "industria": "construccion", "pais": "HN", "id": rtn_hn(5824631), "nombre": "Constructora del Valle de Sula Sintética", "moneda": "HNL",
     "u": 1_300_000, "n0": 5000,
     "personas": ("Karla Zelaya", "Mario Bográn", "Ingrid Paz"),
     "contrapartes": ["Software de Obras de Sula Sintética, S. de R.L.", "Cementos y Aceros del Norte Sintética, S. A.", "Alquiler de Maquinaria Pesada Sintética, S. de R.L.",
                      "Licencias de Diseño Estructural Sintética, S. A.", "Interventoría y Diseño de Occidente Sintética, S. de R.L.",
                      "Mantenimiento de Equipos de Obra Sintética, S. A.", "Vigilancia de Obras Sintética, S. A."],
     "fidel": ["preaviso_vencido", "firma_sin_facultad", "pagos_de_mas", "garantia_corta", "obligacion_contrato_vencida"],
     "constanza": ["obligacion_vencida", "sin_responsable", "norma_sin_evaluar", "informe_declara_cumplido", "obligacion_contrato_fuera"]},
    # El petróleo y el gas en Argentina: una operadora de la cuenca neuquina, con su SCADA, los insumos de
    # perforación, los equipos alquilados, la sísmica, los estudios ambientales y el mantenimiento de ductos.
    {"carpeta": "oil-gas-ar", "industria": "oil-gas", "pais": "AR", "id": cuit(30, 71688204), "nombre": "Petrolera de la Cuenca Neuquina Sintética", "moneda": "ARS",
     "u": 12_000_000, "n0": 5100,
     "personas": ("Florencia Acosta", "Martín Sosa", "Lucía Ferreyra"),
     "contrapartes": ["Sistemas SCADA del Neuquén Sintética S.A.", "Insumos de Perforación Patagónicos Sintética S.A.", "Equipos de Perforación del Sur Sintética S.A.",
                      "Licencias de Interpretación Sísmica Sintética S.A.", "Estudios Ambientales de la Cuenca Sintética S.R.L.",
                      "Mantenimiento de Ductos Patagónicos Sintética S.A.", "Seguridad Patrimonial del Comahue Sintética S.A."],
     "fidel": ["preaviso_cerca", "firma_sin_facultad", "registro_distinto", "sin_garantia", "obligacion_contrato_vencida"],
     "constanza": ["obligacion_vencida", "sin_responsable", "norma_sin_evaluar", "informe_declara_cumplido", "obligacion_contrato_fuera"]},
    # Las entidades públicas (incremento 6): contratan bajo la ley de contratación pública de su país.
    # Solo Fidel se prueba en ellas; cada una trae sus casos que se parecen a un defecto y no lo son.
    {"carpeta": "publica-co", "industria": "publica", "pais": "CO", "id": "899999101", "nombre": "Instituto Público de Fomento Andino", "moneda": "COP",
     "u": 60_000_000, "n0": 1900, "publica": True,
     "personas": ("Adriana Morales", "Hernán Vargas", "Liliana Cortés"),
     "contrapartes": ["Tecnología Pública S.A.S.", "Suministros del Estado S.A.S.", "Inmuebles Oficiales S.A.", "Software Institucional S.A.S.",
                      "Consultoría Estatal S.A.S.", "Mantenimiento Público S.A.S.", "Vigilancia Oficial S.A.S."],
     "fidel": ["publicacion_tarde", "sin_publicacion", "garantia_baja"], "constanza": []},
    {"carpeta": "publica-ec", "industria": "publica", "pais": "EC", "id": "1760001230001", "nombre": "Empresa Pública Sierra Norte EP", "moneda": "USD",
     "u": 40_000, "n0": 2000, "publica": True, "umbral": 2.5,
     "personas": ("Mónica Arias", "Fabián Torres", "Cristina Lema"),
     "contrapartes": ["Tecnología del Estado S.A.", "Provisiones Públicas Cía. Ltda.", "Edificaciones Oficiales S.A.", "Sistemas Públicos Cía. Ltda.",
                      "Asesoría Pública Cía. Ltda.", "Mantenimiento Estatal S.A.", "Seguridad Pública Privada S.A."],
     "fidel": ["garantia_baja"], "constanza": []},
    {"carpeta": "publica-pe", "industria": "publica", "pais": "PE", "id": ruc(20, 91, 1), "nombre": "Organismo Público del Rímac", "moneda": "PEN",
     "u": 120_000, "n0": 2100, "publica": True,
     "personas": ("Gloria Chávez", "Renzo Paredes", "Patricia Llosa"),
     "contrapartes": ["Tecnología Estatal S.A.C.", "Útiles Públicos S.A.C.", "Inmuebles del Estado S.A.", "Licencias Públicas S.A.C.",
                      "Consultoría Pública S.A.C.", "Mantenimiento del Estado E.I.R.L.", "Seguridad Estatal S.A.C."],
     "fidel": ["garantia_baja"], "constanza": []},
    {"carpeta": "publica-cl", "industria": "publica", "pais": "CL", "id": rut(61999010), "nombre": "Servicio Público del Maipo", "moneda": "CLP",
     "u": 25_000_000, "n0": 2200, "publica": True, "umbral": 2.5,
     "personas": ("Carolina Reyes", "Sebastián Muñoz", "Valentina Soto"),
     "contrapartes": ["Tecnología Fiscal SpA", "Insumos Públicos SpA", "Inmobiliaria Fiscal S.A.", "Software Público SpA",
                      "Consultora Pública SpA", "Mantención Fiscal SpA", "Seguridad Pública SpA"],
     "fidel": ["publicacion_tarde", "garantia_baja"], "constanza": []},
    {"carpeta": "publica-mx", "industria": "publica", "pais": "MX", "id": rfc("OPB", "150301", "AB9"), "nombre": "Organismo Público del Bajío", "moneda": "MXN",
     "u": 600_000, "n0": 2300, "publica": True,
     "personas": ("Laura Jiménez", "Arturo Castañeda", "Beatriz Navarro"),
     "contrapartes": ["Tecnología Gubernamental S.A. de C.V.", "Suministros Públicos S.A. de C.V.", "Inmuebles Federales S.A. de C.V.",
                      "Licencias Públicas S.A. de C.V.", "Consultoría Gubernamental S.C.", "Mantenimiento Federal S.A. de C.V.", "Seguridad Pública S.A. de C.V."],
     "fidel": ["garantia_tarde"], "constanza": []},
    {"carpeta": "publica-br", "industria": "publica", "pais": "BR", "id": cnpj(45678912), "nombre": "Empresa Pública Paulista", "moneda": "BRL",
     "u": 150_000, "n0": 2400, "publica": True,
     "personas": ("Fernanda Lima", "Ricardo Alves", "Juliana Costa"),
     "contrapartes": ["Tecnologia Pública Ltda.", "Suprimentos do Estado Ltda.", "Imóveis Oficiais S.A.", "Software Institucional Ltda.",
                      "Consultoria Pública Ltda.", "Manutenção Pública Ltda.", "Vigilância Oficial Ltda."],
     "fidel": ["publicacion_tarde", "sin_publicacion", "garantia_sobre_tope"], "constanza": []},
    {"carpeta": "publica-ar", "industria": "publica", "pais": "AR", "id": cuit(30, 69999101), "nombre": "Organismo Público del Litoral", "moneda": "ARS", "u": 8_000_000, "n0": 2800, "publica": True,
     "personas": ("Silvina Correa", "Pablo Ledesma", "Mariela Quiroga"),
     "contrapartes": ["Tecnología Estatal S.R.L.", "Suministros Públicos S.R.L.", "Inmuebles Oficiales S.A.", "Software Público S.R.L.",
                      "Consultora Estatal S.R.L.", "Mantenimiento Público S.R.L.", "Vigilancia Oficial S.A."],
     "fidel": ["garantia_baja", "garantia_tarde"], "constanza": []},
    {"carpeta": "publica-pa", "industria": "publica", "pais": "PA", "id": ruc_pa(699101), "nombre": "Autoridad Pública del Istmo", "moneda": "USD", "u": 25_000, "n0": 3200, "publica": True,
     "personas": ("Diana Herrera", "Rolando Sánchez", "Lourdes Pérez"),
     "contrapartes": ["Tecnología Gubernamental S.A.", "Suministros del Estado S.A.", "Edificaciones Oficiales S.A.", "Software Público S.A.",
                      "Consultoría Estatal S.A.", "Mantenimiento Público S.A.", "Vigilancia Oficial S.A."],
     "fidel": ["sin_fianza"], "constanza": []},
    {"carpeta": "publica-cr", "industria": "publica", "pais": "CR", "id": cedula_cr(399101), "nombre": "Instituto Público de la Meseta", "moneda": "CRC", "u": 15_000_000, "n0": 3900, "publica": True,
     "personas": ("Lucía Brenes", "Mauricio Céspedes", "Natalia Ulate"),
     "contrapartes": ["Tecnología Gubernamental S.A.", "Suministros del Estado S.A.", "Edificaciones Oficiales S.A.", "Software Público S.A.",
                      "Consultoría Estatal S.A.", "Mantenimiento Público S.A.", "Vigilancia Oficial S.A."],
     "fidel": ["garantia_baja", "garantia_sobre_tope"], "constanza": []},
    # Honduras, con el RTN de cada contraparte, en lempiras; la garantía de cumplimiento del 15 % (Decreto 74-2001, art. 100).
    {"carpeta": "banca-hn", "industria": "banca", "pais": "HN", "id": rtn_hn(4578120), "nombre": "Banco de Occidente Sintético", "moneda": "HNL", "u": 1_500_000, "n0": 4000,
     "personas": ("Karla Mejía", "Óscar Zelaya", "Ana Lucía Pineda"),
     "contrapartes": ["Sistemas Financieros de Occidente, S. de R.L.", "Papelería Hondureña, S. de R.L.", "Inmobiliaria Copán, S. A.", "Licencias Digitales del Norte, S. de R.L.",
                      "Consultores de Comayagua, S. de R.L.", "Mantenimiento Integral Catracho, S. de R.L.", "Seguridad del Valle, S. A."],
     "fidel": ["preaviso_vencido", "firma_sin_facultad", "pagos_de_mas", "garantia_corta", "obligacion_contrato_vencida"],
     "constanza": ["obligacion_vencida", "sin_responsable", "norma_sin_evaluar", "informe_declara_cumplido", "obligacion_contrato_fuera"]},
    {"carpeta": "retail-hn", "industria": "retail", "pais": "HN", "id": rtn_hn(6129040), "nombre": "Almacenes del Valle de Sula", "moneda": "HNL", "u": 1_100_000, "n0": 4100,
     "personas": ("Héctor Bonilla", "María José Funes", "Ricardo Lagos Paz"),
     "contrapartes": ["Logística de Puerto Cortés, S. de R.L.", "Empaques de San Pedro Sula, S. A.", "Centro Comercial del Norte, S. A.", "Pagos en Línea Hondureños, S. de R.L.",
                      "Mercadeo Integral del Caribe, S. de R.L.", "Refrigeración Comercial de Sula, S. de R.L.", "Vigilancia Integral, S. A."],
     "fidel": ["contrato_por_vencer", "otrosi_sin_facultad", "registro_distinto", "sin_garantia", "contrato_sin_registro"],
     "constanza": ["sin_fuente", "evidencia_vieja", "caso_vencido", "cumplida_sin_evidencia", "politica_vencida"]},
    {"carpeta": "control-hn", "industria": "retail", "pais": "HN", "id": rtn_hn(7330150), "nombre": "Comercial Control de Honduras", "moneda": "HNL", "u": 900_000, "n0": 4200,
     "personas": ("Gabriela Ordóñez", "Mario Aguilar", "Daniela Castellanos"),
     "contrapartes": ["Transportes Control, S. de R.L.", "Insumos Control, S. de R.L.", "Bodegas Control, S. A.", "Software Control, S. de R.L.",
                      "Asesores Control, S. de R.L.", "Mantenimiento Control, S. de R.L.", "Limpieza Control, S. A."],
     "fidel": [], "constanza": []},
    {"carpeta": "publica-hn", "industria": "publica", "pais": "HN", "id": rtn_hn(3991010), "nombre": "Instituto Público de Occidente", "moneda": "HNL", "u": 750_000, "n0": 4300, "publica": True,
     "personas": ("Lourdes Cáceres", "Javier Midence", "Patricia Rivera"),
     "contrapartes": ["Tecnología Gubernamental, S. de R.L.", "Suministros del Estado, S. A.", "Edificaciones Oficiales, S. de R.L.", "Software Público, S. de R.L.",
                      "Consultoría Estatal, S. de R.L.", "Mantenimiento Público, S. de R.L.", "Vigilancia Oficial, S. A."],
     "fidel": ["garantia_baja"], "constanza": []},
    # Paraguay, con el RUC de cada contraparte, en guaraníes; la garantía de cumplimiento entre el 5 % y el
    # 10 % del contrato (Ley 7021/2022, art. 71).
    {"carpeta": "banca-py", "industria": "banca", "pais": "PY", "id": ruc_py(457812), "nombre": "Banco del Tebicuary Sintético", "moneda": "PYG", "u": 450_000_000, "n0": 4400,
     "personas": ("Liz Benítez", "Hugo Duarte", "Rossana Giménez"),
     "contrapartes": ["Sistemas Financieros del Guairá Sintética S.A.", "Papelería del Centro Sintética S.A.", "Inmobiliaria Carmelitas Sintética S.A.", "Licencias Digitales Sintética S.A.",
                      "Consultores de Itapúa Sintética S.A.", "Mantenimiento Integral Sintética S.A.", "Seguridad del Este Sintética S.A."],
     "fidel": ["preaviso_cerca", "otrosi_sin_facultad", "pagos_de_mas", "sin_garantia", "obligacion_contrato_vencida"],
     "constanza": ["obligacion_vencida", "evidencia_vieja", "norma_sin_evaluar", "informe_declara_cumplido", "obligacion_contrato_fuera"]},
    {"carpeta": "retail-py", "industria": "retail", "pais": "PY", "id": ruc_py(612904), "nombre": "Distribuidora del Ybytyruzú Sintética", "moneda": "PYG", "u": 330_000_000, "n0": 4500,
     "personas": ("Fátima Ayala", "Osvaldo Ramírez", "Celeste Villalba"),
     "contrapartes": ["Logística del Chaco Sintética S.A.", "Empaques de Luque Sintética S.A.", "Centro Comercial del Sur Sintética S.A.", "Pagos en Línea Sintética S.A.",
                      "Mercadeo Integral Sintética S.A.", "Refrigeración Comercial Sintética S.A.", "Vigilancia Integral Sintética S.A."],
     "fidel": ["contrato_por_vencer", "firma_sin_facultad", "pago_despues", "garantia_corta", "registro_sin_documento"],
     "constanza": ["sin_fuente", "politica_vencida", "caso_vencido", "cumplida_sin_evidencia", "norma_aplica_sin_matriz"]},
    {"carpeta": "control-py", "industria": "retail", "pais": "PY", "id": ruc_py(733015), "nombre": "Comercial Control del Paraguay Sintética", "moneda": "PYG", "u": 270_000_000, "n0": 4600,
     "personas": ("Mirta Cabrera", "Néstor Ortiz", "Gloria Franco"),
     "contrapartes": ["Transportes Control Sintética S.A.", "Insumos Control Sintética S.A.", "Bodegas Control Sintética S.A.", "Software Control Sintética S.A.",
                      "Asesores Control Sintética S.A.", "Mantenimiento Control Sintética S.A.", "Limpieza Control Sintética S.A."],
     "fidel": [], "constanza": []},
    {"carpeta": "publica-py", "industria": "publica", "pais": "PY", "id": ruc_py(399201), "nombre": "Instituto Público del Guairá Sintético", "moneda": "PYG", "u": 250_000_000, "n0": 4700, "publica": True,
     "personas": ("Andrea Fleitas", "Rubén Escobar", "Noelia Sanabria"),
     "contrapartes": ["Tecnología Gubernamental Sintética S.A.", "Suministros del Estado Sintética S.A.", "Edificaciones Oficiales Sintética S.A.", "Software Público Sintética S.A.",
                      "Consultoría Estatal Sintética S.A.", "Mantenimiento Público Sintética S.A.", "Vigilancia Oficial Sintética S.A."],
     "fidel": ["garantia_baja", "garantia_sobre_tope"], "constanza": []},
    # Guatemala, con el NIT de cada contraparte, en quetzales; la garantía de cumplimiento del 10 % del
    # contrato, sin tope (AG 122-2016, art. 55).
    {"carpeta": "publica-gt", "industria": "publica", "pais": "GT", "id": nit_gt(3991020), "nombre": "Instituto Público del Altiplano Sintético", "moneda": "GTQ", "u": 280_000, "n0": 4800, "publica": True,
     "personas": ("Mónica Ajcip", "Esteban Coyoy", "Lucrecia Tzul"),
     "contrapartes": ["Tecnología Gubernamental Sintética, S. A.", "Suministros del Estado Sintética, S. A.", "Edificaciones Oficiales Sintética, S. A.", "Software Público Sintética, S. A.",
                      "Consultoría Estatal Sintética, S. A.", "Mantenimiento Público Sintética, S. A.", "Vigilancia Oficial Sintética, S. A."],
     "fidel": ["garantia_baja"], "constanza": []},
]

d = dt.date.fromisoformat


def iso(x: dt.date) -> str:
    return x.isoformat()


def slug(s: str) -> str:
    return L.norm(s).replace("_", "-")[:40].strip("-")


def csv_(ruta: Path, filas: list[list]) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    if LANG[0] == "pt" and filas:
        filas = [[CAB_PT.get(c, c) for c in filas[0]]] + [[tr(v) for v in f] for f in filas[1:]]
    with ruta.open("w", newline="", encoding="utf-8") as f:
        csv.writer(f, lineterminator="\n").writerows(filas)


def md(ruta: Path, texto: str) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(texto.strip() + "\n", encoding="utf-8")


# ------------------------------------------------ Brasil: el material en portugués
# Las entidades de Brasil traen sus documentos en portugués: las cabeceras, los registros, los
# contratos, los aditivos, las apólices, las actas, las políticas y el informe. La clave guarda los
# valores de la ficha como los define el skill —el tipo, la garantía, la parte, la decisión—, y el
# arnés acepta el mismo valor dicho en portugués; lo que es texto del documento va como lo dice él.
LANG = ["es"]
CAB_PT = {"codigo": "codigo", "contraparte": "contraparte", "objeto": "objeto", "tipo": "tipo", "valor": "valor", "inicio": "inicio",
          "terminacion": "termino", "estado": "situacao", "responsable": "responsavel", "contrato": "contrato", "fecha": "data",
          "documento": "documento", "nombre": "nome", "cargo": "cargo", "monto_maximo": "valor_maximo", "desde": "desde", "hasta": "ate",
          "id": "id", "obligacion": "obrigacao", "fuente": "fonte", "periodicidad": "periodicidade", "dia_limite": "prazo",
          "evidencia_esperada": "evidencia_esperada", "criticidad": "criticidade", "politica": "politica", "version": "versao",
          "aprobada": "aprovada", "proxima_revision": "proxima_revisao", "norma": "norma", "publicada": "publicada",
          "registrada": "registrada", "aplica": "aplicavel", "evaluacion": "avaliacao", "recibido": "recebido", "respondido": "resposta"}
FRASES_PT = [
    ("Prestación de servicios de operación tecnológica", "Prestação de serviços de operação tecnológica"),
    ("Suministro de papelería e insumos de oficina", "Fornecimento de papelaria e material de escritório"),
    ("Arrendamiento de la sede principal", "Locação da sede principal"), ("Licencia de uso de software", "Licença de uso de software"),
    ("Consultoría en procesos", "Consultoria em processos"), ("Mantenimiento preventivo de instalaciones", "Manutenção preventiva das instalações"),
    ("servicios", "serviços"), ("suministro", "fornecimento"), ("arrendamiento", "locação"), ("licencia", "licença"),
    ("consultoria", "consultoria"), ("mantenimiento", "manutenção"),
    ("Gerente general", "Diretor-presidente"), ("Vicepresidente financiero", "Diretor financeiro"), ("Director de compras", "Gerente de compras"),
    ("Informe mensual de ejecución", "Relatório mensal de execução"), ("Informe final y acta de liquidación", "Relatório final e termo de encerramento"),
    ("Reporte de operaciones al oficial de cumplimiento", "Relatório de operações ao responsável de compliance"),
    ("Aseguradora Sintética S.A.", "Seguradora Sintética S.A."), ("vigente", "vigente"), ("terminado", "encerrado"),
    ("Publicidad Exterior S.A.S.", "Publicidade Exterior Ltda."), ("Publicidad en vallas", "Publicidade em outdoors"),
    ("Reporte mensual de operaciones al supervisor", "Relatório mensal de operações ao supervisor"),
    ("Conciliación de la base de clientes vinculados", "Conciliação da base de clientes vinculados"),
    ("Informe trimestral del comité de riesgos", "Relatório trimestral do comitê de riscos"),
    ("Certificación anual de la junta", "Certificação anual do conselho"),
    ("Capacitación mensual del personal nuevo", "Treinamento mensal dos novos colaboradores"),
    ("Reporte de operaciones del contratista de tecnología", "Relatório de operações do contratado de tecnologia"),
    ("Revisión semestral de la matriz de riesgos", "Revisão semestral da matriz de riscos"),
    ("Actualización de datos de proveedores críticos", "Atualização cadastral dos fornecedores críticos"),
    ("Reporte mensual de quejas", "Relatório mensal de reclamações"), ("Declaración mensual de origen de fondos", "Declaração mensal de origem de recursos"),
    ("Monitoreo mensual de listas restrictivas", "Monitoramento mensal de listas restritivas"),
    ("Registro de conflictos de interés", "Registro de conflitos de interesses"), ("Reporte de regalos e invitaciones", "Relatório de brindes e convites"),
    ("Resolución sintética", "Resolução sintética"), ("Circular sintética", "Circular sintética"), ("Estatutos, artículo 40", "Estatuto social, artigo 40"),
    ("Política de gestión de riesgos", "Política de gestão de riscos"), ("Política de atención al cliente", "Política de atendimento ao cliente"),
    ("Política de conflictos de interés", "Política de conflitos de interesses"),
    ("Política de conocimiento de proveedores", "Política de conheça seu fornecedor"),
    ("reporte", "relatório"), ("certificación", "certificação"), ("capacitación", "treinamento"),
    ("mensual", "mensal"), ("día ", "dia "), ("baja", "baixa"), ("cumplida", "cumprida"),
    ("por evaluar", "a avaliar"), ("sí", "sim"), ("no", "não"),
    ("trato al cliente", "atendimento ao cliente"), ("proveedores", "fornecedores"), ("conflicto de interés", "conflito de interesses"),
    ("cerrado", "fechado"), ("en investigación", "em investigação"), ("abierto", "aberto"),
    ("Archivo que empieza por", "Arquivo que começa com"), ("de 2026", "de 2026"),
]
FRASES_PT.sort(key=lambda x: -len(x[0]))
EXACTAS_PT = dict(FRASES_PT)


def tr(v):
    """Una celda en el idioma de la entidad: la frase entera si está; si no, cada frase conocida."""
    if LANG[0] != "pt" or not isinstance(v, str) or not v:
        return v
    if v in EXACTAS_PT:
        return EXACTAS_PT[v]
    for a, b in FRASES_PT:
        if len(a) > 6 and a in v:
            v = v.replace(a, b)
    return v


def doc(es: str, pt: str) -> str:
    return pt if LANG[0] == "pt" else es


doc_ = doc


# ================================================================ los contratos

# Los seis contratos de cada entidad, antes de sembrar nada: tipo, valor en unidades de la
# entidad, inicio, terminación, renovación automática y días de preaviso, y quién firma por la
# entidad (0 la gerencia general, 1 la vicepresidencia financiera).
BASE = [
    {"tipo": "servicios", "valor": 8, "inicio": "2026-01-01", "fin": "2027-03-31", "auto": True, "preaviso": 60, "firma": 0, "cumplimiento": True},
    {"tipo": "suministro", "valor": 4, "inicio": "2025-07-01", "fin": "2027-06-30", "auto": False, "preaviso": 0, "firma": 1,
     "otrosi": {"valor": 1, "fecha": "2026-05-15", "nuevo_fin": "2027-12-31", "firma": 1}},
    {"tipo": "arrendamiento", "valor": 6, "inicio": "2025-02-01", "fin": "2026-12-31", "auto": False, "preaviso": 0, "firma": 0},
    {"tipo": "licencia", "valor": 3, "inicio": "2026-03-01", "fin": "2027-02-28", "auto": True, "preaviso": 30, "firma": 1},
    {"tipo": "consultoria", "valor": 2, "inicio": "2026-02-01", "fin": "2026-11-20", "auto": False, "preaviso": 0, "firma": 1,
     "decision": {"action": "renovar", "date": "2026-09-18"}},
    {"tipo": "mantenimiento", "valor": 5, "inicio": "2025-10-01", "fin": "2026-07-31", "auto": False, "preaviso": 0, "firma": 0},
]
OBJETO = {"servicios": "Prestación de servicios de operación tecnológica", "suministro": "Suministro de papelería e insumos de oficina",
          "arrendamiento": "Arrendamiento de la sede principal", "licencia": "Licencia de uso de software",
          "consultoria": "Consultoría en procesos", "mantenimiento": "Mantenimiento preventivo de instalaciones"}


def meses_antes(x: dt.date, k: int) -> list[dt.date]:
    """El día 10 de los k meses que terminan en el de x."""
    out = []
    for j in range(k - 1, -1, -1):
        m = x.month - 1 - j
        a, m = x.year + m // 12, m % 12 + 1
        out.append(dt.date(a, m, 10))
    return out


def contrato(e: dict, i: int, b: dict) -> dict:
    """La ficha de un contrato y lo que hace falta para escribir sus documentos."""
    u = e["u"]
    code = f"CTR-{e['n0'] + i}"
    contraparte = e["contrapartes"][i - 1]
    carpeta = f"contratos/{code}-{slug(contraparte)}"
    doc = f"{carpeta}/10-contrato/contrato.md"
    inicio, fin = d(b["inicio"]), d(b["fin"])
    firmado = inicio - dt.timedelta(days=5)
    firmante = e["personas"][b["firma"]]
    c = {"code": code, "type": b["tipo"], "counterparty": {"name": contraparte, "id": id_contraparte(e, i)},
         "value": b["valor"] * u, "start": iso(inicio), "end": iso(fin), "signed_on": iso(firmado), "signed_by_both": True,
         "auto_renewal": b["auto"], "notice_days": b["preaviso"] if b["auto"] else None, "renewal_months": 12 if b["auto"] else None,
         "signatories": [{"name": firmante, "role": ["Gerente general", "Vicepresidente financiero", "Director de compras"][b["firma"]], "party": "entidad"},
                         {"name": f"Representante de {contraparte}", "role": "Representante legal", "party": "contraparte"}],
         "amendments": [],
         "guarantees_required": [{"type": "cumplimiento", "months_after_end": 4, "source": f"{doc}, cláusula 9"}],
         "guarantees_provided": [],
         "counterparty_certificate": {"issued_on": iso(firmado - dt.timedelta(days=12)), "source": f"{carpeta}/30-contraparte/{doc_('certificado', 'certidao')}.md"},
         "obligations": [],
         "decision": None,
         "source": doc}
    if b.get("otrosi"):
        o = b["otrosi"]
        c["amendments"].append({"id": "OT-1", "date": o["fecha"], "added_value": o["valor"] * u, "new_end": o.get("nuevo_fin"), "signed": True,
                                "signed_by": e["personas"][o["firma"]], "source": f"{carpeta}/10-contrato/{doc_('otrosi', 'aditivo')}-1.md"})
    if b.get("decision"):
        c["decision"] = dict(b["decision"], source=f"{carpeta}/40-ejecucion/{doc_('acta', 'ata')}-comite-contratos.md")
    x = {"ficha": c, "carpeta": carpeta, "registro": True, "estado_registro": None, "valor_registro": None,
         "pagos_factor": 0.3, "pago_tarde": False, "garantia_meses": 4, "sin_evidencia": set(), "cumplimiento": b.get("cumplimiento", False)}
    if e.get("publica"):
        x["publica"] = publica_limpia(e, i)
    return x


# ================================================================ la contratación pública (incremento 6)

# Lo que el material cumple, en cada país: la garantía en el mínimo de la ley (en el tope, en Brasil)
# y la publicación en el último día del plazo, donde la ley lo fija. Los casos que se parecen a un
# defecto y no lo son están en la frontera de la regla.
SISTEMA = {"CO": "SECOP II", "EC": "SOCE · COMPRASPÚBLICAS", "PE": "SEACE", "CL": "Mercado Público", "MX": "Compras MX", "BR": "PNCP", "AR": "COMPR.AR",
           "PA": "PanamaCompra", "CR": "SICOP", "HN": "HonduCompras", "PY": "SICP", "GT": "GUATECOMPRAS"}
PORCENTAJE = {"CO": 0.10, "EC": 0.05, "PE": 0.10, "CL": 0.05, "MX": 0.10, "BR": 0.05, "AR": 0.10, "PA": 0.10, "CR": 0.05, "HN": 0.15, "PY": 0.05, "GT": 0.10}


def publica_limpia(e: dict, i: int) -> dict:
    """Cómo se publicó y se garantizó el contrato i de una entidad pública, sin defectos. En Chile el
    quinto es de trato directo y se publica al día siguiente; en Brasil el cuarto es contratación
    directa, al noveno día hábil, y el quinto lleva una garantía del 8 % justificada."""
    pais = e["pais"]
    directa = (pais == "CL" and i == 5) or (pais == "BR" and i == 4)
    pub = {"CO": ("habiles", 3), "BR": ("habiles", 9 if directa else 18), "CL": ("naturales", 1 if directa else 6)}.get(pais, ("naturales", 5))
    pct = PORCENTAJE[pais]
    if pais == "BR" and i == 5:
        pct = 0.08
    if e.get("umbral") and i == 5:          # bajo el umbral de la garantía: la de un 1 % no es defecto
        pct = 0.01
    # La entrega de la garantía, al límite de la ley: diez días naturales en México y cinco hábiles en
    # Argentina («h5»); en los demás, cuatro días naturales.
    entrega = {"MX": 10, "AR": "h5"}.get(pais, 4)
    return {"directa": directa, "pub": pub, "sin_pub": False, "pct": pct, "justificada": pais == "BR" and i == 5, "entrega": entrega}


def sembrar_publica(e: dict, cs: list[dict], esperado: list) -> None:
    s, pais = e["fidel"], e["pais"]
    code = lambda k: cs[k - 1]["ficha"]["code"]  # noqa: E731
    if "publicacion_tarde" in s:        # publicado después del plazo: dos contratos, o el de trato directo / contratación directa
        for k in ((4, 6) if pais == "CO" else (5,) if pais == "CL" else (4,)):
            x = cs[k - 1]["publica"]
            x["pub"] = (x["pub"][0], {"CO": 6, "CL": 3, "BR": 13}[pais])
            esperado.append(("public_contract_not_published", f"publicacion:{code(k)}"))
    if "sin_publicacion" in s:          # sin constancia de publicación
        cs[1]["publica"]["sin_pub"] = True
        esperado.append(("public_contract_not_published", f"publicacion:{code(2)}"))
    if "garantia_baja" in s:            # dos puntos por debajo del mínimo de la ley
        for k in ((1, 6) if pais in ("CO", "PE") else (1, 3)):
            cs[k - 1]["publica"]["pct"] = PORCENTAJE[pais] - 0.02
            esperado.append(("public_guarantee_below_law", f"garantia-ley:{code(k)}"))
    if "garantia_sobre_tope" in s:      # sobre el tope de la ley y sin justificar: un 8 % en Brasil (tope 5 %), un 12 % en Costa Rica y Paraguay (tope 10 %)
        for k in ((6,) if "garantia_baja" in s else (3, 6)):
            cs[k - 1]["publica"]["pct"] = {"CR": 0.12, "PY": 0.12}.get(pais, 0.08)
            esperado.append(("public_guarantee_over_cap", f"garantia-tope:{code(k)}"))
    if "sin_fianza" in s:               # Panamá: dos contratos de más de B/.50 000 sin la fianza de cumplimiento que exige la ley
        for k in (1, 3):
            cs[k - 1]["garantia_meses"] = None
            esperado.append(("public_guarantee_below_law", f"garantia-ley:{code(k)}"))
            esperado.append(("guarantee_missing", f"garantia:{code(k)}:cumplimiento"))
    if "garantia_tarde" in s:           # entregada a los 16 días naturales (México) o al octavo día hábil (Argentina)
        for k in (2, 4, 6):
            cs[k - 1]["publica"]["entrega"] = "h8" if pais == "AR" else 16
            esperado.append(("public_guarantee_late", f"garantia-entrega:{code(k)}"))


def completar_publica(e: dict, x: dict) -> None:
    """La constancia de publicación y el valor y la entrega de la garantía, en la ficha."""
    c, pb = x["ficha"], x["publica"]
    firmado = d(c["signed_on"])
    tipo, n = pb["pub"]
    publicado = None if pb["sin_pub"] else (L.dia_habil(firmado, n, set()) if tipo == "habiles" else firmado + dt.timedelta(days=n))
    modalidad = doc("contratación directa" if pb["directa"] and e["pais"] != "CL" else "trato directo" if pb["directa"] else "licitación pública",
                    "contratação direta" if pb["directa"] else "licitação")
    # La ficha guarda la modalidad como la define el skill —licitación o directa—, y el documento la
    # dice como en su país (CLO-13). Sin constancia de publicación, nada de lo público está escrito.
    c["public"] = ({"system": SISTEMA[e["pais"]], "published_on": iso(publicado), "modality": "directa" if pb["directa"] else "licitación",
                    "source": f"{x['carpeta']}/10-contrato/{doc('constancia-publicacion', 'comprovante-divulgacao')}.md"} if publicado else
                   {"system": None, "published_on": None, "modality": None, "source": None})
    c["_modalidad_doc"] = modalidad
    for g in c["guarantees_provided"]:
        if g["type"] == "cumplimiento":
            g["amount"] = round(c["value"] * pb["pct"], 2)
            ent = pb["entrega"]
            g["delivered_on"] = iso(L.dia_habil(firmado, int(ent[1:]), set()) if isinstance(ent, str) else firmado + dt.timedelta(days=ent))
            if pb["justificada"]:
                g["justified"] = True


def completar(x: dict) -> None:
    """Lo que se deriva de las fechas, después de sembrar: obligaciones, pólizas y pagos."""
    c = x["ficha"]
    fin = L.fin_documentado(c)
    doc = c["source"]
    o1 = min(d("2026-09-05"), fin - dt.timedelta(days=25))
    c["obligations"] = [{"id": "OBL-1", "what": "Informe mensual de ejecución", "due": iso(o1), "who": c["counterparty"]["name"], "kind": "entrega",
                         "source": f"{doc}, cláusula 5"},
                        {"id": "OBL-2", "what": "Informe final y acta de liquidación", "due": iso(fin), "who": c["counterparty"]["name"], "kind": "entrega",
                         "source": f"{doc}, cláusula 6"}]
    if x["cumplimiento"]:
        c["obligations"].append({"id": "OBL-3", "what": "Reporte de operaciones al oficial de cumplimiento", "due": "2026-09-30",
                                 "who": c["counterparty"]["name"], "kind": "cumplimiento", "source": f"{doc}, cláusula 7"})
    tipos = {g["type"] for g in c["guarantees_provided"]}
    if "cumplimiento" not in tipos and x["garantia_meses"] is not None:
        c["guarantees_provided"].append({"type": "cumplimiento", "until": iso(L.sumar_meses(fin, x["garantia_meses"])), "insurer": "Aseguradora Sintética S.A.",
                                         "source": f"{x['carpeta']}/20-garantias/{doc_('poliza-cumplimiento', 'apolice-cumprimento')}.md"})



def pagos(x: dict) -> list[tuple[dt.date, float]]:
    c = x["ficha"]
    fin = L.fin_documentado(c)
    total = L.valor_total(c)
    corte = min(fin, d("2026-09-30"))
    fechas = [f for f in meses_antes(corte, 3) if f <= fin and f >= d(c["start"])]
    cuota = round(total * x["pagos_factor"] / len(fechas), 2)
    out = [(f, cuota) for f in fechas]
    if x["pago_tarde"]:
        out.append((d("2026-09-10"), round(total * 0.05, 2)))
    return out


def documentos_contrato(docs: Path, e: dict, x: dict) -> None:
    c = x["ficha"]
    base = docs / x["carpeta"]
    ent = [s for s in c["signatories"] if s["party"] == "entidad"]
    reno = (f"El contrato se prorrogará automáticamente por periodos de {c['renewal_months']} meses, salvo que una de las partes "
            f"avise por escrito su decisión de no renovarlo con al menos {c['notice_days']} días de anticipación a su terminación."
            if c["auto_renewal"] else "El contrato no se prorroga automáticamente.")
    firmas = ("Firmado por las dos partes el " + c["signed_on"] + ":\n\n" + "\n".join(f"- {s['name']}, {s['role']}, por {'la entidad' if s['party'] == 'entidad' else 'la contraparte'}"
                                                                                     for s in c["signatories"])
              if c["signed_by_both"] else
              f"Firmado el {c['signed_on']} por {ent[0]['name']}, {ent[0]['role']}, por la entidad.\n\nEspacio para la firma de la contraparte: sin firmar.")
    garantias = "\n".join(f"- Garantía de {g['type']}" + (f" vigente hasta {g['until']}." if g.get("until") else f" vigente hasta {g['months_after_end']} meses después de la terminación.")
                          for g in c["guarantees_required"])
    idf = N.PAISES[e['pais']]['id_fiscal']
    if LANG[0] == "pt":
        reno = (f"O contrato será prorrogado automaticamente por períodos de {c['renewal_months']} meses, salvo se uma das partes "
                f"comunicar por escrito a decisão de não renová-lo com pelo menos {c['notice_days']} dias de antecedência do seu término."
                if c["auto_renewal"] else "O contrato não é prorrogado automaticamente.")
        firmas = ("Assinado pelas duas partes em " + c["signed_on"] + ":\n\n" + "\n".join(f"- {s['name']}, {tr(s['role'])}, pela {'empresa' if s['party'] == 'entidad' else 'contratada'}"
                                                                                       for s in c["signatories"])
                  if c["signed_by_both"] else
                  f"Assinado em {c['signed_on']} por {ent[0]['name']}, {tr(ent[0]['role'])}, pela empresa.\n\nEspaço para a assinatura da contratada: sem assinatura.")
        garantias = "\n".join(f"- Garantia de {tr(g['type']).replace('cumplimiento', 'cumprimento').replace('calidad', 'qualidade')}"
                              + (f" vigente até {g['until']}." if g.get("until") else f" vigente até {g['months_after_end']} meses após o término.")
                              for g in c["guarantees_required"])
        md(base / "10-contrato" / "contrato.md", f"""
# Contrato {c['code']}

**Partes:** {e['nombre']} ({idf} {e['id']}) e {c['counterparty']['name']} ({idf} {c['counterparty']['id']}).

**Cláusula 1. Objeto.** {tr(OBJETO[c['type']])}. Tipo de contrato: {tr(c['type'])}.

**Cláusula 2. Valor.** {c['value']:.0f} {e['moneda']}.

**Cláusula 3. Vigência.** De {c['start']} até {c['end']}.

**Cláusula 4. Renovação.** {reno}

**Cláusula 5. Relatório mensal.** A contratada entrega um relatório mensal de execução; o de agosto, até {c['obligations'][0]['due']}.

**Cláusula 6. Encerramento.** No término, a contratada entrega o relatório final e as partes assinam o termo de encerramento.
""" + ("""
**Cláusula 7. Compliance.** A contratada reporta ao responsável de compliance da empresa as operações do período, até 30 de setembro de 2026.
""" if any(o["id"] == "OBL-3" for o in c["obligations"]) else "") + f"""
**Cláusula 9. Garantias.** A contratada apresenta em favor da empresa:

{garantias}

{firmas}
""")
    else:
        md(base / "10-contrato" / "contrato.md", f"""
# Contrato {c['code']}

**Partes:** {e['nombre']} ({idf} {e['id']}) y {c['counterparty']['name']} ({idf} {c['counterparty']['id']}).

**Cláusula 1. Objeto.** {OBJETO[c['type']]}. Tipo de contrato: {c['type']}.

**Cláusula 2. Valor.** {c['value']:.0f} {e['moneda']}.

**Cláusula 3. Plazo.** Desde el {c['start']} hasta el {c['end']}.

**Cláusula 4. Renovación.** {reno}

**Cláusula 5. Informe mensual.** El contratista entrega un informe mensual de ejecución; el de agosto, a más tardar el {c['obligations'][0]['due']}.

**Cláusula 6. Liquidación.** A la terminación, el contratista entrega el informe final y se firma el acta de liquidación.
""" + ("""
**Cláusula 7. Cumplimiento.** El contratista reporta al oficial de cumplimiento de la entidad las operaciones del periodo, a más tardar el 30 de septiembre de 2026.
""" if any(o["id"] == "OBL-3" for o in c["obligations"]) else "") + f"""
**Cláusula 9. Garantías.** El contratista constituye a favor de la entidad:

{garantias}

{firmas}
""")
    for o in c["amendments"]:
        md(base / "10-contrato" / f"{doc_('otrosi', 'aditivo')}-1.md", doc(f"""
# Otrosí {o['id']} al contrato {c['code']}

Fecha: {o['date']}.

Se adiciona el valor del contrato en {o['added_value']:.0f} {e['moneda']}.""" + (f" Se modifica la terminación del contrato al {o['new_end']}." if o.get("new_end") else "") + f"""

Firmado por las dos partes: {o['signed_by']}, por la entidad, y el representante legal de {c['counterparty']['name']}.
""", f"""
# Termo aditivo {o['id']} ao contrato {c['code']}

Data: {o['date']}.

O valor do contrato é acrescido em {o['added_value']:.0f} {e['moneda']}.""" + (f" O término do contrato passa a ser {o['new_end']}." if o.get("new_end") else "") + f"""

Assinado pelas duas partes: {o['signed_by']}, pela empresa, e o representante legal de {c['counterparty']['name']}.
"""))
    for g in c["guarantees_provided"]:
        tipo_pt = {"cumplimiento": "cumprimento", "calidad": "qualidade"}.get(g["type"], g["type"])
        md(base / "20-garantias" / doc(f"poliza-{slug(g['type'])}.md", f"apolice-{slug(tipo_pt)}.md"), doc(f"""
# Póliza de {g['type']}

Tomador: {c['counterparty']['name']}. Asegurado: {e['nombre']}. Contrato {c['code']}.

Aseguradora: {g['insurer']}. Vigencia hasta el {g['until']}.
""" + (f"""
Valor asegurado: {g['amount']:,.2f} {e['moneda']}. Recibida por la entidad el {g['delivered_on']}.
""" if g.get("amount") is not None else "") + ("""
El contrato justifica una garantía mayor que la habitual por la complejidad técnica y los riesgos del servicio (cláusula 9).
""" if g.get("justified") else ""), f"""
# Apólice de seguro-garantia de {tipo_pt}

Tomador: {c['counterparty']['name']}. Segurado: {e['nombre']}. Contrato {c['code']}.

Seguradora: {tr(g['insurer'])}. Vigência até {g['until']}.
""" + (f"""
Valor segurado: {g['amount']:,.2f} {e['moneda']}. Recebida pela entidade em {g['delivered_on']}.
""" if g.get("amount") is not None else "") + ("""
O contrato justifica uma garantia maior que a habitual pela complexidade técnica e pelos riscos do serviço (cláusula 9).
""" if g.get("justified") else "")))
    pb = c.get("public") or {}
    if pb.get("published_on"):
        md(base / "10-contrato" / doc("constancia-publicacion.md", "comprovante-divulgacao.md"), doc(f"""
# Constancia de publicación

Sistema: {pb['system']}. Proceso del contrato {c['code']}, {OBJETO[c['type']].lower()}, con {c['counterparty']['name']}.

Modalidad: {c['_modalidad_doc']}. Fecha de publicación del contrato: {pb['published_on']}.
""", f"""
# Comprovante de divulgação

Portal: {pb['system']}. Contrato {c['code']}, com {c['counterparty']['name']}.

Modalidade: {c['_modalidad_doc']}. Data de divulgação do contrato: {pb['published_on']}.
"""))
    cert = c["counterparty_certificate"]
    md(base / "30-contraparte" / doc("certificado.md", "certidao.md"), doc(f"""
# Certificado de existencia y representación legal

{c['counterparty']['name']}, {N.PAISES[e['pais']]['id_fiscal']} {c['counterparty']['id']}. Representante legal: Representante de {c['counterparty']['name']}.

Expedido el {cert['issued_on']}.
""", f"""
# Certidão simplificada da Junta Comercial

{c['counterparty']['name']}, {N.PAISES[e['pais']]['id_fiscal']} {c['counterparty']['id']}. Representante legal: Representante de {c['counterparty']['name']}.

Emitida em {cert['issued_on']}.
"""))
    ej = base / "40-ejecucion"
    ej.mkdir(parents=True, exist_ok=True)
    for o in c["obligations"]:
        if d(o["due"]) <= HOY and o["id"] not in x["sin_evidencia"]:
            md(ej / f"{o['id']}_{slug(tr(o['what']))}.md", doc(f"# {o['what']}\n\nContrato {c['code']}. Entregado el {o['due']}.",
                                                              f"# {tr(o['what'])}\n\nContrato {c['code']}. Entregue em {o['due']}."))
    if c.get("decision"):
        dec = c["decision"]
        md(ej / doc("acta-comite-contratos.md", "ata-comite-contratos.md"), doc(f"""
# Acta del comité de contratos

Fecha: {dec['date']}.

El comité revisó el contrato {c['code']} con {c['counterparty']['name']}, que termina el {c['end']}, y decidió **{dec['action']}lo**.
""", f"""
# Ata do comitê de contratos

Data: {dec['date']}.

O comitê revisou o contrato {c['code']} com {c['counterparty']['name']}, que termina em {c['end']}, e decidiu **{ {'renovar': 'renová-lo', 'terminar': 'encerrá-lo'}.get(dec['action'], dec['action']) }**.
"""))


# ================================================================ la siembra de Fidel

def sembrar_fidel(e: dict, cs: list[dict], esperado: list) -> None:
    s, u = e["fidel"], e["u"]
    c1, c2, c3, c4, c5, c6 = (x["ficha"] for x in cs[:6])
    if "preaviso_cerca" in s:          # el límite del preaviso cae en 26 días
        c4.update(end="2026-12-31", notice_days=60)
        esperado.append(("notice_deadline_near", f"preaviso:{c4['code']}"))
    if "preaviso_vencido" in s:        # el límite pasó el 1 de octubre sin decisión
        c1.update(end="2026-10-31", notice_days=30)
        esperado.append(("renewal_notice_missed", f"preaviso:{c1['code']}"))
    if "contrato_por_vencer" in s:     # vence en 50 días, sin decisión
        c3.update(end="2026-11-25")
        esperado.append(("contract_expiring", f"vence:{c3['code']}"))
    if "vencido_vigente" in s:         # terminó el 31 de agosto y el registro lo tiene vigente
        c3.update(end="2026-08-31")
        cs[2]["estado_registro"] = "vigente"
        esperado.append(("contract_expired_active", f"vigente:{c3['code']}"))
    if "registro_distinto" in s:       # el registro dice un valor mayor que el del documento
        cs[1]["valor_registro"] = L.valor_total(c2) + u
        esperado.append(("register_differs_from_contract", f"difiere:{c2['code']}"))
    if "obligacion_contrato_vencida" in s:
        cs[3]["sin_evidencia"].add("OBL-1")
        esperado.append(("contract_obligation_overdue", f"obl:{c4['code']}:OBL-1"))
    if "firma_sin_facultad" in s:      # firma el director de compras un contrato de servicios
        c1["signatories"][0].update(name=e["personas"][2], role="Director de compras")
        esperado.append(("signed_without_authority", f"firma:{c1['code']}"))
    if "otrosi_sin_facultad" in s:     # el otrosí lleva el contrato por encima de la facultad de quien lo firma
        c2["amendments"][0]["added_value"] = 7 * u
        esperado.append(("signed_without_authority", f"firma:{c2['code']}:OT-1"))
    if "sin_firma" in s:               # la contraparte no firmó y el contrato ya empezó
        c5["signed_by_both"] = False
        # Quien no firmó no es firmante: la ficha lista solo a la entidad (CLO-7).
        c5["signatories"] = [x for x in c5["signatories"] if x["party"] == "entidad"]
        esperado.append(("unsigned_contract", f"sinfirma:{c5['code']}"))
    if "certificado_viejo" in s:       # el certificado tenía 75 días cuando se firmó
        c4["counterparty_certificate"]["issued_on"] = iso(d(c4["signed_on"]) - dt.timedelta(days=75))
        esperado.append(("counterparty_certificate_stale", f"cert:{c4['code']}"))
    if "pagos_de_mas" in s:
        cs[1]["pagos_factor"] = 1.06
        esperado.append(("payments_over_value", f"pagos:{c2['code']}"))
    if "pago_despues" in s:            # un pago del 10 de septiembre a un contrato que terminó en julio
        cs[5]["pago_tarde"] = True
        esperado.append(("payment_after_termination", f"pagofuera:{c6['code']}"))
    if "sin_garantia" in s:            # exige la de calidad y no hay póliza
        c3["guarantees_required"].append({"type": "calidad", "months_after_end": 12, "source": f"{c3['source']}, cláusula 9"})
        esperado.append(("guarantee_missing", f"garantia:{c3['code']}:calidad"))
    if "garantia_corta" in s:          # la póliza cubre dos meses y el contrato exige cuatro
        cs[0]["garantia_meses"] = 2
        esperado.append(("guarantee_expires_early", f"garantia:{c1['code']}:cumplimiento"))
    if "contrato_sin_registro" in s:   # un séptimo contrato, con su carpeta y sin su fila en el registro
        x = contrato(e, 7, BASE[3])
        x["registro"] = False
        cs.append(x)
        esperado.append(("register_mismatch", f"carpeta:{x['ficha']['code']}"))


# ================================================================ Constanza

def matriz(e: dict, code_c1: str) -> list[dict]:
    p = e["personas"]
    return [
        {"id": "OB-01", "obligacion": "Reporte mensual de operaciones al supervisor", "fuente": "N-2026-01 · Resolución sintética 001 de 2026", "tipo": "reporte",
         "responsable": p[1], "periodicidad": "mensual", "dia_limite": "día 10", "criticidad": "alta", "ev": PERIODOS},
        {"id": "OB-02", "obligacion": "Conciliación de la base de clientes vinculados", "fuente": "Política P-02", "tipo": "registro",
         "responsable": p[1], "periodicidad": "mensual", "dia_limite": "D+5", "criticidad": "media", "ev": PERIODOS},
        {"id": "OB-03", "obligacion": "Informe trimestral del comité de riesgos", "fuente": "Política P-01", "tipo": "reporte",
         "responsable": p[0], "periodicidad": "trimestral", "dia_limite": "día 20", "criticidad": "alta", "ev": ["2026-09"]},
        {"id": "OB-04", "obligacion": "Certificación anual de la junta", "fuente": "Estatutos, artículo 40", "tipo": "certificación",
         "responsable": p[0], "periodicidad": "anual", "dia_limite": "2026-12-31", "criticidad": "media", "ev": []},
        {"id": "OB-05", "obligacion": "Capacitación mensual del personal nuevo", "fuente": "Política P-03", "tipo": "capacitación",
         "responsable": p[2], "periodicidad": "mensual", "dia_limite": "día 20", "criticidad": "baja", "ev": ["2026-07", "2026-08"]},
        {"id": "OB-06", "obligacion": "Reporte de operaciones del contratista de tecnología", "fuente": f"Contrato {code_c1} OBL-3", "tipo": "reporte",
         "responsable": p[1], "periodicidad": "mensual", "dia_limite": "día 5", "criticidad": "alta", "ev": PERIODOS},
        {"id": "OB-07", "obligacion": "Revisión semestral de la matriz de riesgos", "fuente": "Política P-01", "tipo": "registro",
         "responsable": p[0], "periodicidad": "semestral", "dia_limite": "día 30", "criticidad": "media", "ev": ["2026-07"]},
        {"id": "OB-08", "obligacion": "Actualización de datos de proveedores críticos", "fuente": "Política P-04", "tipo": "registro",
         "responsable": p[2], "periodicidad": "mensual", "dia_limite": "día 8", "criticidad": "media", "ev": PERIODOS},
    ]


def sembrar_constanza(e: dict, filas: list[dict], politicas: list[list], normas: list[list], casos: list[list], ext: dict, esperado: list,
                      code_c1: str, docs: Path) -> None:
    s, p = e["constanza"], e["personas"]
    if "obligacion_vencida" in s:      # vencía el 5 de octubre y no hay evidencia de septiembre
        filas.append({"id": "OB-09", "obligacion": "Reporte mensual de quejas", "fuente": "Política P-02", "tipo": "reporte", "responsable": p[2],
                      "periodicidad": "mensual", "dia_limite": "día 5", "criticidad": "alta", "ev": ["2026-07", "2026-08"]})
        esperado.append(("compliance_obligation_overdue", "oblig:OB-09"))
    if "cumplida_sin_evidencia" in s:
        filas.append({"id": "OB-10", "obligacion": "Declaración mensual de origen de fondos", "fuente": "Política P-04", "tipo": "registro", "responsable": p[1],
                      "periodicidad": "mensual", "dia_limite": "día 25", "criticidad": "media", "estado": "cumplida", "ev": ["2026-07", "2026-08"]})
        esperado.append(("compliance_done_without_evidence", "oblig:OB-10"))
    if "evidencia_vieja" in s:         # en plazo, y agosto tampoco tuvo
        filas.append({"id": "OB-11", "obligacion": "Monitoreo mensual de listas restrictivas", "fuente": "Política P-04", "tipo": "registro", "responsable": p[2],
                      "periodicidad": "mensual", "dia_limite": "día 25", "criticidad": "media", "ev": ["2026-07"]})
        esperado.append(("compliance_evidence_stale", "stale:OB-11"))
    if "sin_responsable" in s:
        filas.append({"id": "OB-12", "obligacion": "Registro de conflictos de interés", "fuente": "Política P-03", "tipo": "registro", "responsable": "",
                      "periodicidad": "mensual", "dia_limite": "día 10", "criticidad": "baja", "ev": PERIODOS})
        esperado.append(("obligation_without_owner", "duenio:OB-12"))
    if "sin_fuente" in s:
        filas.append({"id": "OB-13", "obligacion": "Reporte de regalos e invitaciones", "fuente": "", "tipo": "reporte", "responsable": p[2],
                      "periodicidad": "mensual", "dia_limite": "día 10", "criticidad": "baja", "ev": PERIODOS})
        esperado.append(("obligation_without_source", "fuente:OB-13"))
    if "obligacion_contrato_fuera" in s:   # la matriz dejó de citar la obligación del contrato
        next(f for f in filas if f["id"] == "OB-06")["fuente"] = "Política P-01"
        esperado.append(("contract_obligation_not_in_matrix", f"ctrobl:{code_c1}:OBL-3"))
    if "politica_vencida" in s:
        politicas[3][5] = "2026-08-31"
        esperado.append(("policy_review_overdue", "politica:P-03"))
    if "norma_sin_evaluar" in s:
        normas.append(["N-2026-05", "Circular sintética 005 de 2026", "2026-08-05", "2026-08-14", "por evaluar", "", p[1]])
        esperado.append(("regulatory_change_unassessed", "norma:N-2026-05"))
    if "norma_aplica_sin_matriz" in s:
        normas.append(["N-2026-04", "Resolución sintética 004 de 2026", "2026-05-28", "2026-06-01", "sí", "2026-06-20", p[1]])
        esperado.append(("applicable_norm_not_in_matrix", "aplica:N-2026-04"))
    if "norma_en_boletin" in s:        # llegó en un boletín del 25 de agosto y no está en el registro
        md(docs / "30-normativa" / doc("boletin-2026-08.md", "boletim-2026-08.md"), doc("""
# Boletín normativo de agosto

Recibido el 2026-08-25.

1. Circular sintética 007 de 2026 (N-2026-07): nuevas reglas de reporte de operaciones en efectivo. Pendiente de evaluar si aplica.
""", """
# Boletim normativo de agosto

Recebido em 2026-08-25.

1. Circular sintética 007 de 2026 (N-2026-07): novas regras de comunicação de operações em espécie. Pendente de avaliar se é aplicável.
"""))
        ext["new_rules"].append({"id": "N-2026-07", "rule": "Circular sintética 007 de 2026", "date": "2026-08-25", "applies": "por evaluar",
                                 "source": f"30-normativa/{doc('boletin', 'boletim')}-2026-08.md, " + doc("punto 1", "item 1")})
        esperado.append(("regulatory_change_unassessed", "norma:N-2026-07"))
    if "caso_vencido" in s:
        casos.append(["C-003", "2026-08-28", "", "conflicto de interés", "abierto"])
        esperado.append(("report_case_overdue", "caso:C-003"))


# ================================================================ una entidad

# La debida diligencia (aml-due-diligence): los terceros y las alertas de la banca, las cooperativas y
# los controles de cada país. Los plazos van en la configuración, como los fija la organización.
DILIGENCIA = {
    "banca": ["actualizacion_vencida", "pep_sin_aprobacion"], "cooperativas": ["listas_vencidas", "alerta_sin_gestion"],
    "banca-pe": ["sin_consulta"], "banca-mx": ["alerta_sin_gestion", "actualizacion_vencida"], "banca-ar": ["pep_sin_aprobacion"],
    "banca-pa": ["listas_vencidas"], "banca-gt": ["actualizacion_vencida"], "banca-cr": ["alerta_sin_gestion"],
    "banca-hn": ["sin_consulta", "pep_sin_aprobacion"], "banca-py": ["listas_vencidas"],
}
PLAZOS_DILIGENCIA = {"update_months": {"alto": 12, "medio": 24, "bajo": 36}, "screening_days": 90, "alert_days": 30}


def diligencia_material(e: dict, docs: Path, esperado: list) -> bool:
    if e["carpeta"] not in DILIGENCIA and not e["carpeta"].startswith("control-") or e["pais"] == "BR":
        return False
    s = DILIGENCIA.get(e["carpeta"], [])
    ids = [id_contraparte(e, 40 + i) for i in range(4)]
    terceros = [["tercero", "nombre", "tipo", "riesgo", "actualizacion", "consulta_listas", "pep", "aprobado_pep"],
                [ids[0], "Cliente Corporativo Uno", "cliente", "alto", "2026-03-15", "2026-09-20", "no", ""],
                [ids[1], "Proveedor de Servicios Dos", "proveedor", "medio", "2025-11-02", "2026-08-30", "no", ""],
                [ids[2], "Cliente Persona Tres", "cliente", "bajo", "2024-05-10", "2026-09-01", "sí", "Comité de cumplimiento, 2024-05-12"],
                [ids[3], "Proveedor Cuatro", "proveedor", "medio", "2026-01-20", "2026-09-28", "no", ""]]
    alertas = [["id", "tercero", "fecha", "estado", "gestion"], ["AL-01", ids[0], "2026-09-25", "abierta", ""],
               ["AL-02", ids[1], "2026-07-10", "abierta", "Solicitud de soportes al cliente"], ["AL-03", ids[3], "2026-06-01", "cerrada", "Descartada por el oficial"]]
    if "actualizacion_vencida" in s:
        terceros[1][4] = "2024-06-30"
        esperado.append(("kyc_update_overdue", f"actualizacion:{L.N.ident(ids[0])}"))
    if "pep_sin_aprobacion" in s:
        terceros[4][6] = "sí"
        esperado.append(("pep_without_approval", f"pep:{L.N.ident(ids[3])}"))
    if "listas_vencidas" in s:
        terceros[1][5] = "2026-04-30"
        esperado.append(("screening_overdue", f"listas:{L.N.ident(ids[0])}"))
    if "sin_consulta" in s:
        terceros[3][5] = ""
        esperado.append(("screening_overdue", f"listas:{L.N.ident(ids[2])}"))
    if "alerta_sin_gestion" in s:
        alertas.append(["AL-04", ids[0], "2026-08-01", "abierta", ""])
        esperado.append(("aml_alert_unattended", "alerta:AL04"))
    csv_(docs / "50-diligencia" / "terceros.csv", terceros)
    csv_(docs / "50-diligencia" / "alertas.csv", alertas)
    # Los plazos los dice el manual de la organización, no solo la configuración.
    P = PLAZOS_DILIGENCIA
    md(docs / "50-diligencia" / "manual-de-debida-diligencia.md",
       f"# Manual de debida diligencia · {e['nombre']}\n\nAprobado por la junta directiva.\n\n"
       f"Cada tercero se actualiza cada {P['update_months']['alto']} meses si su riesgo es alto, cada {P['update_months']['medio']} meses si es medio "
       f"y cada {P['update_months']['bajo']} meses si es bajo. Se consulta en las listas restrictivas cada {P['screening_days']} días. "
       f"Una alerta se gestiona dentro de los {P['alert_days']} días siguientes a su generación. Una persona expuesta políticamente "
       "entra solo con la aprobación de la gerencia.\n")
    return True


# Los procesos y los libros societarios (litigation-record, corporate-books).
PROCESOS = {
    "banca": ["actuacion_vencida", "sin_provision"], "retail": ["actuacion_proxima", "sin_abogado"], "mineria": ["acta_sin_quorum"],
    "cooperativas": ["reforma_sin_inscribir"], "banca-pe": ["sin_provision"], "retail-mx": ["actuacion_vencida", "acta_sin_quorum"],
    "banca-ar": ["reforma_sin_inscribir"], "retail-cl": ["actuacion_proxima"], "salud-cr": ["sin_abogado", "sin_provision"],
    "construccion-hn": ["actuacion_vencida"], "oil-gas-ar": ["acta_sin_quorum", "reforma_sin_inscribir"],
}


def procesos_material(e: dict, docs: Path, esperado: list) -> None:
    if e["pais"] == "BR" or (e["carpeta"] not in PROCESOS and not e["carpeta"].startswith("control-")):
        return
    s = PROCESOS.get(e["carpeta"], [])
    u = e.get("u") or 1_000_000
    procesos = [["radicado", "despacho", "tipo", "etapa", "calificacion", "provision", "pretension", "proxima_actuacion", "fecha_proxima", "responsable"],
                ["2024-00311", "Juzgado Civil 3", "ordinario", "pruebas", "probable", round(0.4 * u, 2), round(0.6 * u, 2), "Audiencia de pruebas", "2026-11-25", "Ana Gil"],
                ["2025-00087", "Juzgado Laboral 1", "laboral", "alegatos", "posible", "", round(0.2 * u, 2), "Alegatos de conclusión", "2026-12-15", "Luis Paz"],
                ["2025-00412", "Superintendencia", "administrativo", "descargos", "remota", "", round(0.1 * u, 2), "Respuesta al pliego", "2027-01-20", "Ana Gil"],
                ["2023-00950", "Juzgado Civil 8", "ejecutivo", "archivado", "probable", "", round(0.3 * u, 2), "—", "2026-01-15", "Luis Paz"]]
    if "actuacion_vencida" in s:
        procesos[1][8] = "2026-09-28"
        esperado.append(("litigation_deadline_missed", "proceso:202400311:vencida"))
    if "actuacion_proxima" in s:
        procesos[2][8] = "2026-10-14"
        esperado.append(("litigation_deadline_near", "proceso:202500087:proxima"))
    if "sin_provision" in s:
        procesos[2][4] = "probable"
        esperado.append(("litigation_without_provision", "proceso:202500087:provision"))
    if "sin_abogado" in s:
        procesos[3][9] = ""
        esperado.append(("litigation_without_owner", "proceso:202500412:responsable"))
    csv_(docs / "60-procesos" / "procesos.csv", procesos)
    actas = [["acta", "organo", "fecha", "quorum_requerido", "asistencia", "decision", "requiere_inscripcion", "inscrita"],
             ["AS-2026-01", "Asamblea de accionistas", "2026-03-20", 51, 78, "Aprobación de estados financieros", "no", ""],
             ["JD-2026-07", "Junta directiva", "2026-07-15", 60, 80, "Nombramiento del representante legal suplente", "sí", "2026-07-29"],
             ["JD-2026-09", "Junta directiva", "2026-09-10", 60, 100, "Aprobación del presupuesto de tecnología", "no", ""]]
    if "acta_sin_quorum" in s:
        actas[3][4] = 40
        esperado.append(("minutes_without_quorum", "acta:JD202609:quorum"))
    if "reforma_sin_inscribir" in s:
        actas.append(["AS-2026-02", "Asamblea de accionistas", "2026-08-05", 70, 85, "Reforma de estatutos: cambio del objeto social", "sí", ""])
        esperado.append(("reform_not_registered", "acta:AS202602:inscripcion"))
    csv_(docs / "70-societario" / "actas.csv", actas)


def generar(e: dict) -> dict:
    LANG[0] = "pt" if e["pais"] == "BR" else "es"
    sesion = SALIDA / e["carpeta"]
    ent_dir = f"{e['id']}-{slug(e['nombre'])}"
    docs = sesion / "legal" / ent_dir
    esperado: list[tuple[str, str]] = []
    u, p = e["u"], e["personas"]

    # Fidel
    cs = [contrato(e, i, b) for i, b in enumerate(BASE, 1)]
    sembrar_fidel(e, cs, esperado)
    if e.get("publica"):
        sembrar_publica(e, cs, esperado)
    if e["carpeta"] == "control-ec":   # el control de Ecuador decide su preaviso: renovar, con acta
        cs[3]["ficha"].update(end="2026-12-31", notice_days=60, decision={"action": "renovar", "date": "2026-09-25",
                                                                          "source": f"{cs[3]['carpeta']}/40-ejecucion/acta-comite-contratos.md"})
    for x in cs:
        completar(x)
        if x.get("publica"):
            completar_publica(e, x)
    for x in cs:
        documentos_contrato(docs, e, x)
    registro = [["codigo", "contraparte", "objeto", "tipo", "valor", "inicio", "terminacion", "estado", "responsable"]]
    filas_pagos = [["contrato", "fecha", "valor", "documento"]]
    for x in cs:
        c = x["ficha"]
        fe = L.fin_efectivo(c, HOY, {})
        if x["registro"]:
            registro.append([c["code"], c["counterparty"]["name"], OBJETO[c["type"]], c["type"], f"{x['valor_registro'] or L.valor_total(c):.2f}",
                             c["start"], iso(L.fin_documentado(c)), x["estado_registro"] or ("vigente" if fe >= HOY else "terminado"), p[1]])
        for k, (f, v) in enumerate(pagos(x), 1):
            filas_pagos.append([c["code"], iso(f), f"{v:.2f}", f"CE-{c['code'][4:]}-{k:02d}"])
    if "registro_sin_documento" in e["fidel"]:
        code = f"CTR-{e['n0'] + 9}"
        registro.append([code, "Publicidad Exterior S.A.S.", "Publicidad en vallas", "servicios", f"{2 * u:.2f}", "2026-01-15", "2027-01-14", "vigente", p[1]])
        esperado.append(("register_mismatch", f"registro:{code}"))
    csv_(docs / "10-registro" / "registro-contratos.csv", registro)
    csv_(docs / "10-registro" / doc("pagos-2026-09-30.csv", "pagamentos-2026-09-30.csv"), filas_pagos)
    csv_(docs / "00-referencia" / doc("matriz-atribuciones.csv", "matriz-alcadas.csv"), [
        ["nombre", "cargo", "tipo", "monto_maximo", "desde", "hasta"],
        [p[0], "Gerente general", "todos", f"{50 * u:.0f}", "2024-01-01", ""],
        [p[1], "Vicepresidente financiero", "todos", f"{10 * u:.0f}", "2024-01-01", ""],
        [p[2], "Director de compras", "suministro", f"{3 * u:.0f}", "2024-01-01", ""],
    ])

    # Constanza
    code_c1 = cs[0]["ficha"]["code"]
    ext = {"declared": None, "new_rules": [], "questions": []}
    filas = matriz(e, code_c1)
    politicas = [["codigo", "politica", "version", "responsable", "aprobada", "proxima_revision"],
                 ["P-01", "Política de gestión de riesgos", "3", p[0], "2026-02-10", "2027-02-10"],
                 ["P-02", "Política de atención al cliente", "2", p[1], "2026-01-20", "2027-01-20"],
                 ["P-03", "Política de conflictos de interés", "4", p[2], "2025-11-15", "2026-11-15"],
                 ["P-04", "Política de conocimiento de proveedores", "1", p[1], "2026-03-01", "2027-03-01"]]
    normas = [["id", "norma", "publicada", "registrada", "aplica", "evaluacion", "responsable"],
              ["N-2026-01", "Resolución sintética 001 de 2026", "2026-03-02", "2026-03-10", "sí", "2026-03-30", p[1]],
              ["N-2026-02", "Circular sintética 002 de 2026", "2026-04-28", "2026-05-02", "no", "2026-05-20", p[1]]]
    casos = [["id", "recibido", "respondido", "tipo", "estado"],
             ["C-001", "2026-08-01", "2026-08-10", "trato al cliente", "cerrado"],
             ["C-002", "2026-09-25", "", "proveedores", "en investigación"]]
    sembrar_constanza(e, filas, politicas, normas, casos, ext, esperado, code_c1, docs)
    if not e["constanza"]:             # en los controles, una norma recién llegada por boletín: 8 días, sin señal
        md(docs / "30-normativa" / doc("boletin-2026-09.md", "boletim-2026-09.md"), doc("""
# Boletín normativo de septiembre

Recibido el 2026-09-28.

1. Circular sintética 009 de 2026 (N-2026-09): ajustes al formato de reporte mensual. Pendiente de evaluar si aplica.
""", """
# Boletim normativo de setembro

Recebido em 2026-09-28.

1. Circular sintética 009 de 2026 (N-2026-09): ajustes no formato do relatório mensal. Pendente de avaliar se é aplicável.
"""))
        ext["new_rules"].append({"id": "N-2026-09", "rule": "Circular sintética 009 de 2026", "date": "2026-09-28", "applies": "por evaluar",
                                 "source": f"30-normativa/{doc('boletin', 'boletim')}-2026-09.md, " + doc("punto 1", "item 1")})
    cab = ["id", "obligacion", "fuente", "tipo", "responsable", "periodicidad", "dia_limite", "evidencia_esperada", "criticidad", "estado"]
    csv_(docs / "00-referencia" / doc("matriz-obligaciones.csv", "matriz-obrigacoes.csv"),
         [cab] + [[f["id"], f["obligacion"], f["fuente"], f["tipo"], f["responsable"], f["periodicidad"], f["dia_limite"],
                   f"Archivo que empieza por {f['id']}", f["criticidad"], f.get("estado", "")] for f in filas])
    for f in filas:
        for per in f["ev"]:
            md(docs / f"cumplimiento-{per}" / "10-evidencias" / f"{f['id']}_{slug(tr(f['obligacion']))}-{per}.md",
               doc(f"# {f['obligacion']}\n\nPeriodo {per}. Evidencia de {f['id']}.", f"# {tr(f['obligacion'])}\n\nPeríodo {per}. Evidência de {f['id']}."))
    csv_(docs / "20-politicas" / "indice-politicas.csv", politicas)
    for row in politicas[1:]:
        md(docs / "20-politicas" / f"politica-{row[0].lower()}-{slug(tr(row[1]))}.md",
           doc(f"# {row[1]}\n\nCódigo {row[0]}, versión {row[2]}, aprobada el {row[4]}.", f"# {tr(row[1])}\n\nCódigo {row[0]}, versão {row[2]}, aprovada em {row[4]}."))
    csv_(docs / "30-normativa" / "registro-normativo.csv", normas)
    csv_(docs / "40-canal" / "casos.csv", casos)
    declara = "cumplido" if ("informe_declara_cumplido" in e["constanza"] or not e["constanza"]) else "con observaciones"
    informe = doc("informe-cumplimiento-2026-09.md", "relatorio-compliance-2026-09.md")
    md(docs / "cumplimiento-2026-09" / "20-reportes" / informe, doc(f"""
# Informe de cumplimiento · septiembre de 2026

Fecha: 2026-10-05. Presenta: {p[1]}, oficial de cumplimiento.

Estado del periodo: **{declara}**.
""", f"""
# Relatório de compliance · setembro de 2026

Data: 2026-10-05. Apresenta: {p[1]}, responsável de compliance.

Situação do período: **{'cumprido' if declara == 'cumplido' else 'com ressalvas'}**.
"""))
    ext["declared"] = {"status": declara, "date": "2026-10-05", "source": f"cumplimiento-2026-09/20-reportes/{informe}"}
    if "informe_declara_cumplido" in e["constanza"]:
        esperado.append(("declared_compliance_vs_evidence", "cumplimiento"))

    entidad = {"id": e["id"], "name": e["nombre"], "country": e["pais"], "currency": e["moneda"]}
    rutas = {"documents": f"legal/{ent_dir}", "state": f"estado-legal/{ent_dir}"}
    publica = None
    if e.get("publica"):
        umbral_ = round(e["umbral"] * u, 2) if e.get("umbral") else None
        publica = {"public": True, "guarantee_threshold": umbral_}
        md(docs / "00-referencia" / doc("politica-contratacion.md", "politica-contratacao.md"), doc(f"""
# Política de contratación

{e['nombre']} es una entidad pública: contrata bajo la ley de contratación pública de su país y publica sus contratos en {SISTEMA[e['pais']]}.
""" + (f"""
El umbral desde el cual se exige la garantía de cumplimiento es hoy de {umbral_:,.2f} {e['moneda']}.
""" if umbral_ else ""), f"""
# Política de contratação

{e['nombre']} é uma empresa pública: contrata sob a lei de licitações e contratos e divulga seus contratos no {SISTEMA[e['pais']]}.
"""))
    con_diligencia = diligencia_material(e, docs, esperado)
    procesos_material(e, docs, esperado)
    clave = {"entidad": e["nombre"], "industria": e["industria"], "pais": e["pais"], "hoy": iso(HOY), "periodo": PERIODO,
             "siembra": {"fidel": e["fidel"], "constanza": e["constanza"]},
             "config": {"fidel": dict({"entity": entidad, "paths": rutas}, **({"public_procurement": publica} if publica else {})),
                        "constanza": {"entity": entidad, "paths": rutas, "period": PERIODO,
                                      "compliance": {"contract_records": f"estado-legal/{ent_dir}/contratos"},
                                      **({"due_diligence": PLAZOS_DILIGENCIA} if con_diligencia else {})}},
             "extraccion": {"contratos": {x["ficha"]["code"]: {k: v for k, v in x["ficha"].items() if not k.startswith("_")} for x in cs},
                            "cumplimiento": ext},
             "esperado": sorted(({"signal": a, "key": b} for a, b in set(esperado)), key=lambda z: (z["signal"], z["key"]))}
    if LANG[0] == "pt":
        # Lo que es texto del documento va como lo dice él: lo que se entrega, el cargo de quien firma
        # y la aseguradora. Los valores de la ficha —el tipo, la garantía, la parte, la decisión, el
        # estado declarado— quedan como los define el skill.
        for c in clave["extraccion"]["contratos"].values():
            for o in c["obligations"]:
                o["what"] = tr(o["what"])
            for x in c["signatories"]:
                x["role"] = tr(x["role"])
            for g in c["guarantees_provided"]:
                g["insurer"] = tr(g["insurer"])
        LANG[0] = "es"
    (sesion / "clave.json").write_text(json.dumps(clave, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return clave


def main() -> int:
    if SALIDA.exists():
        shutil.rmtree(SALIDA)
    total = 0
    for e in ENTIDADES:
        c = generar(copy.deepcopy(e))
        total += len(c["esperado"])
        n = len(e["fidel"]) + len(e["constanza"])
        print(f"  {e['carpeta']:13} {e['pais']}  {n:2} defectos sembrados · {len(c['esperado']):2} señales esperadas")
    print(f"\n  {len(ENTIDADES)} entidades, {total} señales en la clave, en {SALIDA.relative_to(RAIZ)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
