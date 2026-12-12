---
name: security-intake
description: "Which documents the CISO family processes, where each one goes, which tables the engine processes directly, what the agent extracts to the record and what is never opened. Use it when going through an entity's security folder, when receiving evidence, a scanner export, an incident report or a test, when explaining where a file goes or when a table does not bring the expected columns. Security document intake, folder structure. Ingreso de documentos de seguridad, estructura de carpetas."
---
<!-- COPIA · la fuente es plugins/criterio-security/skills/security-intake/. La escribe scripts/sincronizar.py y no se edita aquí. -->

# Information security documents

## Two kinds of document, two ways of processing them

**The engine processes the tables directly.** The statement of applicability, the systems table, the third-party register, the asset inventory, the notification matrix, the continuity calendar, the risk register, each scanner export, the KEV catalog, the remediation tracker, the exceptions register, the access review as a table —one row per account, with its decision and the date it was executed— and the list of scanned assets arrive as `.csv` or `.xlsx`. A revocation or a change without an execution date is a signal; the list of scanned assets (`activos-escaneados` in the name) says which asset was scanned even if it had no findings. None of that is transcribed or summarized: `seguridad.py` processes it with its source row, which is the citation.

**What only a written document brings, the agent extracts to the record.** A control's evidence, a system's access review, a third party's assessment —Alexis, with **control-evidence-record**—; the policy with its deadlines —Guillermo and Amparo, in their setup—; an incident's report with its timeline and its notifications, its post-incident review and each continuity test —Amparo, with **incident-record** and **continuity-record**—. It is converted with `seguridad.py convertir` and recorded with its citation. The code does not invent or infer it.

## What is never opened

**Credentials, keys and backups.** A `.pem`, a `.key`, a `.pfx`, a `.kdbx`, a `.ovpn`, a database dump, a compressed archive or a file whose name says it is a password or a secret. `seguridad.py excluidos` lists them with their reason; the agent does not open them with Read or in any other way, and the report says what it excluded. If the person left them in the folder, suggest taking them out: the evidence folder is not a place for secrets.

## A table's columns

The engine recognizes the columns by their name and by their most common variants:

| Table | File, by how its name starts | Columns it needs | Optional | In `columns` |
|---|---|---|---|---|
| The statement of applicability | `00-referencia/declaracion`, `soa` or `aplicabilidad` | `control`, `aplicable` | `nombre`, `estado`, `responsable`, `periodicidad` | `soa` |
| The systems | `00-referencia/sistemas` | `sistema`, `revision_dias` (how many days apart its access is reviewed) | `criticidad`, `responsable` | `systems` |
| The third parties | `00-referencia/terceros` | `tercero`, `evaluacion_dias` | `critico` (yes or no), `servicio` | `third_parties` |
| The asset inventory | `00-referencia/inventario` or `activos` | `activo` | `alcance` (yes or no), `criticidad`, `responsable`, `tipo`, `producto`, `version` | `assets` |
| The notification matrix | `00-referencia/matriz-notificaciones` | `destinatario`, `cuando`, `plazo_horas` | `norma` | `notifications` |
| The continuity calendar | `00-referencia/calendario` | `prueba`, `tipo` (continuity, recovery or restore), `frecuencia_dias` | `sistema`, `responsable` | `calendar` |
| The risk register | `40-riesgos/registro-riesgos` | `riesgo`, `decision`, `revision` (the review date) | `descripcion`, `aceptado_por` | `risks` |
| The tracker | `60-remediacion/seguimiento` | `activo`, `vulnerabilidad`, `estado` | `fecha_cierre`, `ticket` | `tracker` |
| The exceptions | `60-remediacion/excepciones` | `vulnerabilidad`, `vence` | `activo` (empty means all), `aprobada_por` | `exceptions` |

The scanner exports and the KEV catalog, in **scanner-exports**. When a table names a column differently, the engine says which one is missing. **Do not guess**: ask the person what it is called and record it in the configuration's `columns`, per table. Dates arrive in ISO, `dd/mm/yyyy` or as an Excel serial number; the periodicity, in days or in words —monthly, quarterly, half-yearly, yearly—.

## The recommended structure

<!-- ciso:intake · generado por scripts/familias.py; no se edita a mano -->
Recommended, not mandatory: the engine processes the folder as it is, and the inventory says which file is out of place and where it would go (ADR 0007). The reference has a single place, `00-referencia/`, and the three agents use it: Alexis processes the controls, Guillermo the vulnerabilities and Amparo the incidents and the tests.

One folder per entity, with its tax id at the start of the name. Inside it, the policies and reference registers, each control's evidence, the access reviews, the third-party assessments, the risk register, the scanner exports, the remediation, the incidents, their reviews and the continuity tests. Never credentials, keys or backups: the engine excludes them.

```
seguridad/
└── <entidad>/
    ├── 00-referencia/
    ├── 10-controles/
    ├── 20-accesos/
    ├── 30-terceros/
    ├── 40-riesgos/
    ├── 50-escaneos/
    ├── 60-remediacion/
    ├── 70-incidentes/
    ├── 80-revisiones/
    └── 90-continuidad/
estado-seguridad/
```

**`<entidad>/`** · What the organisation keeps for all of its information security

| Folder | What goes in | Agent |
|---|---|---|
| `00-referencia/` | The policies —security, vulnerability management and incident response—, the statement of applicability, the systems table, the third-party register, the asset inventory, the notification matrix and the continuity calendar | Alexis, Guillermo, Amparo |
| `10-controles/` | Each control's evidence, with the control number at the start of the name and the period it covers: the report, log, screenshot or minutes that show the control operated, and the register of control exceptions | Alexis |
| `20-accesos/` | Each system's access reviews, with the system and the date in the name; the directory's user export, the guest register and the payment authority matrix; third parties' remote access and the AI agents | Alexis |
| `30-terceros/` | Each third party's security assessments: the questionnaire, report or attestation it delivered, with its date | Alexis |
| `40-riesgos/` | The risk register, with the decision on each risk, who accepted it and until when, and each acceptance's document | Alexis |
| `50-escaneos/` | The vulnerability scanner's exports, in CSV or Excel, with the scan date in the name, and CISA's KEV catalog as downloaded | Guillermo |
| `60-remediacion/` | The remediation tracker —each vulnerability with its status and closing date— and the exceptions register with its approval and expiry; `pentest` with penetration test findings and their retest | Guillermo |
| `70-incidentes/` | Each incident's report, with its timeline —detection, containment and closure— and every notification made, with its record | Amparo |
| `80-revisiones/` | Each incident's post-incident review: the lessons learned and the actions that come out of them | Amparo |
| `90-continuidad/` | The report of each test of the continuity plan, of the recovery plan and of each backup restore, with its date and its result; `bia` with each system's RPO and `respaldos` with the backup tool's log | Amparo |

**`estado-seguridad/`** · What Alexis, Guillermo and Amparo write: the configuration, each period's record, the reports and the indexes. No person edits it, and no agent writes anywhere else.
<!-- /ciso:intake -->
