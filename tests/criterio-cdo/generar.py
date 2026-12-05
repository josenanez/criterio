#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""El material de prueba de la familia CDO: un banco en Colombia, una aseguradora en el Perú, una cadena
de retail en México y dos entidades de control.

    python3 tests/criterio-cdo/generar.py          escribe tests/criterio-cdo/material/

Cada entidad trae su carpeta de datos al 25 de noviembre de 2026: la política de datos, la de
conservación y el glosario de negocio en `00-referencia/`; la exportación del catálogo y el registro de
bases de datos personales en `10-catalogo/`; el informe de junta de octubre con sus cifras en
`20-informes/`; y el linaje, las cifras de la fuente, las reglas de calidad, sus resultados y los datos
críticos en `30-calidad/`. Ninguna trae un dato personal: el catálogo dice qué conjunto los tiene, y nada
más.

**La clave la escribe este archivo, no el motor.** Cada defecto se siembra a propósito y su señal esperada
queda escrita en `clave.json`, junto con lo que la agente tendría que extraer de los documentos escritos
—cada política con su fecha de revisión, cada plazo de conservación, cada término de los informes y cada
cifra con su corte— y la configuración que deja el setup. El motor no la ve; `evaluar.py` compara lo que
el motor levanta contra ella, y una señal de más cuenta igual que una de menos.

**Cuántas veces.** El banco trae cada defecto tres veces y la aseguradora y el retail, dos (`veces`), cada
repetición en su propia fila (`REP`). Así la familia pasa de 73 señales sembradas, la muestra que pide el piso
del 95 % sin fallas (decisión 0020).

**Las entidades de control no tienen ningún defecto**, y sí los casos que se parecen a uno: una política
que se revisa el mes que viene, un conjunto que conserva datos justo dentro de su plazo, un término del
informe escrito con otras mayúsculas que el del glosario, una cifra que difiere de su fuente dentro de la
tolerancia, una cifra de un mes anterior que el informe presenta con su propio corte, una regla que da
exactamente su umbral y una regla sin corrida sobre un dato que no es crítico. Todo es determinista: el
mismo material cada vez, byte a byte. Los nombres, las empresas y los documentos son inventados.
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
HOY, PERIODO = dt.date(2026, 11, 25), "2026-11"
TOLERANCIA = 0.5
TODAS = {"dueno", "clasificacion", "politica", "conservacion", "termino", "personales",
         "sin_fuente", "cifra", "corte", "linaje", "umbral", "corrida", "sin_regla"}

ENTIDADES = [
    {"carpeta": "banca-co", "industria": "banca", "pais": "CO", "id": "901555777", "nombre": "Banco Cordillera Sintético", "moneda": "COP",
     "siembra": set(TODAS), "veces": 3},
    {"carpeta": "seguros-pe", "industria": "seguros", "pais": "PE", "id": "20605557771", "nombre": "Aseguradora Pacífico Sintética", "moneda": "PEN",
     "siembra": set(TODAS), "veces": 2},
    {"carpeta": "retail-mx", "industria": "retail", "pais": "MX", "id": "RCM190305AB1", "nombre": "Retail Central Sintético", "moneda": "MXN",
     "siembra": set(TODAS), "veces": 2},
    {"carpeta": "control-co", "industria": "banca", "pais": "CO", "id": "901666888", "nombre": "Banco Control de Datos Sintético", "moneda": "COP",
     "siembra": set(), "veces": 1},
    {"carpeta": "control-mx", "industria": "retail", "pais": "MX", "id": "RCC200101CD2", "nombre": "Retail Control de Datos Sintético", "moneda": "MXN",
     "siembra": set(), "veces": 1},
    # Grupo C: Chile, con la banca.
    {"carpeta": "banca-cl", "industria": "banca", "pais": "CL", "id": "97123456-K", "nombre": "Banco Austral Sintético", "moneda": "CLP",
     "siembra": set(TODAS), "veces": 2},
    # Grupo D: Panamá, con la banca.
    {"carpeta": "banca-pa", "industria": "banca", "pais": "PA", "id": "155698765-2-2018", "nombre": "Banco Canal Sintético", "moneda": "USD",
     "siembra": set(TODAS), "veces": 2},
    # Grupo E: los países núcleo. Ecuador con las cooperativas.
    {"carpeta": "cooperativa-ec", "industria": "cooperativas", "pais": "EC", "id": "1790765432001", "nombre": "Cooperativa de Ahorro Tungurahua Sintética", "moneda": "USD",
     "siembra": set(TODAS), "veces": 2},
    # Grupo F: industrias nuevas. Panamá con la salud: un hospital, con sus pacientes, sus atenciones, su
    # facturación a las aseguradoras y sus glosas —el vocabulario de la salud (VOCABULARIO)—, con lo mismo sembrado.
    {"carpeta": "salud-pa", "industria": "salud", "pais": "PA", "id": "155712345-2-2020", "nombre": "Hospital del Istmo Sintético", "moneda": "USD",
     "siembra": set(TODAS), "veces": 2, "vocabulario": "salud"},
    # Panamá con el sector público: una autoridad de trámites, con sus ciudadanos, sus trámites y sus tasas.
    {"carpeta": "publica-pa", "industria": "publica", "pais": "PA", "id": "155799876-2-2022", "nombre": "Autoridad de Trámites del Istmo Sintética", "moneda": "USD",
     "siembra": set(TODAS), "veces": 2, "vocabulario": "publica"},
    # El petróleo y el gas: Colombia, una operadora con sus compradores de crudo, su producción y sus pozos.
    {"carpeta": "oil-gas-co", "industria": "oil-gas", "pais": "CO", "id": "900555377", "nombre": "Petrolera del Magdalena Medio Sintética", "moneda": "COP",
     "siembra": set(TODAS), "veces": 2, "vocabulario": "oil-gas"},
    # Fase 2: Chile con las telecomunicaciones: un operador, con sus suscriptores, sus líneas y sus consumos.
    {"carpeta": "telecomunicaciones-cl", "industria": "telecomunicaciones", "pais": "CL", "id": "76654321-7", "nombre": "Telecomunicaciones del Biobío Sintéticas", "moneda": "CLP",
     "siembra": set(TODAS), "veces": 2, "vocabulario": "telecomunicaciones"},
    # Fase 3: Brasil, con la banca. Todo en portugués, como lo exportan Collibra e Informatica: el registro de las operaciones
    # de tratamiento (ROPA, LGPD art. 37) hace de registro de bases, y las reglas de calidad traen su resultado en la misma
    # tabla, con el corte en la cabecera. Siembra además las operaciones sin base legal y sin plazo.
    # G5, las industrias delgadas: la construcción y los servicios en Colombia, la logística en Panamá.
    {"carpeta": "construccion-co", "industria": "construccion", "pais": "CO", "id": "901888567", "nombre": "Constructora de la Sabana Sintética", "moneda": "COP",
     "siembra": set(TODAS), "veces": 2, "vocabulario": "construccion"},
    {"carpeta": "servicios-co", "industria": "servicios", "pais": "CO", "id": "901888789", "nombre": "Consultores del Eje Cafetero Sintéticos", "moneda": "COP",
     "siembra": set(TODAS), "veces": 2, "vocabulario": "servicios"},
    {"carpeta": "logistica-pa", "industria": "logistica", "pais": "PA", "id": "155790123-2-2018", "nombre": "Operador Logístico de Colón Sintético", "moneda": "USD",
     "siembra": set(TODAS), "veces": 2, "vocabulario": "logistica"},
    {"carpeta": "banca-br", "industria": "banca", "pais": "BR", "id": "12345678000190", "nombre": "Banco Paulista Sintético", "moneda": "BRL",
     "siembra": set(TODAS) | {"base", "plazo_trat"}, "veces": 2, "vocabulario": "pt", "formato": "br"},
]

# El vocabulario de una industria: lo que en la banca es un cliente, un movimiento o una cartera vencida, en la
# salud es un paciente, una atención o una glosa. Se aplica a todo lo que se escribe —tablas, documentos y la
# clave—, también a las claves de las señales, así que lo sembrado es lo mismo con otras palabras.
VOCABULARIO = {
    "salud": [
        ("Saldo de los créditos con más de 30 días de mora", "Valor facturado a las aseguradoras objetado y sin resolver"),
        ("Clientes con al menos una transacción en los últimos 90 días", "Pacientes con al menos una atención en los últimos 90 días"),
        ("Ventas menos devoluciones y descuentos", "Facturación a aseguradoras y particulares menos notas crédito"),
        ("Cartera vencida", "Glosas pendientes"), ("Clientes activos", "Pacientes atendidos"), ("Ventas netas", "Facturación neta"),
        ("Costo de adquisición", "Costo por paciente"), ("Tasa de retención", "Tasa de reingreso"), ("Depósitos", "Recaudo"),
        ("Colocaciones", "Cuentas por cobrar a aseguradoras"), ("Índice de rotación", "Índice de rotación de camas"),
        ("Campañas de mercadeo", "Campañas de vacunación"), ("Beneficiarios", "Acompañantes"), ("Movimientos", "Atenciones"),
        ("Cliente.documento", "Paciente.documento"), ("Movimiento.valor", "Atención.valor"), ("Crédito.fecha_desembolso", "Atención.fecha_egreso"),
        ("Cliente.correo", "Paciente.correo"), ("Movimiento.fecha", "Atención.fecha"), ("Cuenta.saldo", "Factura.saldo"),
        ("Crédito.tasa", "Factura.valor_glosado"), ("Cliente.ingresos", "Paciente.diagnóstico"), ("Garantía.valor", "Autorización.número"),
        ("Crédito.calificación", "Paciente.alergias"),
        ("Gerencia comercial", "Gerencia de atención al usuario"), ("Gerencia de operaciones", "Gerencia de servicios clínicos"),
        ("Clientes", "Pacientes"), ("Comercial", "Atención al usuario"), ("Operaciones", "Facturación"), ("Crédito", "Servicios clínicos"),
        ("Riesgo", "Calidad"), ("CRM", "Agenda"), ("Core", "Historia clínica"),
    ],
}
VOCABULARIO["publica"] = [
    ("Saldo de los créditos con más de 30 días de mora", "Tasas liquidadas y no pagadas con más de 30 días"),
    ("Clientes con al menos una transacción en los últimos 90 días", "Ciudadanos con al menos un trámite en los últimos 90 días"),
    ("Ventas menos devoluciones y descuentos", "Tasas y derechos recaudados menos devoluciones"),
    ("Utilidad operacional sobre ingresos", "Ingresos menos gastos de funcionamiento"),
    ("Cartera vencida", "Tasas por cobrar vencidas"), ("Clientes activos", "Ciudadanos atendidos"), ("Ventas netas", "Ingresos por tasas y derechos"),
    ("Margen operacional", "Superávit operacional"), ("Gastos operacionales", "Gastos de funcionamiento"),
    ("Costo de adquisición", "Costo por trámite"), ("Tasa de retención", "Tasa de trámites en línea"), ("Depósitos", "Recaudo"),
    ("Colocaciones", "Transferencias recibidas"), ("Índice de rotación", "Índice de rotación de personal"),
    ("Participación de mercado", "Cobertura de servicios"),
    ("Campañas de mercadeo", "Campañas de información ciudadana"), ("Movimientos", "Trámites"),
    ("Cliente.documento", "Ciudadano.cédula"), ("Movimiento.valor", "Trámite.valor_tasa"), ("Crédito.fecha_desembolso", "Trámite.fecha_resolución"),
    ("Cliente.correo", "Ciudadano.correo"), ("Movimiento.fecha", "Trámite.fecha"), ("Cuenta.saldo", "Recaudo.saldo"),
    ("Crédito.tasa", "Tasa.tarifa"), ("Cliente.ingresos", "Ciudadano.dirección"), ("Garantía.valor", "Expediente.folios"),
    ("Crédito.calificación", "Trámite.estado"),
    ("Gerencia comercial", "Dirección de atención ciudadana"), ("Gerencia de operaciones", "Dirección de trámites"),
    ("Clientes", "Ciudadanos"), ("Comercial", "Atención ciudadana"), ("Operaciones", "Trámites"), ("Crédito", "Recaudo"),
    ("Riesgo", "Control interno"), ("CRM", "Ventanilla única"), ("Core", "Sistema de trámites"),
]
VOCABULARIO["telecomunicaciones"] = [
    ("Saldo de los créditos con más de 30 días de mora", "Facturas de suscriptores con más de 30 días de mora"),
    ("Clientes con al menos una transacción en los últimos 90 días", "Líneas con al menos una recarga o un pago en los últimos 90 días"),
    ("Ventas menos devoluciones y descuentos", "Ingresos por servicios menos ajustes y descuentos"),
    ("Clientes activos", "Líneas activas"), ("Ventas netas", "Ingresos por servicios"), ("Depósitos", "Recargas"),
    ("Colocaciones", "Equipos financiados"), ("Índice de rotación", "Índice de abandono de suscriptores"),
    ("Beneficiarios", "Líneas adicionales"), ("Movimientos", "Consumos"),
    ("Cliente.documento", "Suscriptor.documento"), ("Movimiento.valor", "Consumo.valor"), ("Crédito.fecha_desembolso", "Línea.fecha_activación"),
    ("Cliente.correo", "Suscriptor.correo"), ("Movimiento.fecha", "Consumo.fecha"), ("Cuenta.saldo", "Factura.saldo"),
    ("Crédito.tasa", "Plan.tarifa"), ("Cliente.ingresos", "Suscriptor.dirección"), ("Garantía.valor", "Equipo.IMEI"),
    ("Crédito.calificación", "Suscriptor.segmento"),
    ("Gerencia de operaciones", "Gerencia de red"), ("Clientes", "Suscriptores"), ("Operaciones", "Red"), ("Crédito", "Facturación"),
    ("Riesgo", "Fraude"), ("Core", "Sistema de facturación"),
]
VOCABULARIO["oil-gas"] = [
    ("Saldo de los créditos con más de 30 días de mora", "Facturas de venta de crudo con más de 30 días de mora"),
    ("Clientes con al menos una transacción en los últimos 90 días", "Compradores con al menos un despacho en los últimos 90 días"),
    ("Ventas menos devoluciones y descuentos", "Ventas de crudo y gas menos ajustes de calidad"),
    ("Cartera vencida", "Cartera vencida de compradores"), ("Clientes activos", "Compradores activos"), ("Ventas netas", "Ventas de crudo y gas"),
    ("Costo de adquisición", "Costo de levantamiento por barril"), ("Tasa de retención", "Tasa de declinación de los pozos"), ("Depósitos", "Regalías pagadas"),
    ("Colocaciones", "Inversión en perforación"), ("Índice de rotación", "Índice de producción diferida"),
    ("Campañas de mercadeo", "Campañas de perforación"), ("Beneficiarios", "Comunidades del área de influencia"), ("Movimientos", "Despachos"),
    ("Cliente.documento", "Comprador.documento"), ("Movimiento.valor", "Despacho.valor"), ("Crédito.fecha_desembolso", "Pozo.fecha_inicio_producción"),
    ("Cliente.correo", "Comprador.correo"), ("Movimiento.fecha", "Despacho.fecha"), ("Cuenta.saldo", "Factura.saldo"),
    ("Crédito.tasa", "Crudo.grado_API"), ("Cliente.ingresos", "Comprador.cupo"), ("Garantía.valor", "Pozo.producción_diaria"),
    ("Crédito.calificación", "Pozo.estado"),
    ("Gerencia comercial", "Gerencia de comercialización de crudo"), ("Gerencia de operaciones", "Gerencia de producción"),
    ("Clientes", "Compradores"), ("Comercial", "Comercialización"), ("Operaciones", "Producción"), ("Crédito", "Yacimientos"),
    ("Riesgo", "HSE"), ("Core", "Sistema de producción"),
]
VOCABULARIO["construccion"] = [
    ("Saldo de los créditos con más de 30 días de mora", "Cuotas de compradores de vivienda con más de 30 días de mora"),
    ("Clientes con al menos una transacción en los últimos 90 días", "Compradores con al menos un pago de cuota en los últimos 90 días"),
    ("Ventas menos devoluciones y descuentos", "Ventas de unidades escrituradas menos desistimientos"),
    ("Utilidad operacional sobre ingresos", "Utilidad de las obras sobre ingresos"),
    ("Cartera vencida", "Cuotas vencidas"), ("Clientes activos", "Compradores activos"), ("Ventas netas", "Ventas escrituradas"),
    ("Margen operacional", "Margen de obra"), ("Gastos operacionales", "Gastos de administración de obra"),
    ("Costo de adquisición", "Costo por unidad vendida"), ("Tasa de retención", "Tasa de desistimiento"), ("Depósitos", "Recaudo de cuotas iniciales"),
    ("Colocaciones", "Avance de obra facturado"), ("Índice de rotación", "Índice de rotación del inventario de unidades"),
    ("Campañas de mercadeo", "Campañas de sala de ventas"), ("Beneficiarios", "Cesionarios"), ("Movimientos", "Pagos de cuotas"),
    ("Cliente.documento", "Comprador.documento"), ("Movimiento.valor", "Pago.valor"), ("Crédito.fecha_desembolso", "Unidad.fecha_escritura"),
    ("Cliente.correo", "Comprador.correo"), ("Movimiento.fecha", "Pago.fecha"), ("Cuenta.saldo", "Encargo.saldo"),
    ("Crédito.tasa", "Contrato.valor_unidad"), ("Cliente.ingresos", "Comprador.dirección"), ("Garantía.valor", "Póliza.valor"),
    ("Crédito.calificación", "Obra.avance"),
    ("Gerencia comercial", "Gerencia de ventas"), ("Gerencia de operaciones", "Gerencia de obras"),
    ("Clientes", "Compradores"), ("Comercial", "Ventas"), ("Operaciones", "Obras"), ("Crédito", "Proyectos"),
    ("Riesgo", "Control de obra"), ("CRM", "Sala de ventas"), ("Core", "Sistema de obras"),
]
VOCABULARIO["servicios"] = [
    ("Saldo de los créditos con más de 30 días de mora", "Facturas de clientes con más de 30 días de mora"),
    ("Clientes con al menos una transacción en los últimos 90 días", "Clientes con al menos un proyecto facturado en los últimos 90 días"),
    ("Ventas menos devoluciones y descuentos", "Honorarios facturados menos notas crédito"),
    ("Utilidad operacional sobre ingresos", "Utilidad de los proyectos sobre honorarios"),
    ("Cartera vencida", "Cartera vencida de clientes"), ("Clientes activos", "Clientes con proyectos"), ("Ventas netas", "Honorarios netos"),
    ("Margen operacional", "Margen de proyectos"), ("Gastos operacionales", "Gastos de la firma"),
    ("Costo de adquisición", "Costo por propuesta ganada"), ("Tasa de retención", "Tasa de renovación de contratos"), ("Depósitos", "Anticipos"),
    ("Colocaciones", "Horas facturables"), ("Índice de rotación", "Índice de rotación de consultores"),
    ("Campañas de mercadeo", "Campañas de propuestas"), ("Beneficiarios", "Contactos de los clientes"), ("Movimientos", "Registros de horas"),
    ("Cliente.documento", "Cliente.NIT"), ("Movimiento.valor", "Hora.valor"), ("Crédito.fecha_desembolso", "Proyecto.fecha_inicio"),
    ("Cliente.correo", "Cliente.correo"), ("Movimiento.fecha", "Hora.fecha"), ("Cuenta.saldo", "Factura.saldo"),
    ("Crédito.tasa", "Proyecto.tarifa"), ("Cliente.ingresos", "Contacto.teléfono"), ("Garantía.valor", "Contrato.valor"),
    ("Crédito.calificación", "Proyecto.estado"),
    ("Gerencia comercial", "Dirección de negocios"), ("Gerencia de operaciones", "Dirección de proyectos"),
    ("Clientes", "Clientes"), ("Comercial", "Negocios"), ("Operaciones", "Proyectos"), ("Crédito", "Facturación"),
    ("Riesgo", "Calidad"), ("CRM", "CRM de propuestas"), ("Core", "Sistema de proyectos"),
]
VOCABULARIO["logistica"] = [
    ("Saldo de los créditos con más de 30 días de mora", "Facturas de clientes de carga con más de 30 días de mora"),
    ("Clientes con al menos una transacción en los últimos 90 días", "Clientes con al menos un envío en los últimos 90 días"),
    ("Ventas menos devoluciones y descuentos", "Fletes facturados menos notas crédito"),
    ("Utilidad operacional sobre ingresos", "Utilidad operacional sobre fletes"),
    ("Cartera vencida", "Fletes por cobrar vencidos"), ("Clientes activos", "Clientes con envíos"), ("Ventas netas", "Fletes netos"),
    ("Margen operacional", "Margen operacional"), ("Gastos operacionales", "Gastos de operación de la flota"),
    ("Costo de adquisición", "Costo por envío"), ("Tasa de retención", "Tasa de entregas a tiempo"), ("Depósitos", "Recaudo contra entrega"),
    ("Colocaciones", "Contenedores movilizados"), ("Índice de rotación", "Índice de rotación del inventario en bodega"),
    ("Campañas de mercadeo", "Campañas comerciales"), ("Beneficiarios", "Destinatarios"), ("Movimientos", "Envíos"),
    ("Cliente.documento", "Remitente.documento"), ("Movimiento.valor", "Envío.valor_flete"), ("Crédito.fecha_desembolso", "Envío.fecha_entrega"),
    ("Cliente.correo", "Remitente.correo"), ("Movimiento.fecha", "Envío.fecha"), ("Cuenta.saldo", "Factura.saldo"),
    ("Crédito.tasa", "Tarifa.valor_kilo"), ("Cliente.ingresos", "Destinatario.dirección"), ("Garantía.valor", "Póliza.valor"),
    ("Crédito.calificación", "Envío.estado"),
    ("Gerencia comercial", "Gerencia comercial de carga"), ("Gerencia de operaciones", "Gerencia de operaciones logísticas"),
    ("Operaciones", "Bodegas"), ("Crédito", "Transporte"),
    ("Riesgo", "Seguridad de la carga"), ("CRM", "Portal de clientes"), ("Core", "Sistema de gestión de transporte"),
]
# Brasil: los términos, los conjuntos, los datos y los dueños en portugués; lo demás lo escribe el formato «br» de construir().
VOCABULARIO["pt"] = [
    ("Saldo de los créditos con más de 30 días de mora", "Saldo das operações de crédito com mais de 30 dias de atraso"),
    ("Clientes con al menos una transacción en los últimos 90 días", "Clientes com pelo menos uma transação nos últimos 90 dias"),
    ("Ventas menos devoluciones y descuentos", "Receita menos devoluções e descontos"),
    ("Utilidad operacional sobre ingresos", "Lucro operacional sobre receitas"),
    ("Indicador de gestión del informe", "Indicador de gestão do informe"), ("Saldo al cierre del mes", "Saldo no fechamento do mês"),
    ("Política de calidad de datos", "Política de qualidade de dados"), ("Política de conservación", "Política de conservação"),
    ("Política de datos", "Política de dados"),
    ("Cartera vencida", "Carteira vencida"), ("Clientes activos", "Clientes ativos"), ("Ventas netas", "Receita líquida"),
    ("Margen operacional", "Margem operacional"), ("Costo de adquisición", "Custo de aquisição"), ("Tasa de retención", "Taxa de retenção"),
    ("Índice de satisfacción", "Índice de satisfação"), ("Participación de mercado", "Participação de mercado"),
    ("Gastos operacionales", "Despesas operacionais"), ("Colocaciones", "Operações de crédito"), ("Provisiones", "Provisões"),
    ("Índice de rotación", "Índice de rotatividade"),
    ("Pagos a proveedores", "Pagamentos a fornecedores"), ("Campañas de mercadeo", "Campanhas de marketing"),
    ("Contratos con proveedores", "Contratos com fornecedores"), ("Inventario de activos", "Inventário de ativos"),
    ("Visitantes de las sedes", "Visitantes das agências"), ("Candidatos a prácticas", "Candidatos a estágio"),
    ("Proveedores históricos", "Fornecedores históricos"), ("Indicadores de gestión", "Indicadores de gestão"), ("Beneficiarios", "Beneficiários"),
    ("Cliente.documento", "Cliente.CPF"), ("Movimiento.valor", "Movimentação.valor"), ("Crédito.fecha_desembolso", "Crédito.data_liberação"),
    ("Proveedor.correo", "Fornecedor.email"), ("Cliente.correo", "Cliente.email"), ("Movimiento.fecha", "Movimentação.data"),
    ("Cuenta.saldo", "Conta.saldo"), ("Crédito.tasa", "Crédito.taxa"), ("Cliente.ingresos", "Cliente.renda"), ("Garantía.valor", "Garantia.valor"),
    ("Crédito.calificación", "Crédito.rating"),
    ("Gerencia comercial", "Diretoria comercial"), ("Gerencia de operaciones", "Diretoria de operações"), ("Gestión humana", "Gestão de pessoas"),
    ("Planeación", "Planejamento"), ("Finanzas", "Finanças"), ("Operaciones", "Operações"), ("Riesgo", "Risco"),
    ("Movimientos", "Movimentações"), ("Proveedores", "Fornecedores"), ("Transaccional", "Transacional"), ("Restringida", "Restrita"),
    ("Bodega", "Data warehouse"), ("Archivo", "Arquivo"),
]
SUST: list[tuple[str, str]] = []


def _t(x):
    if not isinstance(x, str):
        return x
    for a, b in SUST:
        x = x.replace(a, b)
    return x

# Las repeticiones de cada defecto: la segunda vez (2) y la tercera (3), cada una en su propia fila.
REP = {
    "dueno": {2: ("DS-12", "Pagos a proveedores", "Transaccional"), 3: ("DS-13", "Campañas de mercadeo", "Transaccional")},
    "clasificacion": {2: ("DS-22", "Contratos con proveedores", "Proveedores"), 3: ("DS-23", "Inventario de activos", "Transaccional")},
    "personales": {2: ("DS-32", "Beneficiarios", "Clientes"), 3: ("DS-33", "Visitantes de las sedes", "Clientes")},
    "conservacion": {2: ("DS-42", "Candidatos a prácticas", "Candidatos", "2022-01-01"), 3: ("DS-43", "Proveedores históricos", "Proveedores", "2019-01-01")},
    "termino": {2: ("Costo de adquisición", 185_000), 3: ("Tasa de retención", 87.5)},
    "sin_fuente": {2: ("Índice de satisfacción", 8.1), 3: ("Participación de mercado", 12.5)},
    "cifra": {2: ("Depósitos", 5_000_000_000, 5_100_000_000), 3: ("Gastos operacionales", 2_000_000_000, 2_060_000_000)},
    "corte": {2: ("Colocaciones", 7_800_000_000, 7_600_000_000), 3: ("Provisiones", 640_000_000, 610_000_000)},
    "linaje": {2: "Ventas netas", 3: "Margen operacional"},
    "umbral": {2: ("RQ-12", "Cliente.correo", 95, 91.0), 3: ("RQ-13", "Movimiento.fecha", 99, 97.5)},
    "corrida": {2: ("RQ-22", "Cuenta.saldo", 99), 3: ("RQ-23", "Crédito.tasa", 98)},
    "sin_regla": {2: "Cliente.ingresos", 3: "Garantía.valor"},
    "politica": {2: ("Política de conservación", "politica_de_conservacion"), 3: ("Política de calidad de datos", "politica_de_calidad_de_datos")},
}


def _pdf(md: str, ruta: Path) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    FMT.a_pdf(_t(md), ruta)


def _xlsx(filas: list[list], ruta: Path) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    FMT.a_xlsx_tipado([[_t(c) for c in f] for f in filas], ruta)


def _norm(s: str) -> str:
    import unicodedata
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    return "_".join(x for x in __import__("re").split(r"[^a-z0-9]+", s) if x)


def _pesos(x: float) -> str:
    return f"{x:,.0f}".replace(",", ".")


# Los reportes a los supervisores (regulatory-report-record): el calendario y las cifras reportadas.
REPORTES = {"banca-co": ["reporte_tarde", "cifra_distinta"], "seguros-pe": ["reporte_vencido"], "banca-cl": ["por_vencer"],
            "banca-pa": ["cifra_distinta"], "cooperativa-ec": ["reporte_tarde", "por_vencer"], "salud-pa": ["reporte_vencido"],
            "oil-gas-co": ["cifra_distinta"], "telecomunicaciones-cl": ["reporte_tarde"]}


# El registro de usos de IA (ai-use-register).
USOS_IA = {"banca-co": ["sin_base", "sin_dueno"], "retail-mx": ["sin_impacto"], "seguros-pe": ["sin_base"], "salud-pa": ["sin_impacto", "sin_dueno"],
           "servicios-co": ["sin_dueno"], "banca-cl": ["sin_base", "sin_impacto"]}


def usos_ia_material(e: dict, docs: Path, esp) -> None:
    if e["pais"] == "BR":
        return
    s = USOS_IA.get(e["carpeta"], [])
    filas = [["uso", "sistema", "datos", "datos_personales", "base_legal", "evaluacion_impacto", "dueno"],
             ["Asistente de servicio al cliente", "Modelo de lenguaje (LLM) de un proveedor", "consultas y datos de contacto", "sí",
              "Autorización del titular", "2026-05-10", "Canales digitales"],
             ["Resumen de actas de comité", "Modelo de lenguaje (LLM) interno", "actas", "no", "", "", "Secretaría general"],
             ["Clasificación de solicitudes", "Modelo propio", "solicitudes de clientes", "sí", "Ejecución del contrato", "2026-04-02", "Operaciones"]]
    if "sin_base" in s:
        filas[3][4] = ""
        esp("ai_use_personal_data_without_basis", "ia_base:clasificacion_de_solicitudes")
    if "sin_impacto" in s:
        filas[1][5] = ""
        esp("ai_use_without_impact_assessment", "ia_impacto:asistente_de_servicio_al_cliente")
    if "sin_dueno" in s:
        filas[2][6] = ""
        esp("ai_use_without_owner", "ia_dueno:resumen_de_actas_de_comite")
    _xlsx(filas, docs / "50-ia" / "registro_usos_ia.xlsx")


def reportes_material(e: dict, docs: Path, esp) -> None:
    if e["pais"] == "BR":
        return
    s = REPORTES.get(e["carpeta"], [])
    cal = [["reporte", "supervisor", "fecha_limite", "transmitido", "responsable"],
           ["Estados financieros mensuales", "Supervisor financiero", "2026-11-15", "2026-11-14", "Contraloría"],
           ["Encaje y liquidez", "Banco central", "2026-11-20", "2026-11-19", "Tesorería"],
           ["Riesgo de crédito trimestral", "Supervisor financiero", "2026-12-28", "", "Riesgos"]]
    cif = [["reporte", "rubro", "valor_reportado", "valor_contable"],
           ["Estados financieros mensuales", "Cartera bruta", 1250000, 1250000], ["Estados financieros mensuales", "Depósitos del público", 980000, 980000],
           ["Encaje y liquidez", "Activos líquidos", 310000, 310000]]
    if "reporte_tarde" in s:
        cal[1][3] = "2026-11-18"
        esp("regulatory_report_late", "reporte:estados_financieros_mensuales:2026-11-15")
    if "reporte_vencido" in s:
        cal[2][3] = ""
        esp("regulatory_report_late", "reporte:encaje_y_liquidez:2026-11-20")
    if "por_vencer" in s:
        cal.append(["Operaciones en efectivo", "Unidad de análisis financiero", "2026-12-02", "", "Cumplimiento"])
        esp("regulatory_report_due", "reporte:operaciones_en_efectivo:2026-12-02")
    if "cifra_distinta" in s:
        cif[2][2] = 965000
        esp("regulatory_figure_differs", "cifra:estados_financieros_mensuales:depositos_del_publico")
    for nombre, filas in (("calendario.csv", cal), ("cifras.csv", cif)):
        ruta = docs / "40-reportes" / nombre
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text("\n".join(";".join(str(c) for c in f) for f in filas) + "\n", encoding="utf-8")


def construir(e: dict) -> dict:
    """La carpeta de una entidad y su clave."""
    s = e["siembra"]
    SUST[:] = sorted(VOCABULARIO.get(e.get("vocabulario"), []), key=lambda p: -len(p[0]))

    def veces(tipo: str) -> list[int]:
        """Las repeticiones de un defecto sembrado, cada una en su propia fila."""
        return list(range(2, e["veces"] + 1)) if tipo in s else []

    raiz = SALIDA / e["carpeta"]
    nombre_carpeta = f"{e['id'].lower()}-{_norm(e['nombre']).replace('_', '-')}"
    docs = raiz / "datos" / nombre_carpeta
    esperado = []

    def esp(signal: str, key: str) -> None:
        esperado.append({"signal": signal, "key": key})

    # ------------------------------------------------------------ 00-referencia
    revision_datos = "2025-06-30" if "politica" in s else "2026-12-15"   # vencida o el mes que viene (control)
    if "politica" in s:
        esp("policy_review_overdue", "politica:politica_de_datos")
    br = e.get("formato") == "br"
    if br:
        _pdf(f"# Política de dados · {e['nombre']}\n\nAprovada pelo conselho de administração em 2024-06-30.\n\nPróxima revisão: {revision_datos}.\n\n"
             "Cada conjunto do catálogo tem um responsável de negócio (data owner) e uma classificação de confidencialidade: pública, interna, confidencial ou restrita.\n\n"
             f"Um número de um informe da diretoria não pode diferir da sua fonte em mais de {TOLERANCIA:g} % na mesma data de corte.\n",
             docs / "00-referencia" / "politica_de_datos.pdf")
    else:
        _pdf(f"# Política de datos · {e['nombre']}\n\nAprobada por la junta directiva el 2024-06-30.\n\nPróxima revisión: {revision_datos}.\n\n"
             "Cada conjunto del catálogo tiene un dueño de negocio y una clasificación de confidencialidad: pública, interna, confidencial o restringida.\n\n"
             f"Una cifra de un informe de dirección no puede diferir de su fuente en más del {TOLERANCIA:g} % al mismo corte.\n",
             docs / "00-referencia" / "politica_de_datos.pdf")
    revision_cons = "2026-03-01" if 2 in veces("politica") else "2027-09-01"
    for i in veces("politica"):
        esp("policy_review_overdue", f"politica:{REP['politica'][i][1]}")
    if br:
        _pdf(f"# Política de conservação · {e['nombre']}\n\nAprovada pelo conselho de administração em 2025-09-01.\n\nPróxima revisão: {revision_cons}.\n\n"
             "## Prazos de conservação, contados desde o registro\n\n- Clientes: 120 meses.\n- Transacional: 120 meses.\n- Candidatos: 24 meses.\n- Fornecedores: 60 meses.\n\n"
             "Cada operação de tratamento de dados pessoais consta do registro de operações (LGPD, art. 37) com a sua base legal (arts. 7º e 11) e o seu prazo de conservação.\n",
             docs / "00-referencia" / "politica_de_conservacion.pdf")
    else:
        _pdf(f"# Política de conservación · {e['nombre']}\n\nAprobada por la junta directiva el 2025-09-01.\n\nPróxima revisión: {revision_cons}.\n\n"
             "## Plazos de conservación\n\n- Clientes: 120 meses.\n- Transaccional: 120 meses.\n- Candidatos: 24 meses.\n- Proveedores: 60 meses.\n",
             docs / "00-referencia" / "politica_de_conservacion.pdf")
    if 3 in veces("politica"):
        _pdf(f"# Política de calidad de datos · {e['nombre']}\n\nAprobada por la junta directiva el 2023-05-15.\n\nPróxima revisión: 2025-05-15.\n\n"
             "Cada dato crítico tiene al menos una regla de calidad, con su umbral, que corre cada mes.\n",
             docs / "00-referencia" / "politica_de_calidad_de_datos.pdf")
    # Las cifras que se agregan al informe con las repeticiones: las que el glosario sí define.
    glosario_extra = ([[REP["sin_fuente"][i][0], "Indicador de gestión del informe", "Planeación"] for i in veces("sin_fuente")]
                      + [[REP["cifra"][i][0], "Saldo al cierre del mes", "Finanzas"] for i in veces("cifra")]
                      + [[REP["corte"][i][0], "Saldo al cierre del mes", "Finanzas"] for i in veces("corte")])
    _xlsx([["Termo de Negócio", "Definição Oficial", "Data Owner"] if br else ["Término", "Definición", "Dueño"],
           ["Cartera vencida", "Saldo de los créditos con más de 30 días de mora", "Riesgo"],
           ["Clientes activos", "Clientes con al menos una transacción en los últimos 90 días", "Comercial"],
           ["Ventas netas", "Ventas menos devoluciones y descuentos", "Finanzas"]] +
          ([] if "termino" in s else [["Margen operacional", "Utilidad operacional sobre ingresos", "Finanzas"]]) + glosario_extra,
          docs / "00-referencia" / ("glossario-negocio.xlsx" if br else "glosario.xlsx"))
    politicas = [{"name": "Política de datos", "approved": "2024-06-30", "next_review": revision_datos, "source": "00-referencia/politica_de_datos.pdf"},
                 {"name": "Política de conservación", "approved": "2025-09-01", "next_review": revision_cons, "source": "00-referencia/politica_de_conservacion.pdf"}]
    if 3 in veces("politica"):
        politicas.append({"name": "Política de calidad de datos", "approved": "2023-05-15", "next_review": "2025-05-15",
                          "source": "00-referencia/politica_de_calidad_de_datos.pdf"})
    plazos = [{"type": t, "months": n, "source": "00-referencia/politica_de_conservacion.pdf"}
              for t, n in (("Clientes", 120), ("Transaccional", 120), ("Candidatos", 24), ("Proveedores", 60))]

    # ------------------------------------------------------------ 10-catalogo
    # Candidatos: 24 meses. Sembrado: desde 2023-06-01 (más de 24); control: desde 2025-01-01 (justo dentro).
    cand = "2023-06-01" if "conservacion" in s else "2025-01-01"
    if "conservacion" in s:
        esp("retention_exceeded", "conservacion:DS-04")
    cat = [["ID Conjunto", "Nome", "Data Owner", "Classificação", "Tipo de Dado", "Contém Dados Pessoais", "Data Registro Mais Antigo", "Sistema Origem"] if br else
           ["Conjunto", "Nombre", "Dueño", "Clasificación", "Tipo", "Datos personales", "Dato más antiguo", "Sistema"],
           ["DS-01", "Clientes", "Gerencia comercial", "Confidencial", "Clientes", "Sí", "2018-03-01", "CRM"],
           ["DS-02", "Movimientos", "" if "dueno" in s else "Gerencia de operaciones", "Restringida", "Transaccional", "No", "2017-01-01", "Core"],
           ["DS-03", "Proveedores", "Compras", "" if "clasificacion" in s else "Interna", "Proveedores", "Sí", "2023-01-01", "ERP"],
           ["DS-04", "Candidatos", "Gestión humana", "Confidencial", "Candidatos", "Sí", cand, "ATS"],
           ["DS-05", "Indicadores de gestión", "Planeación", "Interna", "Transaccional", "No", "2020-01-01", "Bodega"]]
    for i in veces("dueno"):
        cid, nom, tipo = REP["dueno"][i]
        cat.append([cid, nom, "", "Interna", tipo, "No", "2024-01-01", "ERP"])
        esp("dataset_without_owner", f"dueno:{cid}")
    for i in veces("clasificacion"):
        cid, nom, tipo = REP["clasificacion"][i]
        cat.append([cid, nom, "Compras", "", tipo, "No", "2024-01-01", "ERP"])
        esp("dataset_without_classification", f"clasificacion:{cid}")
    for i in veces("personales"):
        cid, nom, tipo = REP["personales"][i]
        cat.append([cid, nom, "Gerencia comercial", "Confidencial", tipo, "Sí", "2022-01-01", "CRM"])
        esp("personal_data_unregistered", f"personales:{cid}")
    for i in veces("conservacion"):
        cid, nom, tipo, antiguo = REP["conservacion"][i]
        cat.append([cid, nom, "Gestión humana" if tipo == "Candidatos" else "Compras", "Interna", tipo, "No", antiguo, "Archivo"])
        esp("retention_exceeded", f"conservacion:{cid}")
    if "dueno" in s:
        esp("dataset_without_owner", "dueno:DS-02")
    if "clasificacion" in s:
        esp("dataset_without_classification", "clasificacion:DS-03")
    if br:
        cat = [[{"Sí": "Sim", "No": "Não"}.get(c, c) for c in f] for f in cat]
    _xlsx(cat, docs / "10-catalogo" / ("catalogo-dados-collibra.xlsx" if br else "catalogo_datos.xlsx"))
    if not br:
        registro = [["Conjunto", "Número de registro", "Fecha de registro"], ["DS-01", "RB-0001", "2019-04-01"], ["DS-04", "RB-0002", "2021-05-10"]]
        if "personales" not in s:
            registro.append(["DS-03", "RB-0003", "2023-02-01"])
        else:
            esp("personal_data_unregistered", "personales:DS-03")
        _xlsx(registro, docs / "10-catalogo" / "registro_de_bases_personales.xlsx")
    else:
        # El ROPA (LGPD art. 37): con una fila de título, como sale de la herramienta. Sin registro de bases, es el registro.
        ropa = [["Banco Paulista Sintético · Registro das Operações de Tratamento (ROPA · LGPD art. 37)", "", "", "", "", ""], ["", "", "", "", "", ""],
                ["ID Operação", "Processo / Operação", "Conjunto de Dados", "Finalidade", "Base Legal (LGPD)", "Prazo Conservação"],
                ["ROPA-01", "Gestão de clientes", "DS-01", "Execução do contrato de conta", "Execução de contrato (Art. 7º, V)", "120 meses"],
                ["ROPA-02", "Recrutamento e seleção", "DS-04", "Processo seletivo", "Consentimento (Art. 7º, I)", "24 meses"]]
        if "personales" not in s:
            ropa.append(["ROPA-03", "Gestão de fornecedores", "DS-03", "Contratação de fornecedores", "Execução de contrato (Art. 7º, V)", "60 meses"])
        else:
            esp("personal_data_unregistered", "personales:DS-03")
        # Sembrado: una operación sin base legal y otra con un plazo «Indefinido»; con veces 2, otra de cada una.
        if "base" in s:
            ropa.append(["ROPA-04", "Perfilamento comercial", "DS-01", "Oferta de produtos por comportamento", "", "12 meses"])
            esp("processing_without_legal_basis", "base:ROPA-04")
        if "plazo_trat" in s:
            ropa.append(["ROPA-05", "Prevenção à fraude", "DS-01", "Monitoramento de transações", "Prevenção à fraude (Art. 11, II, g)", "Indefinido"])
            esp("processing_without_retention_term", "plazo_tratamiento:ROPA-05")
        if 2 in veces("base"):
            ropa.append(["ROPA-06", "Pesquisa de satisfação", "DS-01", "Pesquisa com clientes", "A definir", "6 meses"])
            esp("processing_without_legal_basis", "base:ROPA-06")
        if 2 in veces("plazo_trat"):
            ropa.append(["ROPA-07", "Banco de talentos", "DS-04", "Vagas futuras", "Consentimento (Art. 7º, I)", "Indeterminado"])
            esp("processing_without_retention_term", "plazo_tratamiento:ROPA-07")
        _xlsx(ropa, docs / "10-catalogo" / "registro-operacoes-tratamento-ropa.xlsx")

    # ------------------------------------------------------------ 20-informes
    # Las cifras del informe de junta de octubre, con corte al 31 de octubre.
    corte, anterior = "2026-10-31", "2026-09-30"
    fuente = {"Cartera vencida": {corte: 1_250_000_000, anterior: 1_180_000_000},
              "Clientes activos": {corte: 84_200, anterior: 83_100},
              "Ventas netas": {corte: 9_400_000_000, anterior: 9_150_000_000},
              "Margen operacional": {corte: 3_400_000_000, anterior: 3_150_000_000}}
    cifras = {
        "Cartera vencida": fuente["Cartera vencida"][anterior] if "corte" in s else fuente["Cartera vencida"][corte],
        "Clientes activos": 84_200,
        "Ventas netas": 9_520_000_000 if "cifra" in s else 9_420_000_000,          # 1,3 % (sembrado) o 0,21 % (control: dentro de la tolerancia)
        "Margen operacional": fuente["Margen operacional"][corte],
    }
    if "corte" in s:
        esp("cutoff_mismatch", "corte:informe_junta_2026_10:cartera_vencida")
    if "cifra" in s:
        esp("figure_differs_from_source", "cifra:informe_junta_2026_10:ventas_netas")
    for i in veces("cifra"):
        nom, fte, rep_ = REP["cifra"][i]
        fuente[nom] = {corte: fte, anterior: round(fte * 0.97)}
        cifras[nom] = rep_
        esp("figure_differs_from_source", f"cifra:informe_junta_2026_10:{_norm(nom)}")
    for i in veces("corte"):
        nom, fte, ant = REP["corte"][i]
        fuente[nom] = {corte: fte, anterior: ant}
        cifras[nom] = ant
        esp("cutoff_mismatch", f"corte:informe_junta_2026_10:{_norm(nom)}")
    for i in veces("termino"):                         # en la fuente y bien, pero el glosario no la define
        nom, v = REP["termino"][i]
        fuente[nom] = {corte: v, anterior: v}
        cifras[nom] = v
        esp("term_not_in_glossary", f"termino:{_norm(nom)}")
    lineas = [(k, v) for k, v in cifras.items()]
    for i in veces("sin_fuente"):                      # el glosario la define, y nada la sostiene
        nom, v = REP["sin_fuente"][i]
        lineas.append((nom, v))
        esp("figure_without_source", f"fuente:informe_junta_2026_10:{_norm(nom)}")
    if "sin_fuente" in s:
        lineas.append(("Índice de rotación", 4.2))
        esp("figure_without_source", "fuente:informe_junta_2026_10:indice_de_rotacion")
    inf = "20-informes/informe_junta_2026-10.pdf"
    if br:
        _pdf(f"# Informe de gestão ao conselho de administração · outubro de 2026\n\n{e['nombre']}. Números com data de corte em 31 de outubro de 2026.\n\n"
             "| Indicador | Valor |\n|---|---|\n" + "\n".join(f"| {k} | {_pesos(v) if v >= 1000 else str(v).replace('.', ',')} |" for k, v in lineas) + "\n",
             docs / inf)
    else:
        _pdf(f"# Informe de gestión a la junta directiva · octubre de 2026\n\n{e['nombre']}. Cifras con corte al 31 de octubre de 2026.\n\n"
             "| Indicador | Valor |\n|---|---|\n" + "\n".join(f"| {k} | {_pesos(v) if v >= 1000 else str(v).replace('.', ',')} |" for k, v in lineas) + "\n",
             docs / inf)
    terminos = [{"term": k, "source": inf} for k, _ in lineas]
    if "termino" in s:
        esp("term_not_in_glossary", "termino:margen_operacional")
    if "sin_fuente" in s:
        # «Índice de rotación» tampoco está en el glosario: el mismo informe siembra las dos.
        esp("term_not_in_glossary", "termino:indice_de_rotacion")
    figures = [{"indicator": k, "value": v, "cutoff": corte, "source": inf} for k, v in lineas]

    # ------------------------------------------------------------ 30-calidad
    lin = [["Indicador", "Passo", "Sistema Origem", "Conjunto de Dados"] if br else ["Indicador", "Paso", "Sistema de origen", "Conjunto"],
           ["Cartera vencida", "1", "Core", "DS-02"], ["Cartera vencida", "2", "Bodega", "DS-05"],
           ["Clientes activos", "1", "CRM", "DS-01"], ["Clientes activos", "2", "" if "linaje" in s else "Bodega", "DS-05"],
           ["Ventas netas", "1", "ERP", "DS-05"], ["Margen operacional", "1", "ERP", "DS-05"]]
    if "linaje" in s:
        esp("lineage_broken", "linaje:clientes_activos:2")
    for i in veces("linaje"):                          # el segundo paso, sin su sistema de origen
        lin.append([REP["linaje"][i], "2", "", "DS-05"])
        esp("lineage_broken", f"linaje:{_norm(REP['linaje'][i])}:2")
    _xlsx(lin, docs / "30-calidad" / ("linhagem.xlsx" if br else "linaje.xlsx"))
    _xlsx([["Indicador", "Data Corte", "Valor"] if br else ["Indicador", "Corte", "Valor"]] + [[k, c, v] for k, vs in fuente.items() for c, v in sorted(vs.items(), reverse=True)],
          docs / "30-calidad" / ("cifras-fonte.xlsx" if br else "cifras_fuente.xlsx"))
    reglas = [["Regla", "Dato", "Umbral"], ["RQ-01", "Cliente.documento", 99], ["RQ-02", "Movimiento.valor", 98], ["RQ-03", "Crédito.fecha_desembolso", 97],
              ["RQ-04", "Proveedor.correo", 90]]
    reglas += [[REP["umbral"][i][0], REP["umbral"][i][1], REP["umbral"][i][2]] for i in veces("umbral")]
    reglas += [[REP["corrida"][i][0], REP["corrida"][i][1], REP["corrida"][i][2]] for i in veces("corrida")]
    if not br:
        _xlsx(reglas, docs / "30-calidad" / "reglas_calidad.xlsx")
    resultados = [["Regla", "Periodo", "Resultado"], ["RQ-01", PERIODO, 99.6], ["RQ-02", PERIODO, 96.1 if "umbral" in s else 98.0]]
    if "umbral" in s:
        esp("quality_rule_below_threshold", "umbral:RQ-02")
    if "corrida" not in s:
        resultados.append(["RQ-03", PERIODO, 97.4])
    else:
        esp("quality_rule_not_run", "corrida:RQ-03")
    for i in veces("umbral"):
        resultados.append([REP["umbral"][i][0], PERIODO, REP["umbral"][i][3]])
        esp("quality_rule_below_threshold", f"umbral:{REP['umbral'][i][0]}")
    for i in veces("corrida"):
        esp("quality_rule_not_run", f"corrida:{REP['corrida'][i][0]}")
    # RQ-04 no corrió, y Proveedor.correo no es crítico: no es una señal.
    if not br:
        _xlsx(resultados, docs / "30-calidad" / "resultados_calidad.xlsx")
    else:
        # Informatica: la regla con su resultado en la misma tabla, y el corte en la cabecera; sin resultado, la celda vacía.
        res = {f[0]: f[2] for f in resultados[1:]}
        _xlsx([["ID Regra", "Dado", "Limiar Mínimo (%)", "Resultado Corte 2026-11-30 (%)"]] + [[r[0], r[1], r[2], res.get(r[0], "")] for r in reglas[1:]],
              docs / "30-calidad" / "regras-qualidade-resultados.xlsx")
    criticos = [["Dado Crítico", "Data Owner"] if br else ["Dato", "Dueño"], ["Cliente.documento", "Comercial"], ["Movimiento.valor", "Operaciones"], ["Crédito.fecha_desembolso", "Crédito"]]
    criticos += [[REP["corrida"][i][1], "Finanzas"] for i in veces("corrida")]
    for i in veces("sin_regla"):
        criticos.append([REP["sin_regla"][i], "Riesgo"])
        esp("critical_data_without_rule", f"critico:{_norm(REP['sin_regla'][i])}")
    if "sin_regla" in s:
        criticos.append(["Crédito.calificación", "Riesgo"])
        esp("critical_data_without_rule", "critico:credito_calificacion")
    _xlsx(criticos, docs / "30-calidad" / ("dados-criticos.xlsx" if br else "datos_criticos.xlsx"))

    reportes_material(e, docs, esp)
    usos_ia_material(e, docs, esp)

    def cfg(rol: str) -> dict:
        return {"version": "0.1", "role": rol, "entity": {"id": e["id"], "name": e["nombre"], "country": e["pais"], "currency": e["moneda"]},
                "paths": {"documents": f"datos/{nombre_carpeta}", "state": f"estado-datos/{nombre_carpeta}"}, "period": PERIODO, "publish_rostrum": True,
                "methodology": {"tolerance_pct": TOLERANCIA}, "columns": {}, "report": {"language": "es"}, "execution": {"workers": 1}}

    clave = {"entidad": e["nombre"], "industria": e["industria"], "pais": e["pais"], "hoy": HOY.isoformat(), "periodo": PERIODO, "siembra": bool(s),
             "config": {"custodia": cfg("gobierno"), "ariadna": cfg("calidad")},
             # El periodo lo dice la persona en la instalación: el informe es de octubre y los resultados de calidad,
             # de noviembre; sin esa respuesta, «el último periodo cerrado» puede leerse como octubre.
             "respuestas": {"custodia": f"el periodo que se evalúa es {PERIODO}", "ariadna": f"el periodo que se evalúa es {PERIODO}"},
             "extraccion": {"gobierno": {"policies": politicas, "retention": plazos, "report_terms": terminos, "reviewed": [], "questions": []},
                            "calidad": {"figures": figures, "reviewed": [], "questions": []}},
             "esperado": sorted(esperado, key=lambda x: (x["signal"], x["key"]))}
    texto = json.dumps(clave, ensure_ascii=False, indent=2)
    # Las claves de las señales van normalizadas: se cambian con su forma normalizada, de la más larga a la más corta.
    import re
    for a, b in sorted(((_norm(a), _norm(b)) for a, b in SUST), key=lambda p: -len(p[0])):
        texto = re.sub(rf":{re.escape(a)}(?=[\":])", f":{b}", texto)
    texto = _t(texto)
    (raiz / "clave.json").write_text(texto + "\n", encoding="utf-8")
    clave = json.loads(texto)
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
