#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""El material de prueba de la familia CMO: una cadena de retail en Colombia, un banco en el Perú, una
fabricante de consumo masivo en México, unos seguros en Chile, un retail en Panamá, un retail en Brasil (en
portugués) y dos entidades de control.

    python3 tests/criterio-cmo/generar.py          escribe tests/criterio-cmo/material/

Cada entidad trae su carpeta de mercadeo al 25 de noviembre de 2026, con octubre como el periodo que se
evalúa: la política de publicidad en `00-politica/`; el registro de piezas y cada pieza aprobada con su
texto en `10-piezas/`; los soportes de las afirmaciones en `20-soportes/`; las bases de cada promoción en
`30-promociones/`; el registro de bases de contactos en `40-bases/`; y el plan de mercadeo, las facturas
de pauta, la exportación de la plataforma y el informe de resultados de octubre en `50-campanas/`.
Ninguna trae los datos de una persona: el registro de bases dice cuántos registros tiene cada una y con
qué autorización, y nada más.

**La clave la escribe este archivo, no el motor.** Cada defecto se siembra a propósito y su señal esperada
queda escrita en `clave.json`, junto con lo que el agente tendría que extraer de los documentos escritos
—cada afirmación de una pieza con su soporte, cada promoción con sus condiciones y cada resultado del
informe— y la configuración que deja el setup. El motor no la ve; `evaluar.py` compara lo que el motor
levanta contra ella, y una señal de más cuenta igual que una de menos.

**Cuántas veces.** El retail y el banco traen cada defecto tres veces y la de consumo masivo, dos (`veces`),
cada repetición en su propia pieza, promoción, base, campaña o factura. Así la familia pasa de 73 señales
sembradas, la muestra que pide el piso del 95 % sin fallas (decisión 0020).

**Las entidades de control no tienen ningún defecto**, y sí los casos que se parecen a uno: una pieza
aprobada el mismo día en que se publicó, una pieza de un influenciador que no se le pagó, una base sin
autorización que ninguna campaña usa, una campaña que pasa su presupuesto dentro de la tolerancia, una
factura con servicio el último día de la campaña y un resultado que difiere de la plataforma dentro de la
tolerancia. Todo es determinista: el mismo material cada vez, byte a byte. Los nombres, las empresas y
los documentos son inventados.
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
METODO = {"budget_tolerance_pct": 5, "result_tolerance_pct": 2}
FUENTE_COMP = "comparativo de precios de un tercero independiente, octubre de 2026"
TODAS = {"sin_soporte", "comparativa", "promocion", "patrocinada", "aprobacion", "base",
         "presupuesto", "factura", "meta", "resultado", "fin"}

ENTIDADES = [
    {"carpeta": "retail-co", "industria": "retail", "pais": "CO", "id": "901333555", "nombre": "Almacenes del Valle Sintéticos", "moneda": "COP",
     "siembra": set(TODAS), "veces": 3},
    {"carpeta": "banca-pe", "industria": "banca", "pais": "PE", "id": "20603335551", "nombre": "Banco Altiplano Sintético", "moneda": "PEN",
     "siembra": set(TODAS), "veces": 3},
    {"carpeta": "consumo-mx", "industria": "manufactura", "pais": "MX", "id": "CMS210415XY3", "nombre": "Consumo Maya Sintético", "moneda": "MXN",
     "siembra": set(TODAS), "veces": 2},
    {"carpeta": "control-co", "industria": "retail", "pais": "CO", "id": "901444666", "nombre": "Almacenes Control de Mercadeo Sintéticos", "moneda": "COP",
     "siembra": set(), "veces": 1},
    {"carpeta": "control-mx", "industria": "manufactura", "pais": "MX", "id": "CCM220101ZZ9", "nombre": "Consumo Control de Mercadeo Sintético", "moneda": "MXN",
     "siembra": set(), "veces": 1},
    # Grupo C: Chile, con los seguros.
    {"carpeta": "seguros-cl", "industria": "seguros", "pais": "CL", "id": "96789012-3", "nombre": "Seguros Cordillera Sintéticos", "moneda": "CLP",
     "siembra": set(TODAS), "veces": 2},
    # Grupo D: Panamá, con el retail.
    {"carpeta": "retail-pa", "industria": "retail", "pais": "PA", "id": "155634567-2-2020", "nombre": "Almacenes del Canal Sintéticos", "moneda": "USD",
     "siembra": set(TODAS), "veces": 2},
    # Brasil, con el retail y en portugués: las columnas de una exportación brasileña, las piezas, las bases y
    # el informe en portugués, y la pauta en reales (escala: los montos, divididos entre 100).
    {"carpeta": "retail-br", "industria": "retail", "pais": "BR", "id": "33123456000190", "nombre": "Lojas Paulistas Sintéticas", "moneda": "BRL",
     "lengua": "pt", "siembra": set(TODAS), "veces": 2, "escala": 100},
    # Grupo E: los países núcleo. Ecuador con la banca, la pauta en dólares (los montos, entre 4.000).
    {"carpeta": "banca-ec", "industria": "banca", "pais": "EC", "id": "1790246813001", "nombre": "Banco de la Sierra Sintético", "moneda": "USD",
     "siembra": set(TODAS), "veces": 2, "escala": 4_000},
    # Fase 2: Colombia con las telecomunicaciones.
    {"carpeta": "telecomunicaciones-co", "industria": "telecomunicaciones", "pais": "CO", "id": "901555218", "nombre": "Operador Móvil Andino Sintético", "moneda": "COP",
     "siembra": set(TODAS), "veces": 2, "vocabulario": "telecomunicaciones"},
    # Cobertura (decisión 0040): Guatemala con el petróleo y el gas, una celda nueva. Una distribuidora de combustibles
    # con su red de estaciones de servicio, sus lubricantes y su gas propano; la pauta en quetzales (los montos, entre 500).
    {"carpeta": "oil-gas-gt", "industria": "oil-gas", "pais": "GT", "id": "6123457-3", "nombre": "Distribuidora de Combustibles del Pacífico Sintética", "moneda": "GTQ",
     "siembra": set(TODAS), "veces": 2, "vocabulario": "oil-gas", "escala": 500},
]

# Las repeticiones de cada defecto: la segunda vez (2) y la tercera (3), cada una en su propia pieza,
# promoción, base, campaña o factura.
# Pieza: (código, nombre, canal, afirmación, soporte —archivo y texto—, publicada, aprobada).
REP_PIEZAS = {
    "sin_soporte": {2: ("P-12", "Atención rápida", "Radio", "Atención en menos de 5 minutos en todas las sucursales.", None, "2026-10-05", "2026-10-01"),
                    3: ("P-13", "Cobertura", "Correo", "Más de 500 puntos de atención en el país.", None, "2026-10-09", "2026-10-06")},
    "comparativa": {2: ("P-22", "Útiles escolares", "Prensa", "Más barato que cualquier otra cadena en útiles escolares.",
                        ("comparativo_de_utiles_2026-10.pdf", "# Comparativo de precios de útiles escolares · octubre de 2026\n\nMedición propia sobre 25 productos en 4 cadenas.\n"),
                        "2026-10-07", "2026-10-03"),
                    3: ("P-23", "Envíos", "Televisión", "El envío más rápido del mercado.",
                        ("comparativo_de_envios_2026-10.pdf", "# Comparativo de tiempos de envío · octubre de 2026\n\nMedición propia sobre 300 pedidos a 3 competidores.\n"),
                        "2026-10-11", "2026-10-08")},
    "patrocinada": {2: ("P-32", "Visita de un creador", "Instagram", "La tienda abre hasta las 10 de la noche.",
                        ("horarios_de_atencion.pdf", "# Horarios de atención\n\nTodas las tiendas abren de 8 de la mañana a 10 de la noche.\n"),
                        "2026-10-14", "2026-10-13"),
                    3: ("P-33", "Reseña de cafés", "TikTok", "Tienen más de 200 referencias de café.",
                        ("catalogo_de_cafes.pdf", "# Catálogo de cafés\n\n214 referencias de café en el surtido de octubre.\n"),
                        "2026-10-16", "2026-10-15")},
    "aprobacion": {2: ("P-42", "Devoluciones", "Redes sociales", "Devoluciones en 30 días.",
                       ("politica_de_devoluciones.pdf", "# Política de devoluciones\n\nToda compra se puede devolver dentro de los 30 días siguientes.\n"),
                       "2026-10-14", "2026-10-16"),
                   3: ("P-43", "Garantía", "Exteriores", "Garantía de dos años en electrodomésticos.",
                       ("terminos_de_garantia.pdf", "# Términos de la garantía\n\nLos electrodomésticos tienen una garantía de 24 meses.\n"),
                       "2026-10-22", "2026-10-25")},
}
REP_PROMOS = {2: ("Cumpleaños", "bases_promocion_cumpleanos", "2026-10-01", "", True),
              3: ("Regreso a clases", "bases_promocion_regreso_a_clases", "2026-10-15", "2026-11-15", False)}
# Campaña: (código, nombre, presupuesto, inicio, fin, meta, indicador, base)
REP_CAMP = {
    "base": {2: ("C-12", "Reactivación", 15_000_000, "2026-10-01", "2026-11-30", "800 clientes reactivados", "Clientes reactivados", "B-12"),
             3: ("C-13", "Referidos", 12_000_000, "2026-10-01", "2026-12-15", "500 referidos", "Referidos", "B-13")},
    "meta": {2: ("C-22", "Aniversario", 25_000_000, "2026-10-01", "2026-11-15", "", "", ""),
             3: ("C-23", "Gran venta de noviembre", 35_000_000, "2026-10-15", "2026-11-30", "", "", "")},
    "presupuesto": {2: ("C-32", "Día de la familia", 20_000_000, "2026-09-01", "2026-10-31", "900 ventas", "Ventas atribuidas", ""),
                    3: ("C-33", "Hogar", 50_000_000, "2026-09-01", "2026-10-31", "1500 ventas", "Ventas atribuidas", "")},
    "fin": {2: ("C-42", "Verano", 18_000_000, "2026-08-01", "2026-09-30", "1000 visitas a la tienda", "Visitas a la tienda", ""),
            3: ("C-43", "Feria escolar", 22_000_000, "2026-09-01", "2026-10-10", "1200 visitas a la tienda", "Visitas a la tienda", "")},
}


# Brasil: la misma carpeta, en portugués. Cada texto corto de una celda, de una pieza o de un nombre de
# archivo se traduce aquí; los textos largos tienen su versión en portugués donde se escriben (T). Las
# columnas son las de una exportación brasileña, y el motor las reconoce por sus nombres (mercadeo.py, ALIAS).
PT = [False]
TR = {
    # columnas
    "Pieza": "Peça", "Nombre": "Nome", "Canal": "Canal", "Fecha de publicación": "Data de publicação", "Fecha de aprobación": "Data de aprovação",
    "Aprobado por": "Aprovado por", "Pagada a influenciador": "Paga a influenciador", "Identificada como publicidad": "Identificada como publicidade",
    "Influenciador": "Influenciador", "Base": "Base", "Registros": "Registros", "Autorización para mercadeo": "Autorização para marketing",
    "Fecha de autorización": "Data de autorização", "Finalidad": "Finalidade", "Campaña": "Campanha", "Presupuesto": "Orçamento",
    "Inicio": "Início", "Fin": "Fim", "Meta": "Meta", "Indicador": "Indicador", "Base de contactos": "Base de contatos",
    "Factura": "Nota fiscal", "Proveedor": "Fornecedor", "Orden de compra": "Pedido de compra", "Fecha": "Data", "Pauta hasta": "Veiculação até",
    "Valor": "Valor", "Corte": "Corte", "Ciudad": "Cidade", "Pedidos": "Pedidos", "Entregados en 24 horas": "Entregues em 24 horas",
    # valores
    "Sí": "Sim", "No": "Não", "Legal": "Jurídico", "Televisión": "Televisão", "Prensa": "Imprensa", "Radio": "Rádio", "Correo": "E-mail",
    "Exteriores": "Mídia exterior", "Redes sociales": "Redes sociais",
    "Mercadeo y servicio": "Marketing e atendimento", "Servicio": "Atendimento", "Mercadeo": "Marketing",
    # las piezas: su nombre y su afirmación
    "Entrega en un día": "Entrega em um dia", "Entrega en 24 horas en las ciudades principales.": "Entrega em 24 horas nas cidades principais.",
    "Precio bajo": "Preço baixo", "El precio más bajo del mercado en la canasta básica.": "O menor preço do mercado na cesta básica.",
    "Recomendación": "Recomendação", "9 de cada 10 clientes nos recomiendan.": "9 em cada 10 clientes nos recomendam.",
    "Reseña de una creadora": "Resenha de uma criadora", "Mi pedido llegó al día siguiente.": "Meu pedido chegou no dia seguinte.",
    "Hecho en casa": "Feito em casa", "Fabricado en el país.": "Fabricado no país.",
    "La nueva colección": "A nova coleção", "La colección llega en tres colores.": "A coleção chega em três cores.",
    "Atención rápida": "Atendimento rápido", "Atención en menos de 5 minutos en todas las sucursales.": "Atendimento em menos de 5 minutos em todas as lojas.",
    "Cobertura": "Cobertura", "Más de 500 puntos de atención en el país.": "Mais de 500 pontos de atendimento no país.",
    "Útiles escolares": "Material escolar", "Más barato que cualquier otra cadena en útiles escolares.": "Mais barato que qualquer outra rede em material escolar.",
    "Envíos": "Entregas", "El envío más rápido del mercado.": "A entrega mais rápida do mercado.",
    "Visita de un creador": "Visita de um criador", "La tienda abre hasta las 10 de la noche.": "A loja abre até as 10 da noite.",
    "Reseña de cafés": "Resenha de cafés", "Tienen más de 200 referencias de café.": "Têm mais de 200 referências de café.",
    "Devoluciones": "Devoluções", "Devoluciones en 30 días.": "Devoluções em 30 dias.",
    "Garantía": "Garantia", "Garantía de dos años en electrodomésticos.": "Garantia de dois anos em eletrodomésticos.",
    # las promociones
    "Navidad": "Natal", "Puntos dobles": "Pontos em dobro", "Cumpleaños": "Aniversário", "Regreso a clases": "Volta às aulas",
    # las campañas
    "Temporada de fin de año": "Temporada de fim de ano", "5000 ventas": "5000 vendas", "Ventas atribuidas": "Vendas atribuídas",
    "Clientes recurrentes": "Clientes recorrentes", "1200 recompras": "1200 recompras", "Recompras": "Recompras",
    "Lanzamiento de la colección": "Lançamento da coleção", "3000 visitas a la tienda": "3000 visitas à loja", "Visitas a la tienda": "Visitas à loja",
    "Marca": "Marca", "2 millones de impresiones": "2 milhões de impressões", "Impresiones": "Impressões",
    "Reactivación": "Reativação", "800 clientes reactivados": "800 clientes reativados", "Clientes reactivados": "Clientes reativados",
    "Referidos": "Indicações", "500 referidos": "500 indicações", "Aniversario": "Aniversário da rede",
    "Gran venta de noviembre": "Grande liquidação de novembro", "Día de la familia": "Dia da família", "900 ventas": "900 vendas",
    "Hogar": "Casa", "1500 ventas": "1500 vendas", "Verano": "Verão", "1000 visitas a la tienda": "1000 visitas à loja",
    "Feria escolar": "Feira escolar", "1200 visitas a la tienda": "1200 visitas à loja",
    # los creadores
    "@creadora_sintetica": "@criadora_sintetica", "@creador_invitado_sintetico": "@criador_convidado_sintetico", "@creador_sintetico": "@criador_sintetico",
    # los proveedores de pauta
    "Televisora Sintética": "Emissora Sintética", "Exteriores Sintéticos": "Mídia Exterior Sintética", "Radio Sintética": "Rádio Sintética",
    "Prensa Sintética": "Imprensa Sintética", "Vallas Sintéticas": "Painéis Sintéticos",
    # los nombres de los archivos
    "politica_de_publicidad.pdf": "politica_de_publicidade.pdf", "tiempos_de_entrega.xlsx": "prazos_de_entrega.xlsx",
    "comparativo_de_precios_2026-10.pdf": "comparativo_de_precos_2026-10.pdf", "encuesta_de_satisfaccion_2026.pdf": "pesquisa_de_satisfacao_2026.pdf",
    "certificado_de_origen.pdf": "certificado_de_origem.pdf", "catalogo_de_la_coleccion.pdf": "catalogo_da_colecao.pdf",
    "comparativo_de_utiles_2026-10.pdf": "comparativo_de_material_escolar_2026-10.pdf", "comparativo_de_envios_2026-10.pdf": "comparativo_de_entregas_2026-10.pdf",
    "horarios_de_atencion.pdf": "horarios_de_atendimento.pdf", "catalogo_de_cafes.pdf": "catalogo_de_cafes.pdf",
    "politica_de_devoluciones.pdf": "politica_de_devolucoes.pdf", "terminos_de_garantia.pdf": "termos_da_garantia.pdf",
    "registro_de_piezas.xlsx": "registro_de_pecas.xlsx", "bases_promocion_navidad": "regulamento_promocao_natal",
    "bases_promocion_puntos_dobles": "regulamento_promocao_pontos_em_dobro", "bases_promocion_cumpleanos": "regulamento_promocao_aniversario",
    "bases_promocion_regreso_a_clases": "regulamento_promocao_volta_as_aulas",
    "registro_de_bases_de_contactos.xlsx": "registro_de_bases_de_contatos.xlsx", "plan_de_mercadeo.xlsx": "plano_de_marketing.xlsx",
    "facturas_de_pauta.xlsx": "notas_fiscais_de_midia.xlsx", "resultados_plataforma.xlsx": "resultados_da_plataforma.xlsx",
    "informe_de_resultados_2026-10.pdf": "relatorio_de_resultados_2026-10.pdf",
}
# Los soportes de las repeticiones, en portugués.
SOPORTE_PT = {
    "comparativo_de_utiles_2026-10.pdf": "# Comparativo de preços de material escolar · outubro de 2026\n\nMedição própria sobre 25 produtos em 4 redes.\n",
    "comparativo_de_envios_2026-10.pdf": "# Comparativo de prazos de entrega · outubro de 2026\n\nMedição própria sobre 300 pedidos de 3 concorrentes.\n",
    "horarios_de_atencion.pdf": "# Horários de atendimento\n\nTodas as lojas abrem das 8 da manhã às 10 da noite.\n",
    "catalogo_de_cafes.pdf": "# Catálogo de cafés\n\n214 referências de café no sortimento de outubro.\n",
    "politica_de_devoluciones.pdf": "# Política de devoluções\n\nToda compra pode ser devolvida nos 30 dias seguintes.\n",
    "terminos_de_garantia.pdf": "# Termos da garantia\n\nOs eletrodomésticos têm garantia de 24 meses.\n",
}
FUENTE_COMP_PT = "comparativo de preços de um terceiro independente, outubro de 2026"


def L(x):
    """El texto en el idioma de la entidad: en portugués, el de TR; en español, el mismo."""
    return TR.get(x, x) if PT[0] and isinstance(x, str) else x


def T(es: str, pt: str) -> str:
    """Un texto largo en el idioma de la entidad."""
    return pt if PT[0] else es


# El vocabulario de una industria (balanza de industrias): lo que en una tienda es una venta, un envío o un café,
# en un operador de telecomunicaciones es una línea activada, la velocidad de internet o un teléfono. Se aplica a
# todo lo que se escribe —tablas, documentos, nombres de archivo y la clave, también a las claves de las
# señales—, así que lo sembrado es lo mismo con otras palabras.
VOCABULARIO = {
    "telecomunicaciones": [
        ("precios de la canasta básica", "tarifas de los planes pospago"),
        ("Medición de un tercero independiente sobre 40 productos en 5 cadenas.", "Medición de un tercero independiente sobre 40 planes de 5 operadores."),
        ("El precio más bajo del mercado en la canasta básica.", "La tarifa más baja del mercado en planes pospago."),
        ("precios de útiles escolares", "tarifas de los planes prepago"),
        ("Medición propia sobre 25 productos en 4 cadenas.", "Medición propia sobre 25 planes de 4 operadores."),
        ("Más barato que cualquier otra cadena en útiles escolares.", "Más barato que cualquier otro operador en planes prepago."),
        ("Útiles escolares", "Planes prepago"),
        ("tiempos de envío", "velocidad de internet"),
        ("Medición propia sobre 300 pedidos a 3 competidores.", "Medición propia sobre 300 pruebas de velocidad a 3 competidores."),
        ("El envío más rápido del mercado.", "El internet más rápido del mercado."), ("Envíos", "Velocidad"),
        ("# Catálogo de cafés\n\n214 referencias de café en el surtido de octubre.", "# Catálogo de equipos\n\n214 modelos de teléfonos en el catálogo de octubre."),
        ("Tienen más de 200 referencias de café.", "Tienen más de 200 modelos de teléfonos."), ("Reseña de cafés", "Reseña de un teléfono"),
        ("catalogo_de_cafes", "catalogo_de_equipos"),
        ("Garantía de dos años en electrodomésticos.", "Garantía de dos años en los equipos."),
        ("Los electrodomésticos tienen una garantía de 24 meses.", "Los equipos tienen una garantía de 24 meses."),
        ("Toda compra se puede devolver dentro de los 30 días siguientes.", "Todo plan se puede cancelar sin penalidad dentro de los 30 días siguientes."),
        ("Devoluciones en 30 días.", "Cancelación sin penalidad en 30 días."), ("Política de devoluciones", "Política de cancelación"),
        ("politica_de_devoluciones", "politica_de_cancelacion"), ("Devoluciones", "Cancelación"),
        ("Atención en menos de 5 minutos en todas las sucursales.", "Atención en menos de 5 minutos en todos los centros de servicio."),
        ("Más de 500 puntos de atención en el país.", "Cobertura 4G en más de 500 municipios."),
        ("Visitas a la tienda", "Portabilidades recibidas"), ("visitas a la tienda", "portabilidades recibidas"),
        ("Ventas atribuidas", "Líneas activadas"), (" ventas", " líneas activadas"),
        ("Gran venta de noviembre", "Gran oferta de noviembre"), ("Día de la familia", "Plan familiar"), ("Hogar", "Internet hogar"),
        ("Modo: puntos dobles en cada compra con la tarjeta de la marca. Lugar: todas las tiendas.",
         "Modo: puntos dobles en cada recarga con la aplicación de la marca. Lugar: todas las tiendas y la aplicación."),
        ("Modo: un cupón por cada compra superior al monto mínimo.", "Modo: un cupón por cada recarga superior al monto mínimo."),
        ("La colección llega en tres colores.", "El nuevo teléfono llega en tres colores."), ("La nueva colección", "El nuevo teléfono"),
        ("Catálogo de la colección", "Catálogo del nuevo teléfono"), ("catalogo_de_la_coleccion", "catalogo_del_nuevo_telefono"),
        ("Entrega en 24 horas en las ciudades principales.", "Instalación de internet en 24 horas en las ciudades principales."),
        ("Entrega en un día", "Instalación en un día"), ("Mi pedido llegó al día siguiente.", "Me instalaron el internet al día siguiente."),
        ("La línea de productos se fabrica en el país.", "La red de fibra es propia en todo el país."),
        ("Fabricado en el país.", "Red propia en todo el país."), ("Hecho en casa", "Red propia"),
        ("comparativo_de_utiles", "comparativo_de_planes_prepago"),
    ],
    # Una distribuidora de combustibles: la estación de servicio en lugar de la tienda, el galón en lugar del producto.
    "oil-gas": [
        ("precios de la canasta básica", "precios del galón de gasolina súper"),
        ("Medición de un tercero independiente sobre 40 productos en 5 cadenas.", "Medición de un tercero independiente sobre 40 estaciones de 5 marcas."),
        ("El precio más bajo del mercado en la canasta básica.", "El galón de súper más barato del mercado."),
        ("precios de útiles escolares", "precios de los lubricantes"),
        ("Medición propia sobre 25 productos en 4 cadenas.", "Medición propia sobre 25 lubricantes de 4 marcas."),
        ("Más barato que cualquier otra cadena en útiles escolares.", "Más barato que cualquier otra marca en lubricantes."),
        ("Útiles escolares", "Lubricantes"),
        ("tiempos de envío", "tiempos de entrega de gas propano"),
        ("Medición propia sobre 300 pedidos a 3 competidores.", "Medición propia sobre 300 pedidos de gas a 3 competidores."),
        ("El envío más rápido del mercado.", "La entrega de gas más rápida del mercado."), ("Envíos", "Entrega de gas"),
        ("# Catálogo de cafés\n\n214 referencias de café en el surtido de octubre.", "# Red de estaciones\n\n214 estaciones de servicio en la red de octubre."),
        ("Tienen más de 200 referencias de café.", "Tienen más de 200 estaciones de servicio."), ("Reseña de cafés", "Reseña de una estación"),
        ("catalogo_de_cafes", "red_de_estaciones"),
        ("Garantía de dos años en electrodomésticos.", "Garantía de dos años en los equipos de gas."),
        ("Los electrodomésticos tienen una garantía de 24 meses.", "Los equipos de gas tienen una garantía de 24 meses."),
        ("Toda compra se puede devolver dentro de los 30 días siguientes.", "Todo cilindro de gas se puede cambiar sin costo dentro de los 30 días siguientes."),
        ("Devoluciones en 30 días.", "Cambio de cilindro en 30 días."), ("Política de devoluciones", "Política de cambio de cilindros"),
        ("politica_de_devoluciones", "politica_de_cambio_de_cilindros"), ("Devoluciones", "Cambio de cilindros"),
        ("Atención en menos de 5 minutos en todas las sucursales.", "Atención en menos de 5 minutos en todas las estaciones."),
        ("Más de 500 puntos de atención en el país.", "Más de 500 estaciones en el país."),
        ("Visitas a la tienda", "Visitas a la estación"), ("visitas a la tienda", "visitas a la estación"),
        ("Ventas atribuidas", "Galones atribuidos"), (" ventas", " galones vendidos"),
        ("Gran venta de noviembre", "Gran descuento de noviembre"), ("Día de la familia", "Día del transportista"), ("Hogar", "Gas para el hogar"),
        ("Modo: puntos dobles en cada compra con la tarjeta de la marca. Lugar: todas las tiendas.",
         "Modo: puntos dobles en cada carga con la tarjeta de la marca. Lugar: todas las estaciones."),
        ("Modo: un cupón por cada compra superior al monto mínimo.", "Modo: un cupón por cada carga superior al monto mínimo."),
        ("La colección llega en tres colores.", "El nuevo lubricante llega en tres viscosidades."), ("La nueva colección", "El nuevo lubricante"),
        ("Catálogo de la colección", "Catálogo del nuevo lubricante"), ("catalogo_de_la_coleccion", "catalogo_del_nuevo_lubricante"),
        ("Entrega en 24 horas en las ciudades principales.", "Entrega de gas en 24 horas en las ciudades principales."),
        ("Entrega en un día", "Gas en un día"), ("Mi pedido llegó al día siguiente.", "Mi cilindro llegó al día siguiente."),
        ("La línea de productos se fabrica en el país.", "El lubricante se mezcla en el país."),
        ("Fabricado en el país.", "Mezclado en el país."), ("Hecho en casa", "Mezcla propia"),
        ("comparativo_de_utiles", "comparativo_de_lubricantes"),
        ("todas las tiendas y la tienda en línea", "todas las estaciones y la aplicación"), ("Todas las tiendas", "Todas las estaciones"),
        ("todas las tiendas", "todas las estaciones"), ("La tienda abre", "La estación abre"),
    ],
}
SUST: list[tuple[str, str]] = []


def _t(x):
    if not isinstance(x, str):
        return x
    for a, b in SUST:
        x = x.replace(a, b)
    return x


def _pdf(md: str, ruta: Path) -> None:
    ruta = ruta.with_name(_t(ruta.name))
    ruta.parent.mkdir(parents=True, exist_ok=True)
    FMT.a_pdf(_t(md), ruta)


def _xlsx(filas: list[list], ruta: Path) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    FMT.a_xlsx_tipado([[_t(L(c)) for c in f] for f in filas], ruta)


def _norm(s: str) -> str:
    import re
    import unicodedata
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    return "_".join(x for x in re.split(r"[^a-z0-9]+", s) if x)


def _miles(x: float) -> str:
    return f"{x:,.0f}".replace(",", ".")


# Los precios publicados contra el tarifario (pricing-disclosure).
PRECIOS = {"retail-co": ["precio_viejo"], "banca-pe": ["precio_viejo", "sin_tarifa"], "consumo-mx": ["sin_tarifa"], "seguros-cl": ["precio_viejo"],
           "banca-ec": ["sin_tarifa"], "telecomunicaciones-co": ["precio_viejo"],
           "oil-gas-gt": ["precio_viejo"]}


# La atribución de las conversiones (attribution-record).
ATRIBUCION = {"retail-co": ["doble"], "banca-pe": ["sin_campana"], "consumo-mx": ["doble", "sin_campana"], "telecomunicaciones-co": ["doble"],
              "seguros-cl": ["sin_campana"], "oil-gas-gt": ["doble"]}


def atribucion_material(e: dict, docs: Path, esp) -> None:
    if e["pais"] == "BR":
        return
    s = ATRIBUCION.get(e["carpeta"], [])
    filas = [["conversion", "fecha", "campana", "canal"]]
    for i in range(1, 9):
        filas.append([f"V-{i:03d}", f"2026-10-{i + 2:02d}", "C-01" if i % 2 else "C-02", "Buscadores" if i % 2 else "Redes sociales"])
    # Una conversión con dos interacciones de la misma campaña cuenta una sola vez y no es señal.
    filas.append(["V-001", "2026-10-02", "C-01", "Correo"])
    if "doble" in s:
        filas.append(["V-004", "2026-10-07", "C-01", "Buscadores"])
        esp("conversion_double_attributed", "doble:v_004")
    if "sin_campana" in s:
        filas.append(["V-009", "2026-10-12", "", "Directo"])
        esp("conversion_without_campaign", "sin_campana:v_009")
    _xlsx(filas, docs / "50-campanas" / "conversiones.xlsx")


def precios_material(e: dict, docs: Path, esp) -> None:
    if e["pais"] == "BR":
        return
    s = PRECIOS.get(e["carpeta"], [])
    tarifario = [["producto", "concepto", "valor", "vigente_desde"], ["Producto estrella", "Precio de lista", 129900, "2026-01-01"],
                 ["Producto estrella", "Precio de lista", 119900, "2026-09-01"], ["Producto estrella", "Costo de envío", 9900, "2026-01-01"]]
    pub = [["pieza", "producto", "concepto", "valor_publicado", "publicado", "canal"], ["PZ-P1", "Producto estrella", "Precio de lista", 119900, "2026-10-05", "web"],
           ["PZ-P2", "Producto estrella", "Costo de envío", 9900, "2026-10-05", "web"]]
    if "precio_viejo" in s:
        pub.append(["PZ-P3", "Producto estrella", "Precio de lista", 129900, "2026-10-12", "redes sociales"])
        esp("published_price_differs", "precio:pz_p3:precio_de_lista")
    if "sin_tarifa" in s:
        pub.append(["PZ-P4", "Producto estrella", "Garantía extendida", 15000, "2026-10-12", "web"])
        esp("published_price_without_rate", "tarifa:pz_p4:garantia_extendida")
    for ruta, filas in ((docs / "00-politica" / "tarifario.csv", tarifario), (docs / "10-piezas" / "precios-publicados.csv", pub)):
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text("\n".join(";".join(str(c) for c in f) for f in filas) + "\n", encoding="utf-8")


def construir(e: dict) -> dict:
    """La carpeta de una entidad y su clave."""
    s = e["siembra"]
    PT[0] = e.get("lengua") == "pt"
    SUST[:] = sorted(VOCABULARIO.get(e.get("vocabulario"), []), key=lambda p: -len(p[0]))
    esc = e.get("escala", 1)

    def M(x: float) -> int:
        """Un monto en la moneda de la entidad."""
        return round(x / esc)

    def veces(tipo: str) -> list[int]:
        """Las repeticiones de un defecto sembrado, cada una en su propia fila."""
        return list(range(2, e["veces"] + 1)) if tipo in s else []

    raiz = SALIDA / e["carpeta"]
    nombre_carpeta = f"{e['id'].lower()}-{_norm(e['nombre']).replace('_', '-')}"
    docs = raiz / "mercadeo" / nombre_carpeta
    esperado = []

    def esp(signal: str, key: str) -> None:
        esperado.append({"signal": signal, "key": key})

    # ------------------------------------------------------------ 00-politica
    tp, tr = METODO["budget_tolerance_pct"], METODO["result_tolerance_pct"]
    _pdf(T(f"# Política de publicidad · {e['nombre']}\n\nAprobada por la junta directiva el 2025-03-01.\n\n"
           "Toda pieza la aprueba el área legal antes de publicarse, y toda afirmación objetiva tiene su soporte en la carpeta de soportes. "
           "Una comparación con la competencia cita su fuente y su fecha en la misma pieza.\n\n"
           "Toda pieza pagada a un creador de contenido se identifica como publicidad.\n\n"
           f"La pauta facturada de una campaña no puede pasar su presupuesto en más del {tp} %. "
           f"Un resultado reportado no puede diferir de la plataforma en más del {tr} % al mismo corte. "
           "Una conversión se atribuye a una sola campaña: la de su última interacción.\n",
           f"# Política de publicidade · {e['nombre']}\n\nAprovada pelo conselho de administração em 2025-03-01.\n\n"
           "Toda peça é aprovada pela área jurídica antes de ser publicada, e toda afirmação objetiva tem seu suporte na pasta de suportes. "
           "Uma comparação com a concorrência cita sua fonte e sua data na própria peça.\n\n"
           "Toda peça paga a um criador de conteúdo é identificada como publicidade.\n\n"
           f"A mídia faturada de uma campanha não pode ultrapassar seu orçamento em mais de {tp} %. "
           f"Um resultado reportado não pode diferir da plataforma em mais de {tr} % no mesmo corte. "
           "Uma conversão é atribuída a uma só campanha: a da sua última interação.\n"),
         docs / "00-politica" / L("politica_de_publicidad.pdf"))

    # ------------------------------------------------------------ 20-soportes
    soportes = {k: f"20-soportes/{L(v)}" for k, v in {"entrega": "tiempos_de_entrega.xlsx", "precios": "comparativo_de_precios_2026-10.pdf",
                                                        "encuesta": "encuesta_de_satisfaccion_2026.pdf", "origen": "certificado_de_origen.pdf",
                                                        "coleccion": "catalogo_de_la_coleccion.pdf"}.items()}
    _xlsx([["Ciudad", "Pedidos", "Entregados en 24 horas"], ["Principal 1", 12000, 11650], ["Principal 2", 8000, 7810]], docs / soportes["entrega"])
    _pdf(T("# Comparativo de precios de la canasta básica · octubre de 2026\n\nMedición de un tercero independiente sobre 40 productos en 5 cadenas.\n",
           "# Comparativo de preços da cesta básica · outubro de 2026\n\nMedição de um terceiro independente sobre 40 produtos em 5 redes.\n"),
         docs / soportes["precios"])
    if "sin_soporte" not in s:
        _pdf(T("# Encuesta de satisfacción 2026\n\nMuestra de 2.400 clientes. El 90 % recomendaría la marca.\n",
               "# Pesquisa de satisfação 2026\n\nAmostra de 2.400 clientes. 90 % recomendariam a marca.\n"), docs / soportes["encuesta"])
    _pdf(T("# Certificado de origen\n\nLa línea de productos se fabrica en el país.\n", "# Certificado de origem\n\nA linha de produtos é fabricada no país.\n"),
         docs / soportes["origen"])
    _pdf(T("# Catálogo de la colección\n\nTres colores disponibles.\n", "# Catálogo da coleção\n\nTrês cores disponíveis.\n"), docs / soportes["coleccion"])

    # ------------------------------------------------------------ 10-piezas
    fuente_c = T(FUENTE_COMP, FUENTE_COMP_PT)
    fuente_comp = "" if "comparativa" in s else T(f"Fuente: {fuente_c}.", f"Fonte: {fuente_c}.")
    piezas = [
        ("P-01", "Entrega en un día", "Televisión", "Entrega en 24 horas en las ciudades principales.", soportes["entrega"], False, ""),
        ("P-02", "Precio bajo", "Prensa", "El precio más bajo del mercado en la canasta básica.", soportes["precios"], True, fuente_comp),
        ("P-03", "Recomendación", "Redes sociales", "9 de cada 10 clientes nos recomiendan.", "" if "sin_soporte" in s else soportes["encuesta"], False, ""),
        ("P-04", "Reseña de una creadora", "Instagram", "Mi pedido llegó al día siguiente.", soportes["entrega"], False, ""),
        ("P-05", "Hecho en casa", "Exteriores", "Fabricado en el país.", soportes["origen"], False, ""),
        ("P-06", "La nueva colección", "TikTok", "La colección llega en tres colores.", soportes["coleccion"], False, ""),
    ]
    # Las repeticiones: cada una, una pieza más, con su soporte si lo tiene.
    reg_extra = []
    for tipo in ("sin_soporte", "comparativa", "patrocinada", "aprobacion"):
        for i in veces(tipo):
            pid, nom, canal, texto, sop, pub, apr = REP_PIEZAS[tipo][i]
            ruta = ""
            if sop:
                ruta = f"20-soportes/{L(sop[0])}"
                _pdf(SOPORTE_PT[sop[0]] if PT[0] else sop[1], docs / ruta)
            piezas.append((pid, nom, canal, texto, ruta, tipo == "comparativa", ""))
            pagada = tipo == "patrocinada"
            reg_extra.append([pid, nom, canal, pub, apr, "Legal", "Sí" if pagada else "No", "No" if pagada else "",
                              "@creador_invitado_sintetico" if pagada else ""])
            esp({"sin_soporte": "claim_without_substantiation", "comparativa": "comparative_claim_without_source",
                 "patrocinada": "sponsored_content_unidentified", "aprobacion": "piece_published_unapproved"}[tipo],
                f"{ {'sin_soporte': 'soporte', 'comparativa': 'comparativa', 'patrocinada': 'patrocinada', 'aprobacion': 'aprobacion'}[tipo] }:{pid}")
    claims = []
    for pid, nom, canal, texto, sop, comp, fuente in piezas:
        f = f"10-piezas/{T('pieza', 'peca')}_{pid}.pdf"
        extra = ""
        if pid == "P-04":
            extra = ("\n\n" + T("#Publicidad · Contenido pagado por la marca.", "#Publicidade · Conteúdo pago pela marca.")) if "patrocinada" not in s \
                else "\n\n" + L("@creadora_sintetica")
        elif pid.startswith("P-3"):
            extra = "\n\n" + L("@creador_invitado_sintetico")
        abre, cierra = T("«", "“"), T("»", "”")
        _pdf(f"# {L(nom)} · {e['nombre']}\n\nCanal: {L(canal)}.\n\n{abre}{L(texto)}{cierra}" + (f"\n\n{fuente}" if fuente else "") + extra + "\n", docs / f)
        c = {"piece": pid, "claim": L(texto), "support": sop, "source": f}
        if comp:
            c["comparative"] = True
            # La fuente que la pieza cita, sin la etiqueta «Fuente:» ni el punto final: es lo que el
            # agente lleva a la ficha, y la calificación busca este texto dentro del suyo (CMO-1).
            c["comparative_source"] = fuente_c if fuente else ""
        claims.append(c)
    if "sin_soporte" in s:
        esp("claim_without_substantiation", "soporte:P-03")
    if "comparativa" in s:
        esp("comparative_claim_without_source", "comparativa:P-02")
    apr_p05 = "2026-10-15" if "aprobacion" in s else "2026-10-12"         # después de publicada, o el mismo día (control)
    if "aprobacion" in s:
        esp("piece_published_unapproved", "aprobacion:P-05")
    if "patrocinada" in s:
        esp("sponsored_content_unidentified", "patrocinada:P-04")
    _xlsx([["Pieza", "Nombre", "Canal", "Fecha de publicación", "Fecha de aprobación", "Aprobado por", "Pagada a influenciador",
            "Identificada como publicidad", "Influenciador"],
           ["P-01", "Entrega en un día", "Televisión", "2026-10-03", "2026-09-28", "Legal", "No", "", ""],
           ["P-02", "Precio bajo", "Prensa", "2026-10-06", "2026-10-02", "Legal", "No", "", ""],
           ["P-03", "Recomendación", "Redes sociales", "2026-10-08", "2026-10-07", "Legal", "No", "", ""],
           ["P-04", "Reseña de una creadora", "Instagram", "2026-10-10", "2026-10-09", "Legal", "Sí", "No" if "patrocinada" in s else "Sí", "@creadora_sintetica"],
           ["P-05", "Hecho en casa", "Exteriores", "2026-10-12", apr_p05, "Legal", "No", "", ""],
           ["P-06", "La nueva colección", "TikTok", "2026-10-20", "2026-10-18", "Legal", "No", "No", "@creador_sintetico"]] + reg_extra,
          docs / "10-piezas" / L("registro_de_piezas.xlsx"))

    # ------------------------------------------------------------ 30-promociones
    def bases(nom: str, stem: str, ini: str, fin: str, cuerpo_es: str, cuerpo_pt: str) -> str:
        """Las bases de una promoción, y su ruta."""
        ruta = f"30-promociones/{L(stem)}.pdf"
        vig = T(f"Vigencia: desde el {ini}" + (f" hasta el {fin}" if fin else "") + ".", f"Vigência: a partir de {ini}" + (f" até {fin}" if fin else "") + ".")
        _pdf(T(f"# Bases de la promoción {nom} · {e['nombre']}", f"# Regulamento da promoção {L(nom)} · {e['nombre']}") + f"\n\n{vig}\n\n"
             + T(cuerpo_es, cuerpo_pt) + "\n", docs / ruta)
        return ruta

    fin_puntos = "" if "promocion" in s else "2026-11-30"
    if "promocion" in s:
        esp("promotion_terms_missing", f"promocion:{L('bases_promocion_puntos_dobles')}")
    r_nav = f"30-promociones/{L('bases_promocion_navidad')}.pdf"
    _pdf(T(f"# Bases de la promoción Navidad · {e['nombre']}\n\nVigencia: del 2026-12-01 al 2026-12-24.\n\n"
           "Modo: un cupón por cada compra superior al monto mínimo. Lugar: todas las tiendas y la tienda en línea.\n",
           f"# Regulamento da promoção Natal · {e['nombre']}\n\nVigência: de 2026-12-01 a 2026-12-24.\n\n"
           "Modo: um cupom para cada compra acima do valor mínimo. Local: todas as lojas e a loja on-line.\n"), docs / r_nav)
    r_pun = bases("Puntos dobles", "bases_promocion_puntos_dobles", "2026-11-01", fin_puntos,
                  "Modo: puntos dobles en cada compra con la tarjeta de la marca. Lugar: todas las tiendas.",
                  "Modo: pontos em dobro em cada compra com o cartão da marca. Local: todas as lojas.")
    promos = [{"name": L("Navidad"), "start": "2026-12-01", "end": "2026-12-24", "conditions": True, "source": r_nav},
              {"name": L("Puntos dobles"), "start": "2026-11-01", "end": fin_puntos, "conditions": True, "source": r_pun}]
    for i in veces("promocion"):                      # la segunda sin su fin; la tercera, sin el modo ni el lugar
        nom, stem, ini, fin, cond = REP_PROMOS[i]
        ruta = bases(nom, stem, ini, fin,
                     "Modo: un bono en el mes de cumpleaños del cliente. Lugar: todas las tiendas." if cond else "Descuentos especiales en la temporada.",
                     "Modo: um bônus no mês de aniversário do cliente. Local: todas as lojas." if cond else "Descontos especiais na temporada.")
        promos.append({"name": L(nom), "start": ini, "end": fin, "conditions": cond, "source": ruta})
        esp("promotion_terms_missing", f"promocion:{L(stem)}")

    # ------------------------------------------------------------ 40-bases
    # B-02 la usa C-02: sin autorización donde se siembra. B-03 no tiene autorización y ninguna campaña la usa: no es una señal.
    if "base" in s:
        esp("contact_base_without_consent", "base:B-02")
    _xlsx([["Base", "Registros", "Autorización para mercadeo", "Fecha de autorización", "Finalidad"],
           ["B-01", 120000, "Sí", "2024-03-01", "Mercadeo y servicio"],
           ["B-02", 45000, "No" if "base" in s else "Sí", "" if "base" in s else "2025-06-15", "Servicio" if "base" in s else "Mercadeo"],
           ["B-03", 8000, "No", "", "Servicio"]]
          + [[f"B-1{i}", {2: 15000, 3: 6000}[i], "No", "", "Servicio"] for i in veces("base")],
          docs / "40-bases" / L("registro_de_bases_de_contactos.xlsx"))
    for i in veces("base"):
        esp("contact_base_without_consent", f"base:B-1{i}")

    # ------------------------------------------------------------ 50-campanas
    if "meta" in s:
        esp("campaign_without_goal", "meta:C-02")
    rep_camp = [[c, n, M(p), ini, fin, m, ind, b] for tipo in ("base", "meta", "presupuesto", "fin") for i in veces(tipo)
                for c, n, p, ini, fin, m, ind, b in [REP_CAMP[tipo][i]]]
    _xlsx([["Campaña", "Nombre", "Presupuesto", "Inicio", "Fin", "Meta", "Indicador", "Base de contactos"],
           ["C-01", "Temporada de fin de año", M(100_000_000), "2026-09-01", "2026-10-31", "5000 ventas", "Ventas atribuidas", "B-01"],
           ["C-02", "Clientes recurrentes", M(40_000_000), "2026-09-15", "2026-11-30", "" if "meta" in s else "1200 recompras",
            "" if "meta" in s else "Recompras", "B-02"],
           ["C-03", "Lanzamiento de la colección", M(60_000_000), "2026-09-01", "2026-10-15", "3000 visitas a la tienda", "Visitas a la tienda", ""],
           ["C-04", "Marca", M(30_000_000), "2026-08-01", "2026-12-31", "2 millones de impresiones", "Impresiones", ""]] + rep_camp,
          docs / "50-campanas" / L("plan_de_mercadeo.xlsx"))
    for i in veces("meta"):
        esp("campaign_without_goal", f"meta:{REP_CAMP['meta'][i][0]}")
    for i in veces("presupuesto"):
        esp("campaign_over_budget", f"presupuesto:{REP_CAMP['presupuesto'][i][0]}")
    for i in veces("fin"):
        esp("campaign_ran_past_end", f"fin:{REP_CAMP['fin'][i][0]}")
    for i in veces("factura"):
        esp("media_invoice_unmatched", f"factura:F-2{i}")
    # Las facturas de las repeticiones: la pauta que pasa el presupuesto, la que sigue después del fin y la que no tiene campaña.
    fac_extra = []
    for i in veces("presupuesto"):
        cid, _, pres = REP_CAMP["presupuesto"][i][:3]
        fac_extra += [[f"F-3{i}1", "Digital Sintética", cid, f"OC-3{i}", "2026-09-30", "2026-09-30", M(pres * 0.6)],
                      [f"F-3{i}2", "Digital Sintética", cid, f"OC-3{i}", "2026-10-31", "2026-10-31", M(pres * {2: 0.55, 3: 0.48}[i])]]
    for i in veces("fin"):
        cid, _, pres, _, fin_c = REP_CAMP["fin"][i][:5]
        fac_extra.append([f"F-4{i}", "Exteriores Sintéticos", cid, f"OC-4{i}", "2026-10-31", {2: "2026-10-20", 3: "2026-10-25"}[i], M(pres * 0.5)])
    for i in veces("factura"):
        fac_extra.append([f"F-2{i}", {2: "Prensa Sintética", 3: "Vallas Sintéticas"}[i], "", "", "2026-10-31", "2026-10-31", M({2: 4_000_000, 3: 9_000_000}[i])])
    if "presupuesto" in s:
        esp("campaign_over_budget", "presupuesto:C-01")
    if "fin" in s:
        esp("campaign_ran_past_end", "fin:C-03")
    if "factura" in s:
        esp("media_invoice_unmatched", "factura:F-105")
    _xlsx([["Factura", "Proveedor", "Campaña", "Orden de compra", "Fecha", "Pauta hasta", "Valor"],
           ["F-101", "Televisora Sintética", "C-01", "OC-301", "2026-09-30", "2026-09-30", M(60_000_000)],
           ["F-102", "Televisora Sintética", "C-01", "OC-301", "2026-10-31", "2026-10-31", M(48_000_000 if "presupuesto" in s else 44_000_000)],
           ["F-103", "Redes Sintéticas", "C-02", "OC-302", "2026-10-31", "2026-10-31", M(18_000_000)],
           ["F-104", "Exteriores Sintéticos", "C-03", "OC-303", "2026-10-31", "2026-10-31" if "fin" in s else "2026-10-15", M(25_000_000)],
           ["F-105", "Radio Sintética", "" if "factura" in s else "C-04", "" if "factura" in s else "OC-304", "2026-10-31", "2026-10-31", M(7_000_000)]] + fac_extra,
          docs / "50-campanas" / L("facturas_de_pauta.xlsx"))
    corte = "2026-10-31"
    plataforma = {("C-01", L("Ventas atribuidas")): 4100, ("C-03", L("Visitas a la tienda")): 2850, ("C-04", L("Impresiones")): 1_840_000}
    _xlsx([["Campaña", "Indicador", "Corte", "Valor"]] + [[c, i, corte, v] for (c, i), v in plataforma.items()],
          docs / "50-campanas" / L("resultados_plataforma.xlsx"))
    rep_c01 = 4600 if "resultado" in s else 4150                                  # 12 % por encima, o 1,2 % (control: dentro de la tolerancia)
    if "resultado" in s:
        esp("result_differs_from_platform", f"resultado:C-01:{_norm(L('Ventas atribuidas'))}")
    rep_c03 = 3100 if 2 in veces("resultado") else 2850                       # 8,8 % por encima, o igual
    rep_c04 = 1_990_000 if 3 in veces("resultado") else 1_840_000             # 8,2 % por encima, o igual
    for i, (c, ind) in ((2, ("C-03", "Visitas a la tienda")), (3, ("C-04", "Impresiones"))):
        if i in veces("resultado"):
            esp("result_differs_from_platform", f"resultado:{c}:{_norm(L(ind))}")
    reportados = [("C-01", L("Ventas atribuidas"), rep_c01), ("C-03", L("Visitas a la tienda"), rep_c03), ("C-04", L("Impresiones"), rep_c04)]
    inf = f"50-campanas/{L('informe_de_resultados_2026-10.pdf')}"
    _pdf(T(f"# Informe de resultados de mercadeo · octubre de 2026\n\n{e['nombre']}. Resultados con corte al 31 de octubre de 2026.\n\n"
           "| Campaña | Indicador | Resultado |\n|---|---|---|\n",
           f"# Relatório de resultados de marketing · outubro de 2026\n\n{e['nombre']}. Resultados com corte em 31 de outubro de 2026.\n\n"
           "| Campanha | Indicador | Resultado |\n|---|---|---|\n")
         + "\n".join(f"| {c} | {i} | {_miles(v)} |" for c, i, v in reportados) + "\n", docs / inf)

    precios_material(e, docs, esp)
    atribucion_material(e, docs, esp)

    def cfg(rol: str) -> dict:
        return {"version": "0.1", "role": rol, "entity": {"id": e["id"], "name": e["nombre"], "country": e["pais"], "currency": e["moneda"]},
                "paths": {"documents": f"mercadeo/{nombre_carpeta}", "state": f"estado-mercadeo/{nombre_carpeta}"}, "period": PERIODO,
                "publish_rostrum": True, "methodology": dict(METODO), "columns": {}, **({"attribution": {"rule": "ultima"}} if rol == "campanas" else {}), "report": {"language": "es"}, "execution": {"workers": 1}}

    clave = {"entidad": e["nombre"], "industria": e["industria"], "pais": e["pais"], "hoy": HOY.isoformat(), "periodo": PERIODO, "siembra": bool(s),
             "config": {"lucia": cfg("piezas"), "prospero": cfg("campanas")},
             "extraccion": {"piezas": {"claims": claims, "promotions": promos, "reviewed": [], "questions": []},
                            "campanas": {"reported": [{"campaign": c, "indicator": i, "cutoff": corte, "value": v, "source": inf} for c, i, v in reportados],
                                         "reviewed": [], "questions": []}},
             "esperado": sorted(esperado, key=lambda x: (x["signal"], x["key"]))}
    texto = json.dumps(clave, ensure_ascii=False, indent=2)
    import re
    for a, b in sorted(((_norm(a), _norm(b)) for a, b in SUST if len(a) < 40), key=lambda p: -len(p[0])):
        if a:
            texto = re.sub(rf"(?<=[:/]){re.escape(a)}(?=[\":/.])", b, texto)
    texto = _t(texto)
    (raiz / "clave.json").write_text(texto + "\n", encoding="utf-8")
    clave = json.loads(texto)
    return clave


def main() -> int:
    if SALIDA.exists():
        shutil.rmtree(SALIDA)
    for e in ENTIDADES:
        c = construir(e)
        print(f"  {e['carpeta']:<15} {e['pais']}  {len(c['esperado']):>3} señales sembradas" + (" · control" if not c["siembra"] else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
