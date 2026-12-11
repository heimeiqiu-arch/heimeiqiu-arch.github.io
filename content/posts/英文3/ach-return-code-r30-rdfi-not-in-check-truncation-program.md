---
title: "ACH Return Code R30: RDFI Not in Check Truncation Program"
date: 2026-12-11
slug: "ach-return-code-r30-rdfi-not-in-check-truncation-program"
url: "/posts/英文3/ach-return-code-r30-rdfi-not-in-check-truncation-program/"
description: "Learn what ACH return code R30 means, why it is an uncommon check-truncation return, how it differs from R33, and what an ODFI should verify."
tags:
  - "ACH return code R30"
  - "Check truncation"
  - "ACH return codes"
  - "RDFI"
  - "ACH operations"
draft: false
categories:
  - "Payment Guides"
---

ACH return code **R30** means **RDFI Not Participant in Check Truncation Program**. The receiving depository financial institution (RDFI) does not participate in the check-truncation program connected to the entry. Nacha's return-code mapping lists R30 for all Standard Entry Class (SEC) codes.

R30 describes a participation issue tied to a check-truncation program. It does not, by itself, say that the receiver's account is closed, that funds were unavailable, or that a customer disputed the debit.

## R30 at a glance

| Item | Meaning |
|---|---|
| Return code | R30 |
| Return reason | RDFI Not Participant in Check Truncation Program |
| Reported condition | The RDFI does not participate in the relevant check-truncation program |
| SEC-code coverage | Nacha's 2023 mapping lists R30 for all SEC codes |
| What the code does not establish | Whether funds settled, why the entry was submitted, or which payment method should replace it |

Nacha's [ACH and ISO 20022 return-code mapping](https://www.nacha.org/system/files/2023-08/NACHA_ISO20022_Guide_camt.053_returns%2008-09-23.pdf#page=59) gives the code's name, description, and SEC-code scope. Use the current Rules and your ODFI's instructions for a live entry.

## What check truncation means here

The Federal Reserve's FedACH guide describes TRC and TRX truncation entries as checks stored at a point of deposit whose information is converted to an ACH item for payment in place of presenting the original check. The exact entry and program requirements depend on the applicable Rules and the participants' arrangements.

R30 is not a statement that every check-related ACH payment is invalid. It identifies a participation condition: the RDFI is not in the check-truncation program associated with the entry. The code alone does not identify the contract, the file setup, or which party selected the program.

## Why R30 is uncommon

A Federal Reserve FedACH guide updated in January 2024 says truncation and destroyed-check entries can appear in a particular IAT output-file sort, while describing their volume as extremely limited. That is service-specific context, not a count for the entire ACH Network. It supports treating R30 as an uncommon exception that deserves a careful review of the return record and processing path.

Low volume does not prove that a particular R30 is invalid. Confirm the return with the ODFI or ACH Operator using the entry details and the applicable program documentation. Do not dismiss the return solely because the code is uncommon.

## How R30 differs from R28 and R33

These codes point to different conditions:

- **R30 — RDFI Not Participant in Check Truncation Program:** The return concerns participation in the check-truncation program.
- **R28 — Routing Number Check Digit Error:** The routing number's check digit is invalid. See [ACH Return Code R28: Routing Number Check Digit Error](/posts/英文3/ach-return-code-r28-routing-number-check-digit-error/).
- **R33 — Return of XCK Entry:** Nacha lists R33 for XCK entries only and describes its use as being at the RDFI's sole discretion. R33 is not a general substitute for R30.

The ACH return-code mapping lists these codes separately. Read the code together with the entry type, SEC code, file date, and any addenda or return information. A code name is a starting point for investigation, not a full explanation of the processing decision.

## What to check after receiving an R30

### 1. Match the return to the original entry

Locate the entry using the file and batch references, trace number, amount, effective date, receiver, and SEC code available in your records. Preserve the original file and the return detail through the secure channel approved by your ODFI or processor. For general file structure, see [ACH File Format Basics: Record Types, Batches, and Control Totals](/posts/英文/ach-file-format-record-types-batches-control-totals/). If you need help locating the entry, see [What Is an ACH Trace Number? How to Find and Use It](/posts/英文3/what-is-an-ach-trace-number-how-to-find-it/).

### 2. Confirm the code and entry context

Check that the return record actually carries R30 and that the related entry was submitted under the expected transaction and program setup. Ask the ODFI or ACH Operator to explain which check-truncation arrangement the return refers to and whether the entry was rejected before processing or returned afterward.

Do not infer the reason from a dashboard label alone. If the code, entry type, or transaction date appears inconsistent, send the relevant file and return references to the ODFI through its approved support process.

### 3. Verify participation through the processing chain

Ask the ODFI or program administrator to confirm whether the intended RDFI participates in the relevant program and whether the originator was eligible to submit this entry through it. Participation should be confirmed by the institutions or program parties, not assumed from a bank name or from the receiver's account details.

If the return seems to conflict with the program documentation, request a review from the ODFI or ACH Operator. Keep the response with the original file references so future entries use the confirmed setup.

### 4. Reconcile before sending another payment

R30 does not show, on its own, whether funds settled or whether a debit affected the receiver's account. Check the account and settlement records, then ask the ODFI how to handle the original entry. Do not resend unchanged data or switch to a different SEC code merely to bypass the return.

If an alternate payment method is appropriate, confirm that it is permitted by the underlying authorization, customer agreement, and applicable rules. Record the reason for the change and avoid creating a second payment while the first entry's status is unresolved.

### 5. Keep a clear exception record

Record the return code, trace and batch references, program name, the ODFI's explanation, participation confirmation, settlement status, and the corrective action. If R30 recurs, review the program configuration and onboarding with the financial institutions involved before submitting more entries.

## Frequently asked questions

### Does R30 mean the receiver's bank account is invalid?

No. R30 identifies non-participation in a check-truncation program. It does not identify an invalid account number or a closed account. Ask the ODFI whether another code or entry-level issue is involved if account validity is also in question.

### Is R30 the same as R33?

No. R30 concerns the RDFI's participation in a check-truncation program. R33 is limited to XCK entries and is described by Nacha as being used at the RDFI's discretion.

### Does an R30 return prove that money moved?

No. The code alone does not establish settlement or posting status. Reconcile the original entry with the ODFI, processor, and account records before deciding whether to submit a replacement.

### Can I retry the entry with a different SEC code?

Do not change the SEC code simply to get an entry through. The code and entry type must accurately reflect the transaction and meet the applicable authorization and program requirements. Ask the ODFI or ACH Operator to confirm the valid path.

### Is R30 still used often?

Nacha's archived 2020 rule explanation reported that no forward transactions under check-truncation entry programs had occurred since 2014. That historical statement suggests the code may be uncommon, but it is not a substitute for investigating a current return.

## Sources and disclaimer

- [Nacha: ACH and ISO 20022 return-code mapping](https://www.nacha.org/system/files/2023-08/NACHA_ISO20022_Guide_camt.053_returns%2008-09-23.pdf#page=59)
- [Federal Reserve Financial Services: FedACH Participation Agreement Instructions](https://www.frbservices.org/wp-content/uploads/agree-instructions-revised.pdf#page=19)
- [Federal Reserve Financial Services: IAT Output File Delivery Sort FAQ](https://www.frbservices.org/resources/financial-services/fedach-services-resources/ach-faq/international-ach-transaction-iat-output-file-delivery-sort-faq/)

This article provides general educational information about ACH terminology. It is not legal, accounting, or banking advice. The current Nacha Operating Rules, applicable program documentation, and financial-institution procedures govern specific entries. Confirm requirements with your ODFI or qualified adviser.
