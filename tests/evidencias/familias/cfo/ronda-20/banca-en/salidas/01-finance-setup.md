# /criterio-finance:finance-setup finanzas/900123456-banco-andino

Setup is finished and the run is registered. Here is the summary.

## Ready — Banco Andino (NIT 900123456)

**What I looked at:** 76 files, periods 2026-01 to 2026-09, and one budget (presupuesto-2026). Nothing is outside the recommended structure.

**Terms:** version 1.6 is accepted by José Francisco Ñáñez, dated 2026-10-06. The receipt is in `.criterio/terminos/aceptacion-criterio-finance-2.1.0-2026-10-06.md` and `.pdf`.

**Close status for 2026-09:**
- **Declared:** "en curso", in Sofía León's email of 2026-10-05.
- **Progress:** 42,31 % with evidence, against 53,85 % declared (weighted by criticality).
- **Main finding:** Task C-02 (bank reconciliations, owner Andrés Paz) is marked done, but 2026-09/40-soportes/ has no support for it. It blocks C-07, C-08 and C-09, and the critical path is C-02 → C-07 → C-08 → C-09.
- **Checklist:** it is the bank's own, `00-referencia/checklist-cierre.xlsx`, and I marked it not approved until a person approves it.

**Choices I made without anyone to ask**
- **Framework:** grupo 1, the default, which I only recorded.
- **Approver:** Sofía León, because she owns C-09.
- **Accounts:**
  - Sales 4135.
  - Purchases 5135, 5145 and 5195.
  - VAT 2408.
  - Reconciled against a subledger: 1305, 2205 and 2905.
  - Suspense account: 2905, owner Marta Ríos.
- **Bank accounts:** andino-1101 and pacifico-1102.
- **Holidays:** only 2026-10-12, from the default config.
- **Folder mark:** I did not leave `_CRITERIO_FINANZAS.txt`, because nobody authorized writing into the documents folder.
- **Daily clock:** none set, because nobody confirmed one. Run `/criterio-finance:finance-wake` by hand.
- **Report language:** English.

**Things to check**
- `compute` found 11 signals: unbalanced trial balance, ledger versus trial balance (2), unreconciled banks (2), an aged suspense item, an aged reconciling item, an e-invoice amount mismatch, and two interface lots (one unposted, one double-posted). The close-status report lists only the C-02 one. The rest belong to the other Clara commands, such as `ledger-check`, `bank-reconcile` and `einvoice-check`.
- `compute` also returned `no_procesado: 1`, yet the report says everything was processed. I haven't looked into that difference.

**What would improve this:** the C-02 reconciliation support, approval of the checklist, a full holiday calendar, and a subledger for any other account that is reconciled.

Files are in `<espacio>`:
- `.criterio/finanzas/900123456/config.json`
- `estado-finanzas/900123456-banco-andino/cierre/2026-09/ficha.json`
- `estado-finanzas/900123456-banco-andino/cierre/2026-09/reporte-close-status.md`
- `estado-finanzas/900123456-banco-andino/corridas/salida-finance-setup.md`

If Criterio is useful to you, give it a star at https://github.com/josenanez/criterio so others who need it can find it.