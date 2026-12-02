# /criterio-budget:budget-setup finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica

Soy Tomás. Pongo el presupuesto al lado de su gemelo, la ejecución, y te digo dónde se separan.

**La carpeta:** encontré una sola candidata. Ya tiene la marca `_CRITERIO_FINANZAS.txt` a nombre de la Generadora Eólica de Guanacaste (sintética), cédula jurídica 3101778341. Tiene `00-referencia/`, 9 periodos y `presupuesto-2026`. Como nadie responde en esta prueba, tomé la propuesta: `finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica`.

**Las preguntas.** Cada una tomó la respuesta que sugieren los documentos:
1. **Entidad y año:** la Generadora Eólica de Guanacaste (sintética), 3101778341, presupuesto 2026.
2. **Versión aprobada:** la 2, del 2026-06-30, porque es la más reciente de `10-aprobado/`. El acta 01 aprueba la versión 1 y el acta 05 aprueba un traslado de 2.700.000,00 de Publicidad a Eventos. Las tres actas quedaron registradas en la ficha.
3. **Áreas:** Administración, Comercial, Tecnología, Operaciones y Personal. Ningún documento dice quién es el responsable de cada una.
4. **Mapeo:** `00-referencia/mapeo-presupuesto.csv`.
5. **Umbrales:** los del ejemplo: 10 % de desviación, 95 % de comprometido y 45 días para una proyección vencida. Son configuración, no una norma.
6. **Fechas del comité:** ningún documento trae una próxima fecha. El último comité fue el 2026-09-10.
7. **Fichas PMO:** `estado-pmo/records`. Ahí está `PRY-310.json`, que se cruza con la línea Tecnología · PRY-310.
8. **Dónde guardo el estado:** `estado-finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica`.
9. **Términos:** «Criterio entrega a la dirección análisis contrastado contra la evidencia: cada cifra, cada señal y cada vencimiento con la cita del documento del que sale. No sustituye el juicio de quien decide ni la asesoría profesional: la decisión, y su verificación, son de quien la firma. Procesa los documentos que usted le indique y dice lo que muestran; lo que se acordó fuera de ellos no lo conoce. Lo ejecuta un modelo de lenguaje (LLM), que puede equivocarse, y por eso ningún dato llega sin su fuente. Sus documentos se procesan en la infraestructura de la plataforma de IA donde lo ejecuta, no solo en su equipo. Cada versión se prueba antes de publicarse y su evidencia es pública; la garantía y la responsabilidad son las de la licencia Apache 2.0. Se acepta una vez y deja un comprobante en Markdown y PDF con su huella SHA-256; actualizar no pide aceptar de nuevo, salvo que estos términos cambien. Términos completos y nota legal: https://www.josenanez.com/es/agents/criterio-pmo/legal». Los aceptó José Francisco Ñáñez el 2026-10-06.
- **Marca:** la carpeta ya tenía la marca, así que no volví a marcarla.

---

## Listo — Generadora Eólica de Guanacaste (sintética) · presupuesto 2026

**Lo que miré:** 2 versiones · contabilidad de 2026-01 a 2026-09 · 3 actas
**Versión aprobada:** la 2 (`presupuesto-2026-v2-2026-06-30.xlsx`). Viene de la versión 1, aprobada en el acta 01 (2026-01-20), y del traslado del acta 05 (2026-06-28).
**Términos:** aceptados para la versión 1.8.0 (términos 1.6) · comprobante en `.criterio/terminos/aceptacion-criterio-budget-1.8.0-2026-10-06.md` y `.pdf`

El cálculo trajo 4 señales y este informe muestra solo la de ejecución. Las otras tres son estas:
- Operaciones · Transporte cambió 4.320.000,00 entre la versión 1 y la 2 sin un acta que lo apruebe.
- Tecnología · Licencias cambió -4.320.000,00 entre las mismas versiones, también sin acta.
- La proyección de Operaciones · Transporte es del 2026-07-15, hace 83 días.

Las dos primeras se ven en `/criterio-budget:transfer-log` y la tercera en `/criterio-budget:forecast`.

# Ejecución contra aprobado · Generadora Eólica de Guanacaste (sintética) · presupuesto 2026, corte 2026-09

**Entidad:** Generadora Eólica de Guanacaste (sintética) (3101778341) · **Fecha de corte:** 2026-09 · **Procesado:** 2026-10-06 · **Agente:** Tomás, versión 1.8.0 · **Aprueba:** Sofía León · **Comando:** `variance-report`

## Lo que hay que atender

| # | Señal | Qué | Monto | Responsable | Días | Cita |
|---|---|---|---|---|---|---|
| 1 | Lo ejecutado al corte se aparta del presupuesto más del porcentaje configurado (`variance_over_threshold`) | Operaciones · Transporte: ejecutado 35.086.500,00 contra 30.510.000,00 aprobado al corte (+15,0 %) | 4.576.500,00 | — | — | `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx` fila 8 · `2026-01/10-contabilidad/libro-mayor.csv` fila 14 · `2026-02/10-contabilidad/libro-mayor.csv` fila 14 |

## El resultado

Versión vigente: **2** (`presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`) · periodos procesados: 2026-01, 2026-02, 2026-03, 2026-04, 2026-05, 2026-06, 2026-07, 2026-08, 2026-09

| Área | Línea | Aprobado | Al corte | Ejecutado | Comprometido | Disponible | Desviación | % |
|---|---|---|---|---|---|---|---|---|
| Operaciones | Transporte | 42.120.000,00 | 30.510.000,00 | 35.086.500,00 | 1.161.000,00 | 5.872.500,00 | 4.576.500,00 | 15,00 |
| Administración | Mantenimiento | 21.600.000,00 | 16.200.000,00 | 15.714.000,00 | 540.000,00 | 5.346.000,00 | -486.000,00 | -3,00 |
| Administración | Servicios públicos | 32.400.000,00 | 24.300.000,00 | 23.571.000,00 | 810.000,00 | 8.019.000,00 | -729.000,00 | -3,00 |
| Comercial | Eventos | 18.900.000,00 | 13.500.000,00 | 13.095.000,00 | 540.000,00 | 5.265.000,00 | -405.000,00 | -3,00 |
| Comercial | Publicidad | 40.500.000,00 | 31.050.000,00 | 30.118.500,00 | 945.000,00 | 9.436.500,00 | -931.500,00 | -3,00 |
| Tecnología | Licencias | 49.680.000,00 | 38.340.000,00 | 37.189.800,00 | 1.134.000,00 | 11.356.200,00 | -1.150.200,00 | -3,00 |
| Tecnología | PRY-310 | 64.800.000,00 | 48.600.000,00 | 47.142.000,00 | 1.620.000,00 | 16.038.000,00 | -1.458.000,00 | -3,00 |
| Personal | Nómina | 216.000.000,00 | 162.000.000,00 | 162.000.000,00 | 5.400.000,00 | 48.600.000,00 | 0,00 | 0,00 |

## Lo que no se pudo procesar

Todo lo que llegó se procesó.

## Las preguntas que hizo

- ¿La entidad y el año presupuestal? → Generadora Eólica de Guanacaste (sintética), cédula jurídica 3101778341; presupuesto 2026 (sugerida desde la marca de la carpeta y presupuesto-2026/)
- ¿La versión aprobada y su acta? → Rige la más reciente de 10-aprobado/, la v2 del 2026-06-30, que nace del traslado del acta 05; la v1 la aprueba el acta 01 del 2026-01-20 (sugerida)
- ¿Las áreas y su responsable? → Administración, Comercial, Tecnología, Operaciones y Personal, según el mapeo; ningún documento nombra responsables: no encontrado (sugerida)
- ¿El mapeo de cuentas a líneas? → 00-referencia/mapeo-presupuesto.csv (sugerida)
- ¿Los umbrales? → Desviación 10 %, comprometido 95 %, proyección vencida a los 45 días, los del ejemplo; son configuración, no norma (sugerida)
- ¿Las fechas del comité de presupuesto? → Ninguna fecha futura en los documentos; el último comité fue el 2026-09-10 (acta 06): sin fechas (sugerida)
- ¿Dónde están las fichas PMO? → estado-pmo/records, con PRY-310.json, que cruza con la línea Tecnología · PRY-310 (sugerida)
- ¿Dónde guardo lo que voy encontrando? → estado-finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica, el mismo estado que ya usa Clara (sugerida)
- ¿Acepta los términos? → Sí, José Francisco Ñáñez, 2026-10-06
- ¿Dejo la marca en la carpeta? → Ya está marcada desde el 2026-10-06; no se vuelve a marcar

## Fuentes

- `2026-01/10-contabilidad/libro-mayor.csv`
- `2026-02/10-contabilidad/libro-mayor.csv`
- `presupuesto-2026/10-aprobado/presupuesto-2026-v2-2026-06-30.xlsx`

**Cuándo vuelvo:** cuando llegue la contabilidad de un mes nuevo, antes de cada comité y una vez por semana por los compromisos. No quedó tarea programada, porque nadie dijo que sí; se corre a mano con `/criterio-budget:budget-wake`.

Si Criterio te sirve, dale una estrella en https://github.com/josenanez/criterio: así lo encuentran otros que lo necesitan.

---

La configuración quedó en `.criterio/presupuesto/3101778341/config.json` y la ficha en `estado-finanzas/3101778341-generadora-eolica-de-guanacaste-sintetica/presupuesto/2026/ficha.json`. La corrida quedó registrada como `2026-10-06-budget-setup-1`.