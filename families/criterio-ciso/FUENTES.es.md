# criterio-ciso · las fuentes

<!-- generado por scripts/familias.py; no se edita a mano, desde fuentes.json -->

Toda fuente que la familia usa para procesar, documentar o probar, con su versión, su enlace, la
fecha en que se consultó y su estado. Es la única lista: el diseño, los skills, los lectores y el
material de prueba citan la fuente por su identificador, no copian su contenido. Se edita en
[`fuentes.json`](fuentes.json); este archivo lo escribe `scripts/familias.py`.

**Estados.** *Verificada*: se consultó el texto publicado por quien la emite. *Por verificar*: se
conoce por una fuente secundaria o falta confirmar la versión vigente; no se construye nada sobre
ella hasta verificarla ([ADR 0023](../../docs/decisions/0023-la-familia-ciso.md), regla 1).

## El rol

| Id | Fuente | Versión | Enlace | Consultada | Estado | Uso |
|---|---|---|---|---|---|---|
| F-01 | O*NET · 15-1212.00 Information Security Analysts | Datos de 2026 (O*NET OnLine) | [onetonline.org](https://www.onetonline.org/link/summary/15-1212.00) | 2026-10-30 | Verificada: Se consultaron las 11 tareas de la ocupación, del Departamento de Trabajo de los Estados Unidos, que lista entre sus títulos el de Information Security Officer; la familia toma tres: documentar las políticas, los procedimientos y las pruebas de seguridad y de emergencia; vigilar el uso de los datos y regular el acceso; y planear el resguardo de la información. No se transcribe su contenido | El marco del rol de Alexis, Guillermo y Amparo (ADR 0023), con el NIST CSF 2.0 (F-02), que ordena la familia, y el NIST SP 800-61 Rev. 3 (F-04), que ordena la respuesta a incidentes |

## Los marcos

| Id | Fuente | Versión | Enlace | Consultada | Estado | Uso |
|---|---|---|---|---|---|---|
| F-02 | NIST · The NIST Cybersecurity Framework (CSF) 2.0 · NIST CSWP 29 | Publicado el 26 de febrero de 2024 | [nist.gov](https://www.nist.gov/publications/nist-cybersecurity-framework-csf-20) · [nvlpubs.nist.gov](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) | 2026-10-30 | Verificada: Se consultó la publicación de NIST: las seis funciones —Govern (GV), Identify (ID), Protect (PR), Detect (DE), Respond (RS) y Recover (RC)— y sus categorías. La familia se ordena por ellas; el motor no califica la madurez contra el marco | El orden de la familia: qué función cubre cada agente |
| F-03 | ISO/IEC 27001:2022 · Information security management systems — Requirements | La edición 3, publicada en octubre de 2022 y vigente, con su enmienda 1 de 2024 (cambios por la acción climática); reemplaza a la edición de 2013 | [iso.org](https://www.iso.org/standard/27001) | 2026-11-11 | Verificada: Se consultó la página de la norma en iso.org: su título, su edición, su estado y su enmienda. Es una norma de pago y su texto no se cita: el motor no trae sus controles, toma cada control de la declaración de aplicabilidad de la organización, con el número y el nombre que ella le da | El vocabulario de la declaración de aplicabilidad que procesa Alexis |
| F-04 | NIST · SP 800-61 Rev. 3 · Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile | Publicada el 3 de abril de 2025; reemplaza la Rev. 2 | [nist.gov](https://www.nist.gov/publications/incident-response-recommendations-and-considerations-cybersecurity-risk-management-csf) · [nvlpubs.nist.gov](https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.800-61r3.pdf) | 2026-10-30 | Verificada: La respuesta a incidentes como perfil comunitario del CSF 2.0: preparación, detección, respuesta y recuperación, con las lecciones aprendidas. Los plazos no salen de aquí: los fija la política de la organización | El orden de lo que procesa Amparo: la línea de tiempo del incidente, sus notificaciones y su revisión posterior |

## Las vulnerabilidades

| Id | Fuente | Versión | Enlace | Consultada | Estado | Uso |
|---|---|---|---|---|---|---|
| F-05 | FIRST · Common Vulnerability Scoring System v4.0 · Specification Document | CVSS 4.0, publicado el 1 de noviembre de 2023; documento versión 1.2 | [first.org](https://www.first.org/cvss/specification-document) | 2026-10-30 | Verificada: La escala cualitativa de severidad (tabla 22): ninguna 0.0, baja 0.1–3.9, media 4.0–6.9, alta 7.0–8.9 y crítica 9.0–10.0. El documento dice que su uso es opcional. El motor la usa solo cuando la exportación del escáner trae el puntaje y no la severidad | La severidad de una vulnerabilidad desde su puntaje CVSS |
| F-06 | CISA · Known Exploited Vulnerabilities Catalog · el archivo CSV | El archivo publicado al 28 de octubre de 2026, con doce columnas | [github.com/cisagov/kev-data](https://github.com/cisagov/kev-data) | 2026-10-30 | Verificada: Se verificó la cabecera del archivo en el espejo oficial de CISA (cisagov/kev-data, actualización del 28 de octubre de 2026): la columna forensicTriage es nueva respecto de versiones anteriores. El motor procesa el archivo como lo descarga la organización; nunca se conecta a internet | El lector del catálogo KEV de Guillermo |
| F-07 | CISA · Binding Operational Directive 26-04 · Prioritizing Security Updates Based on Risk | Emitida el 10 de junio de 2026; revoca y reemplaza la BOD 19-02 y la BOD 22-01 | [cisa.gov](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk) | 2026-11-11 | Verificada: Se consultó la directiva en la página de CISA: su fecha y las dos que revoca. Obliga a las agencias federales de los Estados Unidos, no a las organizaciones de la región. El motor no aplica sus plazos: toma la fecha de corrección que trae el catálogo (F-06) y los plazos de la política de la organización | El contexto de la fecha de corrección del catálogo KEV |
| F-08 | Tenable · Tenable Vulnerability Management, Findings Export Fields and Associated CSV Keys | La documentación en línea de Tenable Vulnerability Management, con su página de estados de una vulnerabilidad | [docs.tenable.com](https://docs.tenable.com/vulnerability-management/Content/Explore/export-findings-csv-keys.htm) · [Vulnerability States](https://docs.tenable.com/vulnerability-management/Content/Explore/Findings/VulnerabilityStates.htm) | 2026-10-30 | Verificada: Confirmadas las claves CSV de la exportación de hallazgos: asset.name, asset.display_ipv4_address, definition.id (Plugin ID), definition.name, definition.cve, severity —la severidad basada en el CVSS—, definition.cvss3.base_score, definition.cvss4.base_score, first_observed («la fecha en que un escaneo encontró por primera vez la vulnerabilidad en un activo»), last_seen y state. Los estados: New y Active la detectan; Fixed, «detectada en un host, pero ya no la detecta»; Resurfaced, corregida y detectada otra vez | La exportación de Tenable: Guillermo la reconoce por sus columnas, y un hallazgo en estado Fixed no cuenta como abierto |
| F-09 | Microsoft · Microsoft Defender Vulnerability Management, Export software vulnerabilities assessment per device | La página de Microsoft Learn actualizada el 24 de noviembre de 2025 | [learn.microsoft.com](https://learn.microsoft.com/en-my/defender-endpoint/api/get-assessment-software-vulnerabilities) | 2026-10-30 | Verificada: Confirmadas las propiedades de la exportación completa por dispositivo: DeviceId, DeviceName, CveId, VulnerabilitySeverityLevel, CvssScore, FirstSeenTimestamp, LastSeenTimestamp, SoftwareName, SoftwareVendor, SoftwareVersion, RecommendedSecurityUpdate y ExploitabilityLevel; por respuesta JSON paginada o por archivos JSON multilínea comprimidos con GZIP (.json.gz). La exportación lista las vulnerabilidades de cada dispositivo, no los dispositivos escaneados: un equipo sin vulnerabilidades no aparece. El estado (New, Fixed, Updated) solo está en la exportación delta, que esta versión no procesa | La exportación de Defender: Guillermo la procesa en JSON, sin calcular con ella la cobertura del inventario |

## Las identidades

| Id | Fuente | Versión | Enlace | Consultada | Estado | Uso |
|---|---|---|---|---|---|---|
| F-12 | Microsoft Learn · Download a list of users in the Microsoft Entra admin center | La documentación en línea de Microsoft Entra ID | [learn.microsoft.com](https://learn.microsoft.com/en-us/entra/identity/users/users-bulk-download) | 2026-12-12 | Verificada: Confirmados los atributos de la descarga de usuarios: userPrincipalName, displayName, objectId, userType, jobTitle, department y accountEnabled, entre otros. La descarga mejorada (en vista previa) permite exportar además «Last interactive sign-in date» y «Last non-interactive sign-in date»; una columna que sale de una propiedad compuesta se exporta como la propiedad entera, así que el último inicio de sesión llega como la propiedad signInActivity con todos sus campos. La descarga no trae el patrocinador de un invitado: el patrocinador sale del registro de invitados de la organización | La exportación de usuarios del directorio: Alexis distingue los invitados por userType Guest, descarta las cuentas con accountEnabled falso y toma el último inicio de sesión interactivo |

## La normativa de cada país

| Id | Fuente | Versión | Enlace | Consultada | Estado | Uso |
|---|---|---|---|---|---|---|
| F-10 | Brasil · Resolução CD/ANPD nº 15, de 24 de abril de 2024, Regulamento de Comunicação de Incidente de Segurança, artículos 6º y 9º | El texto publicado en el Diário Oficial da União el 26 de abril de 2024 (edição 81, seção 1, p. 114), el que trajo José Francisco Ñáñez | [bibliotecadigital.mj.gov.br](https://bibliotecadigital.mj.gov.br/bitstream/1/12879/2/RES_ANPD_2024_15.html) · [gov.br/anpd](https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd) | 2026-11-16 | Verificada: Artículo 6º: la comunicación del incidente de seguridad a la ANPD la hace el controlador «no prazo de três dias úteis», contado desde que conoce que el incidente afectó datos personales (§ 1º), salvo un plazo distinto en una legislación específica. Artículo 9º: la comunicación a los titulares, en el mismo plazo de tres días hábiles. El reglamento desarrolla el artículo 48 de la Ley 13.709/2018 (LGPD). El motor mide los días hábiles desde la detección que registra la ficha: si la entidad conoció la afectación de datos personales después, la ficha registra esa fecha | El plazo en días hábiles de la notificación a la ANPD y a los titulares en la matriz de notificaciones de una entidad de Brasil |
| F-11 | Brasil · Resolução CMN nº 4.893, de 26 de fevereiro de 2021, política de segurança cibernética, artículos 10, 15 y 20 | El texto original de la resolución, el que trajo José Francisco Ñáñez; la traducción al inglés la publica el Banco Central do Brasil | [bcb.gov.br](https://www.bcb.gov.br/content/about/legislation_norms_docs/CMN_Resolution_No_4,893_2021.pdf) | 2026-11-16 | Verificada: Artículo 20, III: los procedimientos de continuidad contemplan «a comunicação tempestiva ao Banco Central do Brasil» de los incidentes relevantes y de las interrupciones de servicios relevantes que configuren una situación de crisis; la resolución no fija un plazo en horas, así que la matriz toma el de la política de la entidad. Artículo 15, § 2º: la contratación de servicios relevantes de procesamiento, almacenamiento de datos o nube se comunica al Banco Central hasta diez días después de contratarlos. Artículo 10: la política y el plan de respuesta a incidentes se revisan al menos una vez al año. Es el texto original: entre los normativos del Banco Central aparece un voto del CMN de diciembre de 2025 sobre la materia, así que antes del primer uso sobre documentación real se confirma el texto vigente | El destinatario Banco Central do Brasil y su base normativa en la matriz de notificaciones de una entidad financiera de Brasil |

## Los campos que procesa el motor

Cada campo de factura que lee `finanzas.py` está aquí con su identificador en la fuente. La
puerta falla si el motor usa uno que no está, o uno por verificar.

**F-06 · CISA · Known Exploited Vulnerabilities Catalog · el archivo CSV**

| Id | Campo | Estado |
|---|---|---|
| cveID | El identificador CVE de la vulnerabilidad | Verificado |
| vendorProject | El fabricante o el proyecto | Verificado |
| product | El producto | Verificado |
| vulnerabilityName | El nombre de la vulnerabilidad | Verificado |
| dateAdded | La fecha en que entró al catálogo | Verificado |
| shortDescription | La descripción | Verificado |
| requiredAction | La acción requerida | Verificado |
| dueDate | La fecha de corrección | Verificado |
| knownRansomwareCampaignUse | Si se conoce su uso en campañas de ransomware: Known o Unknown | Verificado |
| forensicTriage | Si pide triaje forense: Yes o No | Verificado |
| notes | Las notas y sus enlaces | Verificado |
| cwes | Las debilidades CWE | Verificado |

**F-08 · Tenable · Tenable Vulnerability Management, Findings Export Fields and Associated CSV Keys**

| Id | Campo | Estado |
|---|---|---|
| TVM-ASSET | asset.name · Asset Name | Verificado |
| TVM-IPV4 | asset.display_ipv4_address · IPv4 Address | Verificado |
| TVM-PLUGIN | definition.id · Plugin ID | Verificado |
| TVM-NOMBRE | definition.name · Plugin Name | Verificado |
| TVM-CVE | definition.cve · CVE | Verificado |
| TVM-SEVERIDAD | severity · Severity, la severidad basada en el CVSS | Verificado |
| TVM-CVSS3 | definition.cvss3.base_score · CVSSv3 Base Score | Verificado |
| TVM-CVSS4 | definition.cvss4.base_score · CVSSv4 Base Score | Verificado |
| TVM-PRIMERA | first_observed · First Seen, la fecha en que un escaneo la encontró por primera vez en el activo | Verificado |
| TVM-ULTIMA | last_seen · Last Seen | Verificado |
| TVM-ESTADO | state · State: New, Active, Resurfaced o Fixed —detectada antes y ya no— | Verificado |

**F-09 · Microsoft · Microsoft Defender Vulnerability Management, Export software vulnerabilities assessment per device**

| Id | Campo | Estado |
|---|---|---|
| MDVM-DEVICE | DeviceName · el nombre del dispositivo (con DeviceId) | Verificado |
| MDVM-CVE | CveId | Verificado |
| MDVM-SEVERIDAD | VulnerabilitySeverityLevel | Verificado |
| MDVM-CVSS | CvssScore | Verificado |
| MDVM-PRIMERA | FirstSeenTimestamp | Verificado |
| MDVM-ULTIMA | LastSeenTimestamp | Verificado |
| MDVM-SOFTWARE | SoftwareName, SoftwareVendor y SoftwareVersion | Verificado |
| MDVM-ARCHIVOS | la exportación por archivos: JSON multilínea comprimido con GZIP (.json.gz) | Verificado |

## Cifras de terceros

| Id | Cifra | Fuente | Año | Muestra | Estado |
|---|---|---|---|---|---|
| C-01 | **31 %** de las brechas empezaron por la explotación de una vulnerabilidad: es la primera vía de entrada, por delante del abuso de credenciales (13 %) | [Verizon, 2026 Data Breach Investigations Report, resumen ejecutivo](https://www.verizon.com/business/resources/executivebriefs/2026-dbir-executive-summary.pdf) | 2026 | Más de 31.000 incidentes reales, de ellos más de 22.000 brechas confirmadas, de octubre de 2024 a noviembre de 2025 | Verificada: Verificada contra el resumen ejecutivo publicado por Verizon el 30 de octubre de 2026 |
| C-02 | **26 %** de las vulnerabilidades del catálogo KEV de CISA quedaron corregidas por completo en 2025, frente al 38 % del año anterior; la mediana para corregirlas subió a 43 días | [Verizon, 2026 Data Breach Investigations Report, resumen ejecutivo](https://www.verizon.com/business/resources/executivebriefs/2026-dbir-executive-summary.pdf) | 2026 | Las organizaciones del conjunto de datos del informe, de octubre de 2024 a noviembre de 2025 | Verificada: Verificada contra el resumen ejecutivo publicado por Verizon el 30 de octubre de 2026 |
| C-03 | **48 %** de las brechas involucraron a un tercero, un 60 % más que en el informe anterior | [Verizon, 2026 Data Breach Investigations Report, resumen ejecutivo](https://www.verizon.com/business/resources/executivebriefs/2026-dbir-executive-summary.pdf) | 2026 | Más de 22.000 brechas confirmadas, de octubre de 2024 a noviembre de 2025 | Verificada: Verificada contra el resumen ejecutivo publicado por Verizon el 30 de octubre de 2026 |

## Cómo se agrega una fuente

1. Se agrega en `fuentes.json` con el siguiente identificador libre —F-NN para fuentes técnicas
   y normativas, C-NN para cifras de terceros— y la fila entera: versión, enlace al emisor, fecha
   de consulta, estado y uso. Después se corre `python3 scripts/familias.py`.
2. Un campo de factura que procese el motor va en la lista de campos de su fuente, con su
   identificador en el anexo; la puerta falla si el motor usa uno que no está verificado.
3. Mientras diga «por verificar», nada se construye sobre ella: la puerta falla si un comando
   la cita.
4. Cuando una fuente cambia de versión, se agrega la nueva fila y la anterior se marca como
   reemplazada, sin borrarla: el material de prueba generado con ella sigue citándola.
