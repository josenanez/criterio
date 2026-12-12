# /criterio-finance:close-scan 

The close-scan for Banco Andino, period 2026-09, is done and the run is recorded as `2026-10-06-close-scan-1`. The engine's report lists 11 signals.

The engine doesn't say which of the 11 are new compared with the previous run. The previous run was finance-setup, and I didn't claim any as new.

- **Terms:** the current terms were already accepted, so nothing blocked the run. Banco Andino has a single entity configured, so I used it.
- **Inventory:** 76 files are new. None changed, none were deleted and none are out of place. I moved nothing.
- **Extraction:** I converted the close-status email, four PDF supports (C-01, C-03, C-04, C-05) and the audit table with its three Word answers. Nothing needed extracting to the record: the declared status ("en curso", Sofía León, 2026-10-05) was already there.
- **Honduras step:** it doesn't apply to a Colombian entity.

The 11 signals, as listed in the report:
- **ACH interface (2):** batch ACH-0928 is posted twice for 1.890.000,00, and batch ACH-0925 (1.630.000,00) is not posted.
- **Trial balance (3):** debits and credits differ by 5.000,00, and account 5305 doesn't tie to the ledger (two signals).
- **Checklist (1):** C-02 (bank reconciliations) is marked done with no support document.
- **Bank andino-1101 (3):**
  - Outstanding check CH-0450 for -3.000.000,00 has been open 72 days. It appears as two signals: one unreconciled item and one aged item.
  - An unrecorded debit note of -400.000,00 dated 2026-09-30.
- **Account 2905:** an unidentified deposit of 330.000,00 has been open 78 days.
- **Invoice SETP99000104:** the VAT in the XML is 1.662.500,00 and in the books 1.663.500,00.

The report is in `estado-finanzas/900123456-banco-andino/cierre/2026-09/reporte-close-scan.md`. What I showed is saved in `corridas/salida-close-scan.md`.