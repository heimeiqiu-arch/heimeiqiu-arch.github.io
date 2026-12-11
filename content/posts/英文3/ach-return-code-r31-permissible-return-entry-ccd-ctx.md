---
title: "ACH Return Code R31: Permissible Return Entry for CCD and CTX"
date: 2026-12-11
slug: "ach-return-code-r31-permissible-return-entry-ccd-ctx"
url: "/posts/英文3/ach-return-code-r31-permissible-return-entry-ccd-ctx/"
description: "Learn what ACH return code R31 means, why it is limited to CCD and CTX entries, how ODFI agreement works, and what to reconcile before acting."
tags:
  - "ACH return code R31"
  - "CCD entry"
  - "CTX entry"
  - "ACH return entries"
  - "ODFI agreement"
draft: false
categories:
  - "Payment Guides"
---

ACH return code **R31** is **Permissible Return Entry (CCD and CTX only)**. Nacha defines it as a return that the receiving depository financial institution (RDFI) may send for a CCD or CTX entry when the originating depository financial institution (ODFI) agrees to accept it.

The ODFI's agreement is central to R31. The code does not apply to every ACH entry type, and it does not, by itself, explain the underlying dispute or tell the Originator whether funds have been posted or recovered.

## R31 at a glance

| Item | Meaning |
|---|---|
| Return code | R31 |
| Return reason | Permissible Return Entry |
| Permitted SEC codes | CCD and CTX |
| Key condition | The ODFI agrees to accept the return |
| What the code does not establish | Why the parties agreed, whether the entry was unauthorized, or the final funds status |

Nacha's [ACH and ISO 20022 return-code mapping](https://www.nacha.org/system/files/2023-08/NACHA_ISO20022_Guide_camt.053_returns%2008-09-23.pdf#page=59) lists R31 for CCD and CTX and describes the ODFI-agreement condition. Use the current Nacha Operating Rules and the institutions' procedures to evaluate a specific return.

## What CCD and CTX mean

CCD means Corporate Credit or Debit. It is a single or recurring ACH credit or debit to a corporate account and can carry one addenda record. CTX means Corporate Trade Exchange; it can carry up to 9,999 addenda records, which can hold extensive remittance information. Nacha's [ACH File Details guide](https://achdevguide.nacha.org/ach-file-details) describes these SEC codes and their use.

R31's scope is specific to these corporate SEC codes. Do not treat it as a generic option for a consumer PPD or WEB entry, or assume that any late return can use R31. Confirm the original entry's SEC code in the file and return details before drawing a conclusion.

For more on reading the file that carries entry and addenda data, see [ACH File Format Basics: Record Types, Batches, and Control Totals](/posts/英文/ach-file-format-record-types-batches-control-totals/).

## What the ODFI agreement does—and does not—mean

R31 tells the processing parties that the ODFI has agreed to accept the CCD or CTX return. It is a network return condition, not a detailed narrative of the underlying account-holder claim. The code alone does not establish whether a debit was unauthorized, whether an authorization existed, or which party is responsible for a commercial dispute.

The ODFI may have its own process for reviewing a request before agreeing to accept a return. The Originator may be asked to provide information or approve the request through its bank or processor. Keep the ODFI's confirmation and the related return details together, and follow the specific instructions given for that transaction.

Nacha's mapping does not state a universal number of days for every R31 case. Do not promise a return deadline or assume an ODFI must accept a late return. Ask the ODFI and RDFI to confirm the applicable timing and any documentation needed under the current Rules and their arrangement.

## How R31 differs from R29 and other return codes

R31 and R29 can both involve CCD or CTX entries, but they describe different things:

- **R31 — Permissible Return Entry:** The RDFI is returning a CCD or CTX entry that the ODFI agrees to accept.
- **R29 — Corporate Customer Advises Not Authorized:** The RDFI has been notified that a specific corporate entry was not authorized. See [ACH Return Code R29: Corporate Customer Advises Not Authorized](/posts/英文3/ach-return-code-r29-corporate-customer-not-authorized/).
- **R30 — RDFI Not Participant in Check Truncation Program:** This code concerns participation in a check-truncation program, a separate issue from ODFI agreement to accept a return. See [ACH Return Code R30: RDFI Not in Check Truncation Program](/posts/英文3/ach-return-code-r30-rdfi-not-in-check-truncation-program/).

Do not substitute one code for another because the same bank account or business relationship is involved. The return code, SEC code, original entry, and the ODFI's explanation should align.

## How to investigate an R31 return

### 1. Match it to the original corporate entry

Use the original trace number, amount, effective entry date, company ID, batch details, and SEC code to locate the entry. Compare the return to the original file rather than relying only on a status label in a dashboard. For help locating a transaction by trace number, see [What Is an ACH Trace Number? How to Find and Use It](/posts/英文3/what-is-an-ach-trace-number-how-to-find-it/).

### 2. Verify the SEC code

Confirm that the original entry was CCD or CTX. If records show PPD, WEB, or another SEC code, ask the ODFI to explain the discrepancy. Do not edit the return code or SEC code in your own records to make them appear consistent.

### 3. Confirm the ODFI's acceptance

Ask the ODFI or processor whether it agreed to accept the return and what reference identifies that agreement. If the Originator's authorization or a commercial contract is relevant, the ODFI may need information from the Originator before it responds. Use the agreed secure channel to share supporting records.

### 4. Reconcile the entry and return

Confirm whether the original debit settled, whether the return was accepted and processed, and what amounts appear in the relevant accounts or settlement reports. R31 alone does not prove that funds were withdrawn, recovered, or finally credited.

Record the original entry and return references together. Do not send a replacement payment until the ODFI and the parties confirm the original payment's status and agree on the next step; otherwise, a second payment could duplicate the first.

### 5. Preserve the decision trail

Keep the entry details, ODFI response, acceptance record, return information, and resulting reconciliation in the transaction file. If an R31 appears unexpectedly, ask the ODFI to explain the return code and the applicable procedure before processing similar entries.

## Frequently asked questions

### Is R31 only for business ACH entries?

Nacha's mapping limits R31 to CCD and CTX entries, which are corporate SEC codes. Check the original entry's SEC code rather than inferring it from the company name or account type.

### Does R31 mean the original entry was unauthorized?

No. R31 identifies a permissible return that the ODFI agreed to accept. It does not, on its own, state the basis for the request or resolve the underlying authorization or commercial issue.

### Does the ODFI have to accept an R31 return?

The code definition is conditional on ODFI agreement. Do not assume acceptance is automatic. Ask the ODFI about its review process and the status of a specific request.

### Is there a fixed deadline for R31?

Nacha's return-code mapping does not give a universal number of days for R31. Timing depends on the applicable Rules and the institutions' procedures and agreement. Confirm deadlines directly with the ODFI and RDFI.

### Should the Originator send the payment again?

Not until the original entry and return have been reconciled. Confirm whether the debit settled and whether the return was accepted before arranging another payment.

## Sources and disclaimer

- [Nacha: ACH and ISO 20022 return-code mapping](https://www.nacha.org/system/files/2023-08/NACHA_ISO20022_Guide_camt.053_returns%2008-09-23.pdf#page=59)
- [Nacha ACH Guide for Developers: ACH File Details](https://achdevguide.nacha.org/ach-file-details)

This article provides general educational information about ACH terminology. It is not legal, accounting, or banking advice. The current Nacha Operating Rules, applicable agreements, and financial-institution procedures govern specific entries. Confirm requirements with your ODFI or qualified adviser.
