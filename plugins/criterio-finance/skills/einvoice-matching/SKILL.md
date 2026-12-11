---
name: einvoice-matching
description: "How each registered country's electronic invoice is processed —DIAN, SRI, SUNAT, SII, SAT, NF-e, ARCA, Panama's DGI, FEL, Costa Rica's Hacienda voucher, Honduras's invoice with its CAI and SIFEN's electronic document— and how it is matched against the books: the fields processed and their source, the matching rules, duplicates and what stays without a tax opinion. Use it when checking the period's invoices, explaining why an invoice does not match or when a document could not be processed. E-invoicing, DIAN, SRI, SUNAT, CUFE, access key, CAI, CDC, timbrado. Factura electrónica, clave de acceso."
---

# Electronic invoices against the books

## What is processed

Each XML in `<YYYY-MM>/30-facturacion/emitidas/` and `recibidas/`. The engine processes only fields verified in the official source, cited by their identifier in `families/criterio-cfo/FUENTES.es.md`:

- **Colombia (F-01, DIAN technical annex 1.9):** invoice (`Invoice`) and credit note (`CreditNote`), standalone or inside their `AttachedDocument` container (6.4). Number (FAD05, CAD05), CUFE or CUDE (FAD06, CAD06), date (FAD09, CAD09), tax ID of the issuer and of the buyer (FAJ21, FAK21), taxable base (FAU04), VAT —tax 01— (FAS02, FAS16) and total (FAU14); from the credit note, the invoice it corrects (CBG03, CBG04).
- **Ecuador (F-04 and F-09, SRI technical sheet):** the voucher standalone or inside its authorization response (7.2.3). The access key is validated in full —49 digits, its composition and the modulo 11 check digit (table 1)— and checked against the voucher. From the invoice (01), the date, the buyer, the base (`totalSinImpuestos`) and the VAT (`totalImpuesto` with code 2) are processed. **The other types are identified by the access key and their amounts are not matched in this version**, because the amount fields of their format are not verified (F-09).
- **Peru (F-13, SUNAT's UBL 2.1 electronic invoice guide):** the invoice (`Invoice`, type 01), which carries no key like the CUFE: it is identified by the issuer's RUC, its type, its series and its number (`cbc:ID`, `F###-NNNNNNNN`). Date (`IssueDate`), the issuer's RUC and the buyer's document (`PartyTaxScheme/CompanyID`, or `PartyIdentification/ID` when the issuer puts it there), sale value (`LineExtensionAmount`), IGV —tax 1000 of catalog 05— and total (`PayableAmount`). The credit note is identified and its amounts are not matched in this version.
- **Chile (F-16, SII's electronic tax document format, version 2.5):** the DTE, standalone, inside its `Documento` or in a submission: the reader looks for its `Encabezado`. It carries no key like the CUFE: it is identified by the issuer's RUT, the type and the folio. Type (`IdDoc/TipoDTE`, 33 is an invoice), folio (`IdDoc/Folio`), date (`IdDoc/FchEmis`), RUT of the issuer and of the customer with their check digit (`Emisor/RUTEmisor`, `Receptor/RUTRecep`), net (`Totales/MntNeto`), VAT (`Totales/IVA`) and total (`Totales/MntTotal`), in whole pesos. The other types are identified and their amounts are not matched in this version.
- **Mexico (F-19, SAT's CFDI 4.0 filling guide):** the `cfdi:Comprobante` version 4.0. Series and folio are for internal control and optional: it is identified by the issuer's RFC, the series and the folio, and without them by the issuer, the date and the total. Date (`@Fecha`), RFC of the issuer and of the receiver (`Emisor/@Rfc`, `Receptor/@Rfc`), subtotal (`@SubTotal`), VAT —the transfer with `@Impuesto` 002 in the voucher's `Impuestos` node— and total (`@Total`). Only the income voucher (`I`) matches amounts; the outflow voucher (`E`) is identified. The fiscal folio (UUID) of the Timbre Fiscal Digital is not processed in this version.
- **Brazil (F-21, MOC 7.0, Annex I of the NF-e):** `infNFe` with the chave de acesso in its `Id`, standalone or inside `nfeProc`. Model, series, number, date and operation type in `ide`; the CNPJ of the issuer and of the recipient; and the totals in `ICMSTot`. ICMS is included in the note's value: the base is `vNF` without the ICMS. Only model 55 outbound matches amounts; the SEFAZ protocol is not processed in this version.
- **Argentina (F-24, ARCA's WSFEv1 manual):** the `FECAESolicitar` request with its response, as the ERP files it. Point of sale and type (`FeCabReq`), the buyer's document, number, date and amounts (`FECAEDetRequest`), and the CAE. The base is the taxed net, the untaxed and the exempt; `ImpIVA` is the VAT. It is identified by its CAE. Only an approved invoice (`Resultado` A) matches amounts.
- **Panama (F-27, DGI technical sheet, version 1.00):** `rFE` with the CUFE in `dId`; type, number, billing point and date in `gDGen`; the RUC of the issuer and of the receiver; and the totals in `gTot` —the net, the ITBMS and the total—. Only the domestic invoice (`iDoc` 01) matches amounts.
- **Guatemala (F-30 and F-31, SAT's FEL, GT_Documento 0.2.1):** `GTDocumento/SAT/DTE`, with the type, the date, the issuer's NIT, the receiver's document, each tax by its short name and the grand total, and the authorization number with its series and number. It is identified by the authorization UUID. Only the invoice (`FACT`) matches amounts.
- **Costa Rica (F-34, Hacienda's Annexes and Structures 4.4):** `FacturaElectronica` or `NotaCreditoElectronica` in its namespace; the fifty-position key, the consecutive number, the date, the issuer's and the receiver's ID, and in the summary the net sale, the total tax and the total. It is identified by its key. Only the invoice matches amounts.
- **Honduras (F-37, Agreement 481-2017, and F-38, ISV Law):** the SAR publishes no schema, so **the invoice is a document —PDF or image with text— and not an XML** (decision 0024). You extract it to `invoices` in the close record applying **close-record**, with its citation: the CAI, the authorized range, the issue deadline, the sequential number, the issue date, the RTN of the issuer and of the customer, the taxed subtotal, the ISV and the total. The engine checks that the number has the `NNN-NNN-NN-NNNNNNNN` form of article 10 —type 01 is an invoice; the others are identified and not matched—, that the ISV is 15 % of the taxed amount and that the invoice is within its authorization. A document in `30-facturacion/` that is not in the record goes to "what could not be processed".
- **Paraguay (F-40, DNIT's SIFEN Technical Manual 150, and F-41, its XSD schema 150 and the sample XML):** the `DE` in the `http://ekuatia.set.gov.py/sifen/xsd` namespace, standalone, in its `rDE` or inside a submission. The type, the timbrado with its effective start date, the establishment, the issuing point and the number in `gTimb`; the issue date and the RUC of the issuer and of the receiver in `gDatGralOpe`; and the grand total and the VAT in `gTotSub`. Each item's value includes the VAT: the base is the grand total without the VAT, at whatever rate —10 % or 5 %—. It is identified by its CDC, the `Id` attribute of the `DE`. Only the electronic invoice (`iTiDE` 1) matches amounts. An invoice received that was issued before its timbrado took effect is the one SIFEN rejects (validation 1103).

An XML that belongs to no registered country, that the SRI did not authorize or whose key does not check out goes to "what could not be processed", with the reason; so does a Honduras invoice without the article 10 form or with an ISV that does not tie to its subtotal, which goes back to extraction.

## The matching

With the general ledger entries in the accounts the configuration associates with each side:

| | Base | VAT or IGV |
|---|---|---|
| Issued | `accounts.sales` | `accounts.vat_generated` |
| Received | `accounts.purchases` | `accounts.vat_deductible` |

It is matched by **document number**; the third party is checked and, if it is not the one in the XML, it stays for review. The signals:

- `einvoice_not_recorded`: the invoice has no entry.
- `recorded_without_einvoice`: a document in the sales or purchases accounts without an invoice on its side.
- `einvoice_amount_mismatch`: the base or the VAT are not those of the entry, beyond the tolerance (each country's, in its registry; in Colombia, ±2.00 and ±5.00 for VAT, F-01 5.2.1).
- `einvoice_duplicate`: the same CUFE, access key or series and number from the same issuer in two files, or the same invoice recorded in two entries.
- `invoice_outside_authorization`: a Honduras invoice received falls outside its authorized range or was issued after its issue deadline (Agreement 481-2017, art. 10), and does not support the ISV tax credit; or a Paraguay one was issued before its timbrado took effect, and SIFEN rejects it (validation 1103; schema 150 does not bring the end of the validity). The engine places it next to the entry that uses it, and what is done with that credit is the person's tax judgment.

Sales or purchases lines without a document number are counted separately: there is no way to know whether they need an invoice.

## No tax opinion

Clara does not say whether an expense is deductible, which rate applies or how a difference is treated, and she does not state from memory a rate, a deadline or the value of a tax unit. What calls for tax judgment stays as a question for the person.
