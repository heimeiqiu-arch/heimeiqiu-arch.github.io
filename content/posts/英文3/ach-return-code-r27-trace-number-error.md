---
title: "ACH Return Code R27: Trace Number Error Explained"
date: 2026-12-11
slug: "ach-return-code-r27-trace-number-error"
url: "/posts/英文3/ach-return-code-r27-trace-number-error/"
description: "Learn what ACH return code R27 means, how trace numbers in return and addenda records are checked, and what to verify before correcting or resubmitting an entry."
tags:
  - "ACH return code R27"
  - "Trace number error"
  - "ACH trace number"
  - "ACH return codes"
  - "ACH addenda"
draft: false
categories:
  - "Payment Guides"
---

ACH return code **R27** means **Trace Number Error**. Nacha identifies two specific conditions: the original entry trace number is missing from the Addenda Record on a Return or Notification of Change (NOC) entry, or the trace number in an Addenda Record does not match the trace number of the preceding Entry Detail Record.

R27 is therefore about how trace numbers connect ACH records. It does not mean that a customer typed the wrong bank account number, and it does not by itself mean the payment was duplicated. Before changing a file or creating another payment, determine which record contains the mismatch and whether the notice concerns a Return or an NOC.

## R27 at a glance

| Item | Meaning |
|---|---|
| Return code | R27 |
| Return reason | Trace Number Error |
| Main issue | A trace number is missing from a related Addenda Record or does not match the preceding Entry Detail Record |
| SEC code coverage | Nacha’s mapping lists all SEC codes |
| ISO 20022 mapping | FF02, “Syntax Error,” with additional reason information |

Nacha’s [ACH and ISO 20022 return-code mapping guide](https://www.nacha.org/system/files/2023-08/NACHA_ISO20022_Guide_pain.002_reject%2008-09-23.pdf#page=87) lists these R27 conditions and maps the code to FF02. FF02 is a broad syntax label shared by more than one Nacha code, so use the R27 description and any accompanying detail to identify the issue.

## What an ACH trace number identifies

The trace number is a transaction reference assigned by the ODFI. Nacha’s [ACH File Details guide](https://achdevguide.nacha.org/index.php/ach-file-details) identifies it as a 15-digit numeric field in positions 80–94 of an Entry Detail Record. The ODFI assigns trace numbers in ascending sequence to uniquely identify entries within a batch and file.

An Addenda Record can carry a reference to the Entry Detail Record it belongs to. For common PPD, CCD, and WEB addenda, the Entry Detail Sequence Number in positions 88–94 is the last seven digits of the related entry’s trace number. Other formats have their own details, so check the applicable file layout rather than assuming every addenda record uses an identical structure.

These related values serve different purposes:

- The **15-digit trace number** identifies an ACH entry.
- The **seven-digit Entry Detail Sequence Number** in an addenda record links that record to its related entry in the formats described above.
- The **Original Entry Trace Number** in a Return or NOC Addenda Record points back to the original entry.

A mismatch among these fields can prevent an operator or financial institution from confidently linking the return or change notice to the original transaction.

## Common R27 scenarios

### The original trace number is missing from a Return Addenda Record

A Return Entry may include an Addenda Record that identifies the original entry being returned. If the Original Entry Trace Number is absent, the receiving institution’s return cannot be matched as required. Nacha lists this as an R27 condition.

In this situation, compare the return record with the original ACH file and the return detail sent by the ODFI or processor. Do not assume that the original Entry Detail Record itself had a missing trace number; the problem may be in the Return Addenda Record.

### The original trace number is missing from an NOC Addenda Record

A Notification of Change asks the originating side to correct information for a future entry. An NOC is not the same thing as a payment return. Nacha also lists a missing original trace number in an NOC Addenda Record as an R27 condition.

If the notice is connected to an NOC, review the NOC and its original-entry reference. R27 in this context does not, by itself, establish that funds were returned or that the underlying payment failed.

### An Addenda Record does not match the preceding entry

Nacha’s second R27 condition concerns a trace number in an Addenda Record that does not match the trace number of the preceding Entry Detail Record. This can occur when records are paired incorrectly, when a sequence value is derived from the wrong entry, or when the file was changed after related records were generated. These are diagnostic possibilities; the notice and submitted file should determine the cause.

## How to investigate R27

### 1. Establish whether the notice concerns a Return or an NOC

Read the message type and record details first. A Return reports an entry being returned; an NOC reports information to correct on a future entry. Treating an NOC as proof that funds were returned can lead to an unnecessary replacement payment.

### 2. Match the notice to the original entry

Use the file ID, batch, SEC code, amount, date, Receiver, and available trace information to find the original Entry Detail Record. Preserve the exact submitted file and the return or NOC file. Avoid reconstructing the trace number from a customer-facing transaction ID; those identifiers may not be the same.

### 3. Compare the full trace and related sequence values

Check the 15-digit Entry Detail trace number against the related Addenda Record. If you are reviewing a common PPD, CCD, or WEB addenda record, confirm that its seven-digit Entry Detail Sequence Number matches the last seven digits of the correct entry’s trace number. For a Return or NOC, also confirm that the required Original Entry Trace Number is present in the right field.

### 4. Ask the ODFI or processor to identify the record and field

If the cause is not visible, ask the institution that supplied the R27 detail which record was rejected and which values did not match. The ODFI assigns trace numbers, and some file fields may be generated by the bank or processor. Do not change a system-generated reference without confirming the required correction.

### 5. Confirm payment status before sending another entry

A trace-number error is a record-linking issue. It does not tell you by itself whether the original payment settled, was returned, or is still pending. Confirm status with the ODFI or processor and reconcile the original entry, any Return, and any NOC before resubmitting or issuing a replacement.

Keep the original file, related records, institution response, and correction decision together. This audit trail helps prevent mismatches from being “fixed” in the wrong entry and makes later reconciliation easier.

## R27 compared with nearby codes

- **R26 — Mandatory Field Error:** R26 is the broader reason for erroneous or missing data in a mandatory field. R27 names a specific trace-number relationship.
- **R24 — Duplicate Entry:** R24 means the RDFI received what appears to be a duplicate entry. R27 concerns missing or inconsistent trace-number information and does not establish that two payments are duplicates.
- **R25 — Addenda Error:** R25 concerns an addenda-specific problem such as an invalid Addenda Type Code, sequence, or count. R27 is specifically about trace-number information.

For a plain-language overview of where an ACH trace number appears and how to find it, read [What Is an ACH Trace Number? How to Find and Use It](/posts/英文/what-is-an-ach-trace-number-how-to-find-it/). For a contrast with a general required-field problem, see [ACH return code R26: Mandatory Field Error](/posts/英文3/ach-return-code-r26-mandatory-field-error/). If the concern is a possible duplicate entry, see [ACH return code R24: Duplicate Entry](/posts/英文/ach-return-code-r24-duplicate-entry/).

## Frequently asked questions

### Does R27 mean the Receiver entered the wrong trace number?

Not necessarily. The ODFI assigns the entry trace number, and the mismatch may be in a return or addenda record generated by a financial institution or processor. Review the exact record before assigning responsibility.

### Is an Entry Detail Sequence Number the full trace number?

No. In common PPD, CCD, and WEB addenda, it is a seven-digit reference made from the last seven digits of the related trace number. It is different from the 15-digit trace number in the Entry Detail Record.

### Does R27 always mean the payment was returned?

No. Nacha includes an NOC Entry among the records where an original trace number may be missing. An NOC is a change notice, not a return of funds. Read the message type and reconcile the payment status separately.

### Can I create a replacement payment after R27?

Only after confirming the original entry’s status and resolving the trace issue with the ODFI or processor. R27 alone does not show whether funds settled or whether another payment is due.

## Sources and disclaimer

- [Nacha: ACH and ISO 20022 return-code mapping guide](https://www.nacha.org/system/files/2023-08/NACHA_ISO20022_Guide_pain.002_reject%2008-09-23.pdf#page=87)
- [Nacha ACH Guide for Developers: ACH File Details](https://achdevguide.nacha.org/index.php/ach-file-details)

This article provides general educational information about ACH terminology. It is not legal, accounting, or banking advice. The current Nacha Operating Rules, applicable file specifications, and financial-institution procedures govern specific entries. Confirm requirements with your ODFI or qualified adviser.
