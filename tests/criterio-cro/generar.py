#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""El material de prueba de la familia CRO: un banco en Colombia, una aseguradora en el Perú, una
cooperativa de crédito en Brasil y dos entidades de control.

    python3 tests/criterio-cro/generar.py          escribe tests/criterio-cro/material/

Cada entidad trae su carpeta de riesgos al 25 de noviembre de 2026, con octubre como el último periodo
cerrado: la declaración de apetito, la política de riesgo operacional, la matriz de riesgos, los límites y
los indicadores clave en `00-marco/`; la exposición de octubre y los planes de acción en
`10-exposicion/`; los valores de los indicadores y sus acciones en `20-indicadores/`; la base de eventos
de pérdida en `30-eventos/`; y el acta del comité de riesgos de octubre en `40-actas/`. La cooperativa de
Brasil trae sus documentos y sus columnas en portugués.

**La clave la escribe este archivo, no el motor.** Cada defecto se siembra a propósito y su señal esperada
queda escrita en `clave.json`, junto con lo que el agente tendría que extraer de los documentos escritos
—la fecha en que la junta revisó la declaración, el exceso que aprobó el comité y la acción que acordó
sobre un indicador— y la configuración que deja el setup. El motor no la ve; `evaluar.py` compara lo que
el motor levanta contra ella, y una señal de más cuenta igual que una de menos.

**Cuántas veces.** El banco trae cada defecto tres veces y la aseguradora y la cooperativa, dos (`veces`),
cada repetición en su propia fila; la declaración vencida va una vez, porque hay una sola. Así la familia
pasa de 73 señales sembradas, la muestra que pide el piso del 95 % sin fallas (decisión 0020).

**Las entidades de control no tienen ningún defecto**, y sí los casos que se parecen a uno: un límite
excedido con su plan de acción, tres excedidos con el exceso aprobado en el acta, un límite mínimo que la
exposición supera por arriba, un reporte que llega el último día del plazo, un límite que se revisa el mes
que viene, un riesgo alto medido solo por un indicador, un riesgo medio sin límite, dos indicadores en
alerta con la acción en el acta, otro en alerta con la acción en la tabla, otro justo fuera de su alerta, un
evento registrado el último día del plazo, el mismo tipo de evento en otro proceso y dos eventos iguales
con uno fuera de la ventana. Todo es determinista: el mismo material cada vez, byte a byte. Los nombres,
las empresas y los documentos son inventados.
"""
from __future__ import annotations

import datetime as dt
import json
import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(RAIZ / "tests" / "sintetico"))
import formatos as FMT  # noqa: E402  (Word, Excel y PDF sin dependencias y con fecha fija, los mismos de las demás familias)

SALIDA = AQUI / "material"
HOY, PERIODO = dt.date(2026, 11, 25), "2026-10"
METODO = {"report_days": 10, "statement_review_months": 12, "registration_days": 30, "repeat_window_months": 12}
TODAS = {"exceso", "dueno", "revision", "tarde_reporte", "sin_limite", "declaracion",
         "alerta", "sin_reporte", "incompleto", "tarde_evento", "repetido", "sin_riesgo"}

ENTIDADES = [
    {"carpeta": "banca-co", "industria": "banca", "pais": "CO", "id": "901777333", "nombre": "Banco Andino Sintético", "moneda": "COP", "lengua": "es",
     "siembra": set(TODAS), "veces": 3},
    {"carpeta": "seguros-pe", "industria": "seguros", "pais": "PE", "id": "20607773331", "nombre": "Seguros del Sur Sintética", "moneda": "PEN", "lengua": "es",
     "siembra": set(TODAS), "veces": 2},
    {"carpeta": "cooperativa-br", "industria": "cooperativa", "pais": "BR", "id": "12345678000190", "nombre": "Cooperativa Vale Sintética", "moneda": "BRL",
     "lengua": "pt", "siembra": set(TODAS), "veces": 2},
    {"carpeta": "control-co", "industria": "banca", "pais": "CO", "id": "901888444", "nombre": "Banco Control de Riesgos Sintético", "moneda": "COP",
     "lengua": "es", "siembra": set(), "veces": 1},
    {"carpeta": "control-br", "industria": "cooperativa", "pais": "BR", "id": "98765432000110", "nombre": "Cooperativa Controle Sintética", "moneda": "BRL",
     "lengua": "pt", "siembra": set(), "veces": 1},
    # Grupo C: México, con la banca.
    {"carpeta": "banca-mx", "industria": "banca", "pais": "MX", "id": "BMS0907153R2", "nombre": "Banco Mesoamericano Sintético", "moneda": "MXN",
     "lengua": "es", "siembra": set(TODAS), "veces": 2},
    # Grupo D: Ecuador, con la banca.
    {"carpeta": "banca-ec", "industria": "banca", "pais": "EC", "id": "1790123456001", "nombre": "Banco del Pichincha Sur Sintético", "moneda": "USD",
     "lengua": "es", "siembra": set(TODAS), "veces": 2},
    # Grupo E: los países núcleo. Chile con los seguros y Panamá con la banca.
    {"carpeta": "seguros-cl", "industria": "seguros", "pais": "CL", "id": "96845678-0", "nombre": "Aseguradora de los Andes Sintética", "moneda": "CLP",
     "lengua": "es", "siembra": set(TODAS), "veces": 2},
    {"carpeta": "banca-pa", "industria": "banca", "pais": "PA", "id": "155676543-2-2014", "nombre": "Banco Bahía de Panamá Sintético", "moneda": "USD",
     "lengua": "es", "siembra": set(TODAS), "veces": 2},
    # Grupo F: industrias nuevas. Chile con la energía: una generadora y distribuidora, con su propio marco de apetito.
    {"carpeta": "energia-cl", "industria": "energia", "pais": "CL", "id": "96512378-4", "nombre": "Energía del Maule Sintética", "moneda": "CLP",
     "lengua": "es", "textos": "es-energia", "siembra": set(TODAS) | {"plan_vencido"}, "veces": 2},
    # Balanza de industrias: Colombia con el petróleo y el gas, con su propio marco de apetito.
    {"carpeta": "oil-gas-co", "industria": "oil-gas", "pais": "CO", "id": "900555934", "nombre": "Petrolera de los Llanos Orientales Sintética", "moneda": "COP",
     "lengua": "es", "textos": "es-oil-gas", "siembra": set(TODAS) | {"plan_vencido"}, "veces": 2},
    # Fase 2: Colombia con la minería.
    {"carpeta": "mineria-co", "industria": "mineria", "pais": "CO", "id": "900555476", "nombre": "Minera del Nordeste Antioqueño Sintética", "moneda": "COP",
     "lengua": "es", "textos": "es-mineria", "siembra": set(TODAS) | {"plan_vencido"}, "veces": 2},
]

# Lo que cambia entre el español y el portugués: los nombres de los archivos, las columnas y los valores.
T = {
    "es": {
        "matriz": ("matriz_de_riesgos.xlsx", ["Riesgo", "Nombre", "Calificación", "Proceso", "Dueño"]),
        "limites": ("limites.xlsx", ["Límite", "Riesgo", "Métrica", "Valor del límite", "Sentido", "Dueño", "Próxima revisión", "Unidad"]),
        "indicadores": ("indicadores_clave.xlsx", ["Indicador", "Nombre", "Riesgo", "Umbral de alerta", "Umbral de límite", "Sentido", "Dueño"]),
        "exposicion": ("exposicion_2026-10.xlsx", ["Límite", "Exposición", "Periodo", "Fecha de reporte", "Área"]),
        "planes": ("planes_de_accion.xlsx", ["Límite", "Plan de acción", "Responsable", "Fecha compromiso"]),
        "valores": ("valores_indicadores_2026-10.xlsx", ["Indicador", "Periodo", "Valor"]),
        "acciones": ("acciones_indicadores.xlsx", ["Indicador", "Periodo", "Acción", "Responsable"]),
        "eventos": ("base_de_eventos.xlsx", ["Evento", "Fecha de ocurrencia", "Fecha de descubrimiento", "Fecha de registro", "Proceso", "Tipo",
                                             "Causa", "Monto", "Riesgo"]),
        "declaracion": "declaracion_de_apetito.pdf", "politica": "politica_de_riesgo_operacional.pdf", "acta": "acta_comite_riesgos_2026-10.pdf",
        "alto": "Alto", "critico": "Crítico", "medio": "Medio", "max": "Máximo", "min": "Mínimo", "mayor": "Mayor", "menor": "Menor",
        "riesgos": {"R-01": ("Riesgo de crédito de consumo", "Crédito", "Vicepresidencia de crédito"), "R-02": ("Riesgo de liquidez", "Tesorería", "Tesorería"),
                    "R-03": ("Fraude externo en canales", "Canales", "Operaciones"), "R-04": ("Continuidad del negocio", "Tecnología", "Tecnología"),
                    "R-05": ("Riesgo reputacional", "Mercadeo", "Mercadeo"), "R-06": ("Riesgo de contraparte", "Tesorería", "Tesorería")},
        "metricas": {"L-01": "Cartera vencida de consumo", "L-02": "Indicador de cobertura de liquidez", "L-03": "Concentración en el mayor deudor",
                     "L-04": "Pérdidas por fraude externo sobre ingresos", "L-05": "Exposición a contrapartes sin calificación"},
        "kri": {"KRI-01": "Transacciones fraudulentas por millón", "KRI-02": "Disponibilidad de los canales digitales",
                "KRI-03": "Rotación del personal de crédito", "KRI-04": "Días sin una prueba del plan de continuidad",
                "KRI-05": "Concentración de los depósitos en los 20 mayores"},
        "procesos": {"canales": "Canales", "sucursales": "Sucursales", "tesoreria": "Tesorería", "mercadeo": "Mercadeo", "tecnologia": "Tecnología",
                     "credito": "Crédito"},
        "tipos": {"fraude": "Fraude con tarjeta", "liquidacion": "Error de liquidación", "multa": "Multa por publicidad", "caida": "Caída del canal digital",
                  "desembolso": "Error de desembolso"},
        "causas": {"fraude": "Clonación de tarjetas", "liquidacion": "Digitación de la tasa", "multa": "Pieza publicada sin revisión",
                   "caida": "Falla del proveedor de nube", "desembolso": "Cuenta de destino errada"},
        "areas": {"L-01": "Crédito", "L-02": "Tesorería", "L-03": "Crédito", "L-04": "Operaciones", "L-05": "Tesorería"},
        "planes_txt": ("Venta de cartera del mayor deudor y cupo congelado", "Vicepresidencia de crédito"),
        "accion_tabla": "Campaña de captación de depósitos minoristas",
        # Lo que se agrega en todas las entidades: un segundo exceso aprobado en el acta y un segundo indicador en alerta con su acción en el acta.
        "l06": "Pérdidas operacionales sobre el patrimonio", "l07": "Exposición al mayor banco corresponsal", "kri06": "Partidas sin conciliar a fin de mes",
        "accion06": "Conciliación diaria automática de las cuentas puente",
        # Las repeticiones de cada defecto: la segunda vez (2) y la tercera (3), cada una con su fila.
        "rep": {
            "exceso": {2: "Cartera vencida de vivienda", 3: "Cartera vencida comercial"},
            "dueno": {2: "Concentración sectorial de la cartera", 3: "Descalce de plazos a 30 días"},
            "revision": {2: "Exposición en moneda extranjera", 3: "Inversiones de baja liquidez"},
            "tarde_reporte": {2: "Cupos de contraparte utilizados", 3: "Pérdidas por errores operativos sobre ingresos"},
            "sin_limite": {2: ("Riesgo de tasa de interés", "Tesorería", "Tesorería"), 3: ("Riesgo de modelo", "Riesgos", "Gerencia de riesgos")},
            "alerta": {2: "Reclamos por cada 10.000 clientes", 3: "Incidentes de seguridad por mes"},
            "sin_reporte": {2: "Cancelaciones de productos en el primer mes", 3: "Operaciones con errores de digitación"},
            "incompleto": {2: ("Sucursales", "Cheque devuelto mal procesado", "Endoso sin verificar"),
                           3: ("", "Reverso de pago tardío", "Proceso manual de reversos")},
            "tarde_evento": {2: ("Canales", "Suplantación en el canal telefónico", "Validación de identidad débil"),
                             3: ("Tecnología", "Falla del cajero automático", "Mantenimiento vencido")},
            "repetido": {2: ("Sucursales", "Faltante de efectivo", "Arqueo sin doble firma"),
                         3: ("Tesorería", "Error de conciliación", "Cuenta puente sin revisión")},
            "sin_riesgo": {2: ("Mercadeo", "Sanción por tratamiento de datos", "Base usada sin autorización", "R-08"),
                           3: ("Gestión humana", "Pérdida de un litigio laboral", "Horas extra sin pagar", "R-07")},
        },
    },
    "pt": {
        "matriz": ("matriz_de_riscos.xlsx", ["Risco", "Nome", "Classificação", "Processo", "Responsável"]),
        "limites": ("limites.xlsx", ["Limite", "Risco", "Métrica", "Valor do limite", "Sentido", "Responsável", "Próxima revisão", "Unidade"]),
        "indicadores": ("indicadores_chave.xlsx", ["Indicador", "Nome", "Risco", "Limiar de alerta", "Limiar de limite", "Sentido", "Responsável"]),
        "exposicion": ("exposicao_2026-10.xlsx", ["Limite", "Exposição", "Período", "Data do reporte", "Área"]),
        "planes": ("planos_de_acao.xlsx", ["Limite", "Plano de ação", "Responsável", "Data compromisso"]),
        "valores": ("valores_indicadores_2026-10.xlsx", ["Indicador", "Período", "Valor"]),
        "acciones": ("acoes_indicadores.xlsx", ["Indicador", "Período", "Ação", "Responsável"]),
        "eventos": ("base_de_eventos.xlsx", ["Evento", "Data de ocorrência", "Data de descoberta", "Data de registro", "Processo", "Tipo",
                                             "Causa", "Valor da perda", "Risco"]),
        "declaracion": "declaracao_de_apetite.pdf", "politica": "politica_de_risco_operacional.pdf", "acta": "ata_comite_riscos_2026-10.pdf",
        "alto": "Alto", "critico": "Crítico", "medio": "Médio", "max": "Máximo", "min": "Mínimo", "mayor": "Maior", "menor": "Menor",
        "riesgos": {"R-01": ("Risco de crédito pessoal", "Crédito", "Diretoria de crédito"), "R-02": ("Risco de liquidez", "Tesouraria", "Tesouraria"),
                    "R-03": ("Fraude externa nos canais", "Canais", "Operações"), "R-04": ("Continuidade de negócios", "Tecnologia", "Tecnologia"),
                    "R-05": ("Risco reputacional", "Marketing", "Marketing"), "R-06": ("Risco de contraparte", "Tesouraria", "Tesouraria")},
        "metricas": {"L-01": "Carteira vencida de crédito pessoal", "L-02": "Índice de liquidez de curto prazo", "L-03": "Concentração no maior devedor",
                     "L-04": "Perdas por fraude externa sobre receitas", "L-05": "Exposição a contrapartes sem rating"},
        "kri": {"KRI-01": "Transações fraudulentas por milhão", "KRI-02": "Disponibilidade dos canais digitais",
                "KRI-03": "Rotatividade da equipe de crédito", "KRI-04": "Dias sem teste do plano de continuidade",
                "KRI-05": "Concentração dos depósitos nos 20 maiores"},
        "procesos": {"canales": "Canais", "sucursales": "Agências", "tesoreria": "Tesouraria", "mercadeo": "Marketing", "tecnologia": "Tecnologia",
                     "credito": "Crédito"},
        "tipos": {"fraude": "Fraude com cartão", "liquidacion": "Erro de liquidação", "multa": "Multa por publicidade", "caida": "Queda do canal digital",
                  "desembolso": "Erro de desembolso"},
        "causas": {"fraude": "Clonagem de cartões", "liquidacion": "Digitação da taxa", "multa": "Peça publicada sem revisão",
                   "caida": "Falha do provedor de nuvem", "desembolso": "Conta de destino errada"},
        "areas": {"L-01": "Crédito", "L-02": "Tesouraria", "L-03": "Crédito", "L-04": "Operações", "L-05": "Tesouraria"},
        "planes_txt": ("Cessão da carteira do maior devedor e limite congelado", "Diretoria de crédito"),
        "accion_tabla": "Campanha de captação de depósitos de varejo",
        "l06": "Perdas operacionais sobre o patrimônio", "l07": "Exposição ao maior banco correspondente", "kri06": "Itens sem conciliar no fim do mês",
        "accion06": "Conciliação diária automática das contas transitórias",
        "rep": {
            "exceso": {2: "Carteira vencida imobiliária", 3: "Carteira vencida comercial"},
            "dueno": {2: "Concentração setorial da carteira", 3: "Descasamento de prazos em 30 dias"},
            "revision": {2: "Exposição em moeda estrangeira", 3: "Investimentos de baixa liquidez"},
            "tarde_reporte": {2: "Limites de contraparte utilizados", 3: "Perdas por erros operacionais sobre receitas"},
            "sin_limite": {2: ("Risco de taxa de juros", "Tesouraria", "Tesouraria"), 3: ("Risco de modelo", "Riscos", "Gerência de riscos")},
            "alerta": {2: "Reclamações por 10.000 clientes", 3: "Incidentes de segurança por mês"},
            "sin_reporte": {2: "Cancelamentos de produtos no primeiro mês", 3: "Operações com erros de digitação"},
            "incompleto": {2: ("Agências", "Cheque devolvido processado errado", "Endosso sem verificação"),
                           3: ("", "Estorno de pagamento atrasado", "Processo manual de estornos")},
            "tarde_evento": {2: ("Canais", "Falsidade ideológica no canal telefônico", "Validação de identidade fraca"),
                             3: ("Tecnologia", "Falha do caixa eletrônico", "Manutenção vencida")},
            "repetido": {2: ("Agências", "Falta de numerário", "Contagem sem dupla assinatura"),
                         3: ("Tesouraria", "Erro de conciliação", "Conta transitória sem revisão")},
            "sin_riesgo": {2: ("Marketing", "Sanção por tratamento de dados", "Base usada sem autorização", "R-08"),
                           3: ("Gestão de pessoas", "Perda de processo trabalhista", "Horas extras não pagas", "R-07")},
        },
    },
}


# La energía: el mismo marco, con los riesgos, las métricas, los indicadores y los eventos de una
# generadora y distribuidora de energía. Lo demás —columnas, archivos, plazos— es el del español.
import copy  # noqa: E402

T["es-energia"] = copy.deepcopy(T["es"])
T["es-energia"].update({
    "riesgos": {"R-01": ("Riesgo de precio de la energía en bolsa", "Comercialización", "Gerencia comercial"), "R-02": ("Riesgo de liquidez", "Tesorería", "Tesorería"),
                "R-03": ("Pérdidas no técnicas y conexiones ilegales", "Distribución", "Operaciones"),
                "R-04": ("Continuidad de la operación de la red", "Tecnología", "Tecnología"),
                "R-05": ("Riesgo reputacional", "Comunicaciones", "Comunicaciones"), "R-06": ("Riesgo de contraparte", "Tesorería", "Tesorería")},
    "metricas": {"L-01": "Cartera vencida de clientes industriales", "L-02": "Cobertura de caja a 90 días", "L-03": "Concentración en el mayor comprador de energía",
                 "L-04": "Pérdidas por conexiones ilegales sobre ingresos", "L-05": "Exposición a contrapartes sin garantía"},
    "kri": {"KRI-01": "Conexiones ilegales detectadas por cada 10.000 usuarios", "KRI-02": "Disponibilidad del sistema SCADA",
            "KRI-03": "Rotación del personal de operación", "KRI-04": "Días sin una prueba del plan de continuidad",
            "KRI-05": "Concentración de las ventas en los 20 mayores clientes"},
    "procesos": {"canales": "Distribución", "sucursales": "Subestaciones", "tesoreria": "Tesorería", "mercadeo": "Comunicaciones",
                 "tecnologia": "Tecnología", "credito": "Facturación"},
    "tipos": {"fraude": "Conexión ilegal", "liquidacion": "Error de facturación", "multa": "Multa ambiental", "caida": "Caída del sistema SCADA",
              "desembolso": "Pago a proveedor errado"},
    "causas": {"fraude": "Manipulación del medidor", "liquidacion": "Lectura mal digitada", "multa": "Vertimiento sin permiso",
               "caida": "Falla del proveedor de nube", "desembolso": "Cuenta de destino errada"},
    "areas": {"L-01": "Facturación", "L-02": "Tesorería", "L-03": "Comercialización", "L-04": "Operaciones", "L-05": "Tesorería"},
    "planes_txt": ("Contrato de venta con un segundo comprador y cupo congelado", "Gerencia comercial"),
    "accion_tabla": "Diversificación de la cartera de clientes industriales",
    "l07": "Exposición al mayor proveedor de combustible",
    "rep": {
        "exceso": {2: "Cartera vencida de clientes residenciales", 3: "Cartera vencida de clientes comerciales"},
        "dueno": {2: "Concentración de la generación en una planta", 3: "Descalce de caja a 30 días"},
        "revision": {2: "Exposición en moneda extranjera", 3: "Inversiones de baja liquidez"},
        "tarde_reporte": {2: "Cupos de contraparte utilizados", 3: "Pérdidas por errores operativos sobre ingresos"},
        "sin_limite": {2: ("Riesgo hidrológico", "Generación", "Gerencia de generación"), 3: ("Riesgo regulatorio de la tarifa", "Regulación", "Gerencia de regulación")},
        "alerta": {2: "Reclamos por cada 10.000 usuarios", 3: "Incidentes de seguridad por mes"},
        "sin_reporte": {2: "Interrupciones del servicio por circuito", 3: "Lecturas con errores de digitación"},
        "incompleto": {2: ("Subestaciones", "Transformador averiado sin reporte", "Mantenimiento omitido"),
                       3: ("", "Reverso de pago tardío", "Proceso manual de reversos")},
        "tarde_evento": {2: ("Distribución", "Robo de cable en la red", "Vigilancia insuficiente"),
                         3: ("Tecnología", "Falla del sistema de medición", "Mantenimiento vencido")},
        "repetido": {2: ("Subestaciones", "Faltante de repuestos en el almacén", "Conteo sin doble firma"),
                     3: ("Tesorería", "Error de conciliación", "Cuenta puente sin revisión")},
        "sin_riesgo": {2: ("Comunicaciones", "Sanción por tratamiento de datos", "Base usada sin autorización", "R-08"),
                       3: ("Gestión humana", "Pérdida de un litigio laboral", "Horas extra sin pagar", "R-07")},
    },
    # Las frases del acta que son de un banco.
    "sust": [("mientras se refuerza el monitoreo transaccional", "mientras se refuerzan las inspecciones de los medidores"),
             ("mientras se abre la cuenta en el segundo corresponsal", "mientras se contrata un segundo proveedor de combustible"),
             ("el bloqueo preventivo de los BIN comprometidos", "el corte preventivo de las conexiones ilegales detectadas")],
})

# La minería (balanza de industrias): una minera de oro y cobre, con el precio de los metales, el hurto de
# mineral, los relaves y el despacho de la planta.
T["es-mineria"] = copy.deepcopy(T["es"])
T["es-mineria"].update({
    "riesgos": {"R-01": ("Riesgo de precio de los metales", "Comercialización", "Gerencia comercial"), "R-02": ("Riesgo de liquidez", "Tesorería", "Tesorería"),
                "R-03": ("Hurto de mineral y concentrado", "Transporte de concentrado", "Operaciones"),
                "R-04": ("Continuidad de la operación de la planta", "Tecnología", "Tecnología"),
                "R-05": ("Riesgo reputacional y social", "Relaciones con las comunidades", "Asuntos corporativos"), "R-06": ("Riesgo de contraparte", "Tesorería", "Tesorería")},
    "metricas": {"L-01": "Cuentas por cobrar vencidas de compradores de concentrado", "L-02": "Cobertura de caja a 90 días", "L-03": "Concentración en el mayor comprador de concentrado",
                 "L-04": "Pérdidas por hurto de mineral sobre ingresos", "L-05": "Exposición a contrapartes sin garantía"},
    "kri": {"KRI-01": "Faltantes de concentrado por cada 1.000 toneladas despachadas", "KRI-02": "Disponibilidad del sistema de control de la planta",
            "KRI-03": "Rotación del personal de operación de la mina", "KRI-04": "Días sin una inspección del depósito de relaves",
            "KRI-05": "Concentración de las ventas en los 5 mayores compradores"},
    "procesos": {"canales": "Transporte de concentrado", "sucursales": "Planta de beneficio", "tesoreria": "Tesorería", "mercadeo": "Relaciones con las comunidades",
                 "tecnologia": "Tecnología", "credito": "Facturación"},
    "tipos": {"fraude": "Hurto de concentrado", "liquidacion": "Error de liquidación de regalías", "multa": "Multa ambiental", "caida": "Caída del sistema de control de la planta",
              "desembolso": "Pago a proveedor errado"},
    "causas": {"fraude": "Precinto violado en el camión", "liquidacion": "Ley del mineral mal digitada", "multa": "Vertimiento de relaves sin permiso",
               "caida": "Falla del proveedor de nube", "desembolso": "Cuenta de destino errada"},
    "areas": {"L-01": "Facturación", "L-02": "Tesorería", "L-03": "Comercialización", "L-04": "Operaciones", "L-05": "Tesorería"},
    "planes_txt": ("Contrato de venta con un segundo comprador y cupo congelado", "Gerencia comercial"),
    "accion_tabla": "Diversificación de los compradores de concentrado",
    "l07": "Exposición al mayor contratista de transporte",
    "rep": {
        "exceso": {2: "Cuentas por cobrar vencidas de oro en barras", 3: "Cuentas por cobrar vencidas de socios"},
        "dueno": {2: "Concentración de la producción en un tajo", 3: "Descalce de caja a 30 días"},
        "revision": {2: "Exposición en moneda extranjera", 3: "Inversiones de baja liquidez"},
        "tarde_reporte": {2: "Cupos de contraparte utilizados", 3: "Pérdidas por errores operativos sobre ingresos"},
        "sin_limite": {2: ("Riesgo geotécnico del tajo", "Planeación minera", "Gerencia de planeación minera"),
                       3: ("Riesgo regulatorio de las regalías", "Regulación", "Gerencia de regulación")},
        "alerta": {2: "Bloqueos de las comunidades por mes", 3: "Incidentes de seguridad por mes"},
        "sin_reporte": {2: "Toneladas procesadas por turno", 3: "Muestras con errores de digitación"},
        "incompleto": {2: ("Planta de beneficio", "Molino averiado sin reporte", "Mantenimiento omitido"),
                       3: ("", "Reverso de pago tardío", "Proceso manual de reversos")},
        "tarde_evento": {2: ("Transporte de concentrado", "Asalto a un camión de concentrado", "Escolta insuficiente"),
                         3: ("Tecnología", "Falla de la báscula de despacho", "Mantenimiento vencido")},
        "repetido": {2: ("Planta de beneficio", "Faltante de reactivos en el almacén", "Conteo sin doble firma"),
                     3: ("Tesorería", "Error de conciliación", "Cuenta puente sin revisión")},
        "sin_riesgo": {2: ("Relaciones con las comunidades", "Sanción por tratamiento de datos", "Base usada sin autorización", "R-08"),
                       3: ("Gestión humana", "Pérdida de un litigio laboral", "Horas extra sin pagar", "R-07")},
    },
    "sust": [("mientras se refuerza el monitoreo transaccional", "mientras se refuerza la escolta de los despachos"),
             ("mientras se abre la cuenta en el segundo corresponsal", "mientras se contrata un segundo transportador"),
             ("el bloqueo preventivo de los BIN comprometidos", "la revisión preventiva de los precintos de los camiones")],
})

# El petróleo y el gas (balanza de industrias): una operadora de campos, con el precio del crudo, la producción
# diferida, el hurto de crudo en los oleoductos, los derrames y el SCADA de producción.
T["es-oil-gas"] = copy.deepcopy(T["es"])
T["es-oil-gas"].update({
    "riesgos": {"R-01": ("Riesgo de precio del crudo", "Comercialización", "Gerencia comercial"), "R-02": ("Riesgo de liquidez", "Tesorería", "Tesorería"),
                "R-03": ("Hurto de crudo y válvulas ilícitas en los oleoductos", "Transporte", "Operaciones"),
                "R-04": ("Continuidad de la operación de los campos", "Tecnología", "Tecnología"),
                "R-05": ("Riesgo reputacional y social", "Relaciones con las comunidades", "Asuntos corporativos"), "R-06": ("Riesgo de contraparte", "Tesorería", "Tesorería")},
    "metricas": {"L-01": "Cuentas por cobrar vencidas de compradores de crudo", "L-02": "Cobertura de caja a 90 días", "L-03": "Concentración en el mayor comprador de crudo",
                 "L-04": "Pérdidas por hurto de crudo sobre ingresos", "L-05": "Exposición a contrapartes sin garantía"},
    "kri": {"KRI-01": "Válvulas ilícitas detectadas por cada 100 km de oleoducto", "KRI-02": "Disponibilidad del SCADA de producción",
            "KRI-03": "Rotación del personal de operación de campo", "KRI-04": "Días sin una prueba del plan de contingencia de derrames",
            "KRI-05": "Concentración de las ventas en los 5 mayores compradores"},
    "procesos": {"canales": "Transporte por oleoducto", "sucursales": "Estaciones de bombeo", "tesoreria": "Tesorería", "mercadeo": "Relaciones con las comunidades",
                 "tecnologia": "Tecnología", "credito": "Facturación"},
    "tipos": {"fraude": "Hurto de crudo", "liquidacion": "Error de facturación de regalías", "multa": "Multa ambiental", "caida": "Caída del SCADA de producción",
              "desembolso": "Pago a proveedor errado"},
    "causas": {"fraude": "Válvula ilícita en el oleoducto", "liquidacion": "Volumen mal digitado", "multa": "Derrame sin plan de contingencia",
               "caida": "Falla del proveedor de nube", "desembolso": "Cuenta de destino errada"},
    "areas": {"L-01": "Facturación", "L-02": "Tesorería", "L-03": "Comercialización", "L-04": "Operaciones", "L-05": "Tesorería"},
    "planes_txt": ("Contrato de venta con un segundo comprador y cupo congelado", "Gerencia comercial"),
    "accion_tabla": "Diversificación de los compradores de crudo",
    "l07": "Exposición al mayor contratista de perforación",
    "rep": {
        "exceso": {2: "Cuentas por cobrar vencidas de gas natural", 3: "Cuentas por cobrar vencidas de socios"},
        "dueno": {2: "Concentración de la producción en un campo", 3: "Descalce de caja a 30 días"},
        "revision": {2: "Exposición en moneda extranjera", 3: "Inversiones de baja liquidez"},
        "tarde_reporte": {2: "Cupos de contraparte utilizados", 3: "Pérdidas por errores operativos sobre ingresos"},
        "sin_limite": {2: ("Riesgo geológico de las reservas", "Exploración", "Gerencia de exploración"),
                       3: ("Riesgo regulatorio de las regalías", "Regulación", "Gerencia de regulación")},
        "alerta": {2: "Bloqueos de las comunidades por mes", 3: "Incidentes de seguridad por mes"},
        "sin_reporte": {2: "Producción diferida por pozo", 3: "Mediciones con errores de digitación"},
        "incompleto": {2: ("Estaciones de bombeo", "Bomba averiada sin reporte", "Mantenimiento omitido"),
                       3: ("", "Reverso de pago tardío", "Proceso manual de reversos")},
        "tarde_evento": {2: ("Transporte por oleoducto", "Atentado contra el oleoducto", "Vigilancia insuficiente"),
                         3: ("Tecnología", "Falla del sistema de medición fiscal", "Mantenimiento vencido")},
        "repetido": {2: ("Estaciones de bombeo", "Faltante de repuestos en el almacén", "Conteo sin doble firma"),
                     3: ("Tesorería", "Error de conciliación", "Cuenta puente sin revisión")},
        "sin_riesgo": {2: ("Relaciones con las comunidades", "Sanción por tratamiento de datos", "Base usada sin autorización", "R-08"),
                       3: ("Gestión humana", "Pérdida de un litigio laboral", "Horas extra sin pagar", "R-07")},
    },
    "sust": [("mientras se refuerza el monitoreo transaccional", "mientras se refuerza la vigilancia de los oleoductos"),
             ("mientras se abre la cuenta en el segundo corresponsal", "mientras se contrata un segundo contratista de perforación"),
             ("el bloqueo preventivo de los BIN comprometidos", "el cierre preventivo de las válvulas ilícitas detectadas")],
})


def _pdf(md: str, ruta: Path) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    FMT.a_pdf(md, ruta)


def _xlsx(filas: list[list], ruta: Path) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    FMT.a_xlsx_tipado(filas, ruta)


def _norm(s: str) -> str:
    import re
    import unicodedata
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    return "_".join(x for x in re.split(r"[^a-z0-9]+", s) if x)


def _monto(x: float, lengua: str) -> str:
    return f"{x:,.0f}".replace(",", ".")


# El inventario de modelos, incluidos los de IA (model-inventory).
# La autoevaluación de riesgos y controles (rcsa-record).
RCSA = {"banca-co": ["efectivo_con_perdidas"], "seguros-cl": ["sin_evaluar"], "banca-mx": ["efectivo_con_perdidas", "sin_evaluar"],
        "mineria-co": ["efectivo_con_perdidas"], "banca-pa": ["sin_evaluar"]}
MODELOS = {"banca-co": ["validacion_vencida", "no_independiente"], "seguros-pe": ["sin_duenio"], "banca-mx": ["nunca_validado"],
           "banca-ec": ["validacion_vencida"], "seguros-cl": ["no_independiente", "sin_duenio"], "banca-pa": ["nunca_validado", "validacion_vencida"],
           "energia-cl": ["sin_duenio"]}
PLAZOS_MODELOS = {"alto": 12, "medio": 24, "bajo": 36}


def modelos_material(e: dict, docs: Path, esp) -> bool:
    if e["pais"] == "BR":
        return False
    s = MODELOS.get(e["carpeta"], [])
    inv = [["modelo", "tipo", "uso", "dueno", "desarrollador", "riesgo", "en_produccion", "ultima_validacion", "validador"],
           ["Scoring de originación", "crédito", "Aprobación de solicitudes", "Riesgo de crédito", "Analítica", "alto", "sí", "2026-03-10", "Validación independiente"],
           ["Detección de fraude transaccional", "fraude", "Alertas en línea", "Prevención del fraude", "Analítica", "alto", "sí", "2026-05-20", "Validación independiente"],
           ["Asistente de servicio al cliente", "IA generativa", "Respuestas en canales digitales", "Canales digitales", "Proveedor externo", "medio", "sí", "2025-08-15", "Riesgo de modelo"],
           ["Piloto de cobranza conversacional", "IA generativa", "Prueba con 200 clientes", "Cobranza", "Analítica", "bajo", "no", "", ""]]
    if "validacion_vencida" in s:
        inv[1][7] = "2025-06-30"
        esp("model_validation_overdue", "modelo:scoring_de_originacion:validacion")
    if "nunca_validado" in s:
        inv[3][7], inv[3][8] = "", ""
        esp("model_validation_overdue", "modelo:asistente_de_servicio_al_cliente:validacion")
    if "no_independiente" in s:
        inv[2][8] = "Analítica"
        esp("model_validation_not_independent", "modelo:deteccion_de_fraude_transaccional:independencia")
    if "sin_duenio" in s:
        inv[3][3] = ""
        esp("model_without_owner", "modelo:asistente_de_servicio_al_cliente:dueno")
    ruta = docs / "50-modelos" / "inventario.csv"
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text("\n".join(";".join(str(c) for c in f) for f in inv) + "\n", encoding="utf-8")
    # El plazo de validación lo dice la política de la organización, no solo la configuración.
    _pdf(f"# Política de riesgo de modelo · {e['nombre']}\n\nAprobada por el comité de riesgos.\n\n"
         "Todo modelo en producción tiene un dueño y lo valida un área distinta de la que lo desarrolló. "
         f"Un modelo de riesgo alto se valida cada {PLAZOS_MODELOS['alto']} meses; uno de riesgo medio, cada {PLAZOS_MODELOS['medio']} meses; "
         f"y uno de riesgo bajo, cada {PLAZOS_MODELOS['bajo']} meses. Los modelos de inteligencia artificial siguen la misma regla.\n",
         docs / "50-modelos" / "politica-de-riesgo-de-modelo.pdf")
    return True


def construir(e: dict) -> dict:
    """La carpeta de una entidad y su clave."""
    s, t, pt = e["siembra"], T[e.get("textos", e["lengua"])], e["lengua"] == "pt"
    R = t["rep"]

    def veces(tipo: str) -> list[int]:
        """Las repeticiones de un defecto sembrado: la segunda y la tercera vez, cada una en su fila."""
        return list(range(2, e["veces"] + 1)) if tipo in s else []
    raiz = SALIDA / e["carpeta"]
    nombre_carpeta = f"{e['id'].lower()}-{_norm(e['nombre']).replace('_', '-')}"
    docs = raiz / "riesgos" / nombre_carpeta
    esperado = []

    def esp(signal: str, key: str) -> None:
        esperado.append({"signal": signal, "key": key})

    # ------------------------------------------------------------ 00-marco · la declaración y la política
    revisada = "2025-08-28" if "declaracion" in s else "2026-02-26"      # hace 15 meses, o hace 9 (control)
    if "declaracion" in s:
        esp("appetite_statement_outdated", "declaracion:")
    decl = f"00-marco/{t['declaracion']}"
    if pt:
        _pdf(f"# Declaração de apetite por riscos · {e['nombre']}\n\nRevisada e aprovada pelo conselho de administração na sessão de {revisada}.\n\n"
             "O conselho revisa esta declaração pelo menos a cada 12 meses.\n\n"
             "As áreas reportam sua exposição contra cada limite nos 10 dias corridos seguintes ao fechamento de cada mês.\n\n"
             "Os limites, seu sentido e seu responsável estão na tabela de limites, que faz parte desta declaração.\n", docs / decl)
        _pdf(f"# Política de risco operacional · {e['nombre']}\n\nTodo evento de perda é registrado na base de eventos em até 30 dias corridos desde sua descoberta.\n\n"
             "Dois eventos do mesmo tipo no mesmo processo dentro de 12 meses são tratados como recorrentes.\n", docs / "00-marco" / t["politica"])
    else:
        _pdf(f"# Declaración de apetito por riesgo · {e['nombre']}\n\nRevisada y aprobada por la junta directiva en su sesión del {revisada}.\n\n"
             "La junta revisa esta declaración al menos cada 12 meses.\n\n"
             "Las áreas reportan su exposición contra cada límite dentro de los 10 días calendario siguientes al cierre de cada mes.\n\n"
             "Los límites, su sentido y su dueño están en la tabla de límites, que hace parte de esta declaración.\n", docs / decl)
        _pdf(f"# Política de riesgo operacional · {e['nombre']}\n\nTodo evento de pérdida se registra en la base de eventos dentro de los 30 días calendario "
             "siguientes a su descubrimiento.\n\nDos eventos del mismo tipo en el mismo proceso dentro de 12 meses se tratan como recurrentes.\n",
             docs / "00-marco" / t["politica"])

    # ------------------------------------------------------------ 00-marco · la matriz, los límites y los indicadores
    rs = t["riesgos"]
    calif = {"R-01": t["alto"], "R-02": t["critico"], "R-03": t["alto"], "R-04": t["alto"], "R-05": t["medio"], "R-06": t["alto"]}
    matriz = [[r, rs[r][0], calif[r], rs[r][1], rs[r][2]] for r in sorted(rs)]
    for i in veces("sin_limite"):                      # un riesgo alto más, sin límite ni indicador
        nom, proc, dueno = R["sin_limite"][i]
        matriz.append([f"R-1{i}", nom, t["alto"], proc, dueno])
        esp("risk_without_limit", f"riesgo:R-1{i}")
    _xlsx([t["matriz"][1]] + matriz, docs / "00-marco" / t["matriz"][0])
    # R-04 solo lo mide KRI-04. Sembrado: KRI-04 no existe y R-04, alto, no tiene con qué medirse.
    # R-05 es medio y no tiene límite ni indicador: no es una señal.
    if "sin_limite" in s:
        esp("risk_without_limit", "riesgo:R-04")
    m = t["metricas"]
    rev_l02 = "2026-06-30" if "revision" in s else "2026-12-15"
    if "revision" in s:
        esp("limit_review_overdue", "revision:L-02")
    if "dueno" in s:
        esp("limit_without_owner", "dueno:L-02")
    lim = [t["limites"][1],
           ["L-01", "R-01", m["L-01"], 6, t["max"], rs["R-01"][2], "2027-03-31", "%"],
           ["L-02", "R-02", m["L-02"], 120, t["min"], "" if "dueno" in s else rs["R-02"][2], rev_l02, "%"],
           ["L-03", "R-01", m["L-03"], 10, t["max"], rs["R-01"][2], "2027-03-31", "%"],
           ["L-04", "R-03", m["L-04"], 0.5, t["max"], rs["R-03"][2], "2027-06-30", "%"],
           ["L-05", "R-06", m["L-05"], 15, t["max"], rs["R-06"][2], "2027-06-30", "%"],
           ["L-06", "R-03", t["l06"], 1.0, t["max"], rs["R-03"][2], "2027-06-30", "%"],   # excedido, con el exceso aprobado en el acta
           ["L-07", "R-06", t["l07"], 20, t["max"], rs["R-06"][2], "2027-06-30", "%"]]    # igual
    # Las repeticiones: cada defecto en un límite propio, con todo lo demás en orden.
    # (límite, riesgo, valor del límite, exposición, fecha de reporte, próxima revisión, dueño)
    extra = []
    for i in veces("exceso"):
        extra.append((f"L-1{i}", "R-01", R["exceso"][i], {2: 4, 3: 5}[i], {2: 4.6, 3: 5.9}[i], "2026-11-06", "2027-03-31", rs["R-01"][2]))
        esp("limit_breached_without_plan", f"limite:L-1{i}")
    # Un exceso con su plan abierto y vencido (solo donde se siembra: la tabla de planes trae entonces su estado).
    if "plan_vencido" in s:
        extra.append(("L-51", "R-01", "Cartera vencida de grandes clientes", 8, 9.4, "2026-11-06", "2027-03-31", rs["R-01"][2]))
        esp("breach_plan_overdue", "plan_vencido:L-51")
    for i in veces("dueno"):
        extra.append((f"L-2{i}", {2: "R-01", 3: "R-02"}[i], R["dueno"][i], {2: 25, 3: 10}[i], {2: 21, 3: 7}[i], "2026-11-05", "2027-03-31", ""))
        esp("limit_without_owner", f"dueno:L-2{i}")
    for i in veces("revision"):
        extra.append((f"L-3{i}", {2: "R-06", 3: "R-02"}[i], R["revision"][i], {2: 20, 3: 8}[i], {2: 14, 3: 5}[i], "2026-11-04",
                      {2: "2026-05-31", 3: "2026-04-30"}[i], rs[{2: "R-06", 3: "R-02"}[i]][2]))
        esp("limit_review_overdue", f"revision:L-3{i}")
    for i in veces("tarde_reporte"):
        extra.append((f"L-4{i}", {2: "R-06", 3: "R-03"}[i], R["tarde_reporte"][i], {2: 80, 3: 0.3}[i], {2: 62, 3: 0.2}[i],
                      {2: "2026-11-16", 3: "2026-11-21"}[i], "2027-06-30", rs[{2: "R-06", 3: "R-03"}[i]][2]))
        esp("exposure_report_late", f"reporte:L-4{i}")
    lim += [[lid, rie, met, val, t["max"], dueno, revi, "%"] for lid, rie, met, val, _, _, revi, dueno in extra]
    _xlsx(lim, docs / "00-marco" / t["limites"][0])
    k = t["kri"]
    kri = [t["indicadores"][1],
           ["KRI-01", k["KRI-01"], "R-03", 40, 60, t["mayor"], rs["R-03"][2]],
           ["KRI-02", k["KRI-02"], "R-03", 99.5, 99, t["menor"], rs["R-04"][2]],
           ["KRI-03", k["KRI-03"], "R-01", 8, 12, t["mayor"], rs["R-01"][2]],
           ["KRI-05", k["KRI-05"], "R-02", 25, 30, t["mayor"], rs["R-02"][2]]]
    if "sin_limite" not in s:
        kri.insert(4, ["KRI-04", k["KRI-04"], "R-04", 180, 365, t["mayor"], rs["R-04"][2]])
    kri.append(["KRI-06", t["kri06"], "R-02", 5, 10, t["mayor"], rs["R-02"][2]])        # en alerta, con la acción en el acta
    for i in veces("alerta"):
        kri.append([f"KRI-1{i}", R["alerta"][i], {2: "R-05", 3: "R-03"}[i], {2: 15, 3: 3}[i], {2: 25, 3: 6}[i], t["mayor"], rs[{2: "R-05", 3: "R-03"}[i]][2]])
        esp("kri_alert_without_action", f"alerta:KRI-1{i}")
    for i in veces("sin_reporte"):
        kri.append([f"KRI-2{i}", R["sin_reporte"][i], {2: "R-05", 3: "R-01"}[i], {2: 10, 3: 20}[i], {2: 15, 3: 40}[i], t["mayor"], rs[{2: "R-05", 3: "R-01"}[i]][2]])
        esp("kri_not_reported", f"reporte:KRI-2{i}")
    _xlsx(kri, docs / "00-marco" / t["indicadores"][0])

    # ------------------------------------------------------------ 10-exposicion
    # Plazo: 10 días después del 31 de octubre, el 10 de noviembre. L-02 reporta el 18 (sembrado) o el 10 (control: el último día).
    rep_l02 = "2026-11-18" if "tarde_reporte" in s else "2026-11-10"
    if "tarde_reporte" in s:
        esp("exposure_report_late", "reporte:L-02")
    if "exceso" in s:
        esp("limit_breached_without_plan", "limite:L-01")
    a = t["areas"]
    _xlsx([t["exposicion"][1],
           ["L-01", 6.4 if "exceso" in s else 5.8, PERIODO, "2026-11-06", a["L-01"]],
           ["L-02", 131, PERIODO, rep_l02, a["L-02"]],                                   # mínimo 120: 131 está dentro
           ["L-03", 11.2, PERIODO, "2026-11-05", a["L-03"]],                              # excedido, con su plan
           ["L-04", 0.62, PERIODO, "2026-11-07", a["L-04"]],                              # excedido, con el exceso aprobado en el acta
           ["L-05", 12, PERIODO, "2026-11-09", a["L-05"]],
           ["L-06", 1.1, PERIODO, "2026-11-08", a["L-04"]],
           ["L-07", 23, PERIODO, "2026-11-09", a["L-05"]]]
          + [[lid, expo, PERIODO, fecha_rep, rs[rie][2] if rie in rs else a["L-01"]] for lid, rie, _, _, expo, fecha_rep, _, _ in extra],
          docs / "10-exposicion" / t["exposicion"][0])
    planes = [t["planes"][1], ["L-03", t["planes_txt"][0], t["planes_txt"][1], "2027-01-31"]]
    if "plan_vencido" in s:
        planes = [planes[0] + ["Estado"], planes[1] + ["Abierto"],
                  ["L-51", "Cobranza prejudicial de los diez mayores clientes", t["planes_txt"][1], "2026-10-20", "Abierto"]]
    _xlsx(planes, docs / "10-exposicion" / t["planes"][0])

    # ------------------------------------------------------------ 20-indicadores
    # KRI-01 da 52, en su zona de alerta (40): la acción está en el acta, salvo donde se siembra la falta.
    # KRI-02 da 99,6, justo fuera de su alerta (99,5, menor es peor). KRI-05 da 29, en alerta, con la acción en la tabla.
    if "alerta" in s:
        esp("kri_alert_without_action", "alerta:KRI-01")
    if "sin_reporte" in s:
        esp("kri_not_reported", "reporte:KRI-03")
    val = [t["valores"][1], ["KRI-01", PERIODO, 52], ["KRI-02", PERIODO, 99.6], ["KRI-05", PERIODO, 29], ["KRI-06", PERIODO, 7]]
    val += [[f"KRI-1{i}", PERIODO, {2: 19, 3: 4}[i]] for i in veces("alerta")]
    if "sin_reporte" not in s:
        val.insert(3, ["KRI-03", PERIODO, 6.5])
    if "sin_limite" not in s:
        val.append(["KRI-04", PERIODO, 64])
    _xlsx(val, docs / "20-indicadores" / t["valores"][0])
    _xlsx([t["acciones"][1], ["KRI-05", PERIODO, t["accion_tabla"], rs["R-02"][2]]], docs / "20-indicadores" / t["acciones"][0])

    # ------------------------------------------------------------ 30-eventos
    p, ti, ca = t["procesos"], t["tipos"], t["causas"]
    ev2 = "2026-08-02" if "repetido" in s else "2024-08-02"                 # dentro de la ventana de 12 meses, o fuera (control)
    if "repetido" in s:
        esp("loss_event_repeated", f"repetido:{_norm(p['canales'])}:{_norm(ti['fraude'])}")
    reg5 = "2026-08-20" if "tarde_evento" in s else "2026-07-31"            # 50 días, o exactamente 30 (control)
    if "tarde_evento" in s:
        esp("loss_event_registered_late", "tarde:EV-05")
    if "incompleto" in s:
        esp("loss_event_incomplete", "incompleto:EV-03")
    if "sin_riesgo" in s:
        esp("loss_event_risk_unmapped", "sin_riesgo:EV-04")
    d2 = dt.date.fromisoformat(ev2)
    ev = [t["eventos"][1],
          ["EV-01", "2026-03-10", "2026-03-12", "2026-03-20", p["canales"], ti["fraude"], ca["fraude"], 18_500_000, "R-03"],
          ["EV-02", ev2, (d2 + dt.timedelta(days=2)).isoformat(), (d2 + dt.timedelta(days=9)).isoformat(), p["canales"], ti["fraude"], ca["fraude"], 22_100_000, "R-03"],
          ["EV-03", "2026-09-14", "2026-09-14", "2026-09-30", p["tesoreria"], ti["liquidacion"], "" if "incompleto" in s else ca["liquidacion"], 4_300_000, "R-02"],
          ["EV-04", "2026-10-03", "2026-10-03", "2026-10-10", p["mercadeo"], ti["multa"], ca["multa"], 9_800_000, "R-09" if "sin_riesgo" in s else "R-05"],
          ["EV-05", "2026-07-01", "2026-07-01", reg5, p["tecnologia"], ti["caida"], ca["caida"], 31_000_000, "R-04"],
          ["EV-06", "2026-05-04", "2026-05-05", "2026-05-15", p["sucursales"], ti["fraude"], ca["fraude"], 6_200_000, "R-03"],   # el mismo tipo, en otro proceso
          ["EV-07", "2025-06-01", "2025-06-02", "2025-06-10", p["credito"], ti["desembolso"], ca["desembolso"], 1_200_000, "R-01"],  # fuera de la ventana
          ["EV-08", "2026-02-01", "2026-02-02", "2026-02-10", p["credito"], ti["desembolso"], ca["desembolso"], 900_000, "R-01"]]
    for i in veces("incompleto"):                     # la segunda vez sin monto; la tercera, sin proceso
        proc, tipo, causa = R["incompleto"][i]
        ev.append([f"EV-1{i}", "2026-09-02", "2026-09-03", "2026-09-10", proc, tipo, causa, "" if i == 2 else 2_700_000, {2: "R-03", 3: "R-01"}[i]])
        esp("loss_event_incomplete", f"incompleto:EV-1{i}")
    for i in veces("tarde_evento"):                   # 45 y 60 días después de descubrirse
        proc, tipo, causa = R["tarde_evento"][i]
        d, r = {2: ("2026-06-10", "2026-07-25"), 3: ("2026-04-02", "2026-06-01")}[i]
        ev.append([f"EV-2{i}", d, d, r, proc, tipo, causa, {2: 7_400_000, 3: 3_100_000}[i], {2: "R-03", 3: "R-04"}[i]])
        esp("loss_event_registered_late", f"tarde:EV-2{i}")
    for i in veces("repetido"):                       # dos eventos del mismo tipo en el mismo proceso, los dos en la ventana
        proc, tipo, causa = R["repetido"][i]
        for j, f in enumerate({2: ("2026-04-10", "2026-09-05"), 3: ("2026-01-15", "2026-08-20")}[i]):
            d = dt.date.fromisoformat(f)
            ev.append([f"EV-3{i}{j + 1}", f, f, (d + dt.timedelta(days=5)).isoformat(), proc, tipo, causa, {2: 2_300_000, 3: 5_600_000}[i] + j * 400_000,
                       {2: "R-03", 3: "R-02"}[i]])
        esp("loss_event_repeated", f"repetido:{_norm(proc)}:{_norm(tipo)}")
    for i in veces("sin_riesgo"):                     # un riesgo que no está en la matriz
        proc, tipo, causa, rie = R["sin_riesgo"][i]
        ev.append([f"EV-4{i}", "2026-08-12", "2026-08-14", "2026-08-21", proc, tipo, causa, {2: 12_000_000, 3: 8_500_000}[i], rie])
        esp("loss_event_risk_unmapped", f"sin_riesgo:EV-4{i}")
    _xlsx(ev, docs / "30-eventos" / t["eventos"][0])

    # ------------------------------------------------------------ 60-autoevaluacion (rcsa-record)
    if not pt:
        sa = RCSA.get(e["carpeta"], [])
        rcsa = [["riesgo", "control", "calificacion", "fecha"],
                ["R-01", "Doble validación del desembolso", "Efectivo", "2026-09-30"],
                ["R-02", "Conciliación de la liquidación", "Efectivo" if "efectivo_con_perdidas" in sa else "Requiere mejora", "2026-06-30"],
                ["R-03", "Monitoreo transaccional de canales", "Requiere mejora", "2026-06-30"],
                ["R-04", "Plan de capacidad de la plataforma", "Efectivo", "2026-07-15"],
                ["R-05", "Revisión jurídica de las piezas", "Requiere mejora", "2026-06-30"]]
        if "efectivo_con_perdidas" in sa:
            esp("rcsa_effective_despite_losses", "rcsa:r_02:conciliacion_de_la_liquidacion")
        if "sin_evaluar" in sa:
            rcsa = [x for x in rcsa if x[0] != "R-04"]
            esp("rcsa_risk_unassessed", "rcsa_sin:r_04")
        _xlsx(rcsa, docs / "60-autoevaluacion" / "rcsa.xlsx")

    # ------------------------------------------------------------ 40-actas
    acta = f"40-actas/{t['acta']}"
    con_accion = "alerta" not in s
    if pt:
        texto = (f"# Ata do comitê de riscos · outubro de 2026\n\n{e['nombre']}. Sessão de 2026-11-12.\n\n## Limites\n\n"
                 f"O comitê aprova o excesso do limite L-04, {m['L-04'].lower()}, até 2027-01-31, enquanto se reforça o monitoramento de transações.\n\n"
                 f"O comitê aprova o excesso do limite L-06, {t['l06'].lower()}, até 2027-02-28, enquanto se fecha o plano de recuperação.\n\n"
                 f"O comitê aprova o excesso do limite L-07, {t['l07'].lower()}, até 2027-03-31, enquanto se abre a conta no segundo correspondente.\n\n"
                 "O comitê toma conhecimento do plano de ação do limite L-03.\n\n## Indicadores-chave\n\n"
                 + ("O indicador KRI-01 está em alerta. O comitê aprova o bloqueio preventivo dos BIN comprometidos.\n\n" if con_accion else
                    "O indicador KRI-01 subiu no mês. Será revisado na próxima sessão.\n\n")
                 + f"O indicador KRI-06 está em alerta. O comitê aprova a {t['accion06'][0].lower() + t['accion06'][1:]}.\n")
    else:
        texto = (f"# Acta del comité de riesgos · octubre de 2026\n\n{e['nombre']}. Sesión del 2026-11-12.\n\n## Límites\n\n"
                 f"El comité aprueba el exceso del límite L-04, {m['L-04'].lower()}, hasta el 2027-01-31, mientras se refuerza el monitoreo transaccional.\n\n"
                 f"El comité aprueba el exceso del límite L-06, {t['l06'].lower()}, hasta el 2027-02-28, mientras se cierra el plan de recuperación.\n\n"
                 f"El comité aprueba el exceso del límite L-07, {t['l07'].lower()}, hasta el 2027-03-31, mientras se abre la cuenta en el segundo corresponsal.\n\n"
                 "El comité toma nota del plan de acción del límite L-03.\n\n## Indicadores clave\n\n"
                 + ("El indicador KRI-01 está en alerta. El comité aprueba el bloqueo preventivo de los BIN comprometidos.\n\n" if con_accion else
                    "El indicador KRI-01 subió en el mes. Se revisará en la próxima sesión.\n\n")
                 + f"El indicador KRI-06 está en alerta. El comité aprueba la {t['accion06'][0].lower() + t['accion06'][1:]}.\n")
    for a, b in t.get("sust", []):
        texto = texto.replace(a, b)
    _pdf(texto, docs / acta)

    con_modelos = modelos_material(e, docs, esp)

    def cfg(rol: str) -> dict:
        return {"version": "0.1", "role": rol, "entity": {"id": e["id"], "name": e["nombre"], "country": e["pais"], "currency": e["moneda"]},
                "paths": {"documents": f"riesgos/{nombre_carpeta}", "state": f"estado-riesgos/{nombre_carpeta}"}, "period": PERIODO, "publish_rostrum": True,
                "methodology": dict(METODO), "columns": {}, "report": {"language": "es"}, "execution": {"workers": 1},
                **({"models": {"validation_months": PLAZOS_MODELOS}} if con_modelos and rol == "apetito" else {})}

    accion = ("Bloqueio preventivo dos BIN comprometidos" if pt else "Bloqueo preventivo de los BIN comprometidos")
    clave = {"entidad": e["nombre"], "industria": e["industria"], "pais": e["pais"], "hoy": HOY.isoformat(), "periodo": PERIODO, "siembra": bool(s),
             "config": {"severo": cfg("apetito"), "casandra": cfg("eventos")},
             "extraccion": {
                 "apetito": {"statement": {"name": "Declaração de apetite por riscos" if pt else "Declaración de apetito por riesgo", "board_review": revisada,
                                           "source": decl},
                             "approvals": [{"limit": "L-04", "until": "2027-01-31", "source": acta},
                                           {"limit": "L-06", "until": "2027-02-28", "source": acta},
                                           {"limit": "L-07", "until": "2027-03-31", "source": acta}],
                             "reviewed": [f"00-marco/{t['politica']}"], "questions": []},
                 "eventos": {"actions": ([{"indicator": "KRI-01", "action": accion, "source": acta}] if con_accion else [])
                                        + [{"indicator": "KRI-06", "action": t["accion06"], "source": acta}],
                             "reviewed": [], "questions": []}},
             "esperado": sorted(esperado, key=lambda x: (x["signal"], x["key"]))}
    (raiz / "clave.json").write_text(json.dumps(clave, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return clave


def main() -> int:
    # Se borra solo lo que este archivo genera: los paquetes de la fase 3 (fase3-*) los trajo la organización y no se regeneran.
    if SALIDA.exists():
        for d in SALIDA.iterdir():
            if d.is_dir() and not d.name.startswith("fase3-"):
                shutil.rmtree(d)
    for e in ENTIDADES:
        c = construir(e)
        print(f"  {e['carpeta']:<15} {e['pais']}  {len(c['esperado']):>3} señales sembradas" + (" · control" if not c["siembra"] else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
