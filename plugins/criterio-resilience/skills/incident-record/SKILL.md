---
name: incident-record
description: "How an incident is recorded in Amparo's period record: its severity, detection, containment and closure with their time, personal data and affected customers, each notification with its recipient, its time and its record, and its post-incident review. Use it when processing `70-incidentes/` or `80-revisiones/`. Incident timeline, notifications, post-incident review. Línea de tiempo del incidente, notificaciones, revisión posterior."
---

# Amparo's period record: the incidents

One record per period, in `<estado>/resiliencia/<YYYY-MM>/ficha.json`. The notification matrix and the calendar are not copied here: the engine processes them. The timeline's order follows NIST SP 800-61 Rev. 3 incident response (F-04); the deadlines are those of the organization's policy.

```json
{
  "incidents": [
    {"id": "INC-0412", "title": "Ransomware on a file server", "severity": "crítica",
     "detected_at": "2026-09-14T08:20", "contained_at": "2026-09-14T15:05", "closed_on": "2026-09-22",
     "personal_data": true, "customers_affected": false,
     "notifications": [
       {"to": "Superintendencia Financiera", "at": "2026-09-15T06:10",
        "source": "70-incidentes/INC-0412_notificacion-superintendencia.pdf"}
     ],
     "source": "70-incidentes/INC-0412_informe.docx, section 2"}
  ],
  "reviews": [{"incident": "INC-0412", "date": "2026-09-30", "source": "80-revisiones/INC-0412_lecciones.pdf"}],
  "tests": [],
  "reviewed": [],
  "questions": []
}
```

## How each one is decided

- **`id`**: the incident's code as the report writes it, the same one the file name starts with.
- **`severity`**: the one the report assigned, in the policy's vocabulary: crítica, alta, media or baja (critical, high, medium or low). If the report does not state it, it goes as a question; **the agent does not assign it**.
- **`detected_at`**, **`contained_at`**: date and time, `YYYY-MM-DDTHH:MM`, as the report's timeline states them. Detection is when the organization learned of the incident, not when the attack started. If no containment is recorded, it is left empty: the engine counts it.
- **`closed_on`**: the day the report treats the incident as closed.
- **`personal_data`**, **`customers_affected`**: what the report states. If it does not, `null` and a question.
- **`notifications`**: one per record of it —the filing number, the email sent, the acknowledgment— with its recipient, its time and its file. A notification the report mentions and for which there is no record goes with the report's citation and the time it states. If neither the record nor the report states the time, it goes without `at`: the engine says the deadline cannot be checked, instead of treating it as not done.
- **`first_evidence_at`** and **`first_evidence_source`**: the first evidence of the intrusion that the report or the forensic analysis gives —the attacker's first trace—, with its date (and time if it brings one) and its file. It is not the detection: it is since when the attacker was inside. If no one established it, it does not go.
- **`data_exfiltrated`** and **`exfiltration_scope`**: if the report says data was extracted, `true`, and its scope as the organization determined it: `{"categories": [...], "records": N, "source": ...}`. What has not been determined yet stays empty: it is not estimated.
- **`extortion`**: if there was a dated threat to publish the data, `{"deadline": "YYYY-MM-DD", "source": ...}`, with the record of the threat. And **`crisis_decision`**: the crisis committee's decision on that threat, `{"date", "by", "source"}`, only if minutes record it. What was decided is neither recorded nor commented on.
- **`restricted_services`**: the services restricted or shut down on purpose to contain, with the name the continuity calendar gives them.
- **`reviews`**: the post-incident review —the lessons learned— with its date and its file.
- **`reviewed`**: what was looked at and does not go —a draft, a document that is not about an incident—, with its file and its reason. That way the engine does not ask for it again. **What the engine excludes —credentials, keys and backups— does not go here**: it was not looked at, and `seguridad.py excluidos` already lists it, which is what the report cites (CISO-3).

## What never goes

- An indicator of compromise, a password, a key or an affected person's personal data.
- A time the document does not state.
- An opinion on who responded well or badly.
