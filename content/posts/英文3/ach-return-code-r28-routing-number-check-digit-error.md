---
title: "ACH Return Code R28: Routing Number Check Digit Error"
date: 2026-12-11
slug: "ach-return-code-r28-routing-number-check-digit-error"
url: "/posts/英文3/ach-return-code-r28-routing-number-check-digit-error/"
description: "Learn what ACH return code R28 means, where the routing-number check digit appears, and how to verify an entry before correcting or resubmitting it."
tags:
  - "ACH return code R28"
  - "Routing number check digit"
  - "ACH routing number"
  - "ACH return codes"
  - "ACH file validation"
draft: false
categories:
  - "Payment Guides"
---

ACH return code **R28** means **Routing Number Check Digit Error**. Nacha defines it as a routing number whose check digit is not valid. In an ACH Entry Detail Record, the routing number is represented by the receiving bank's first eight routing digits followed by its ninth-digit check digit.

R28 points to a routing-number validation problem. It does not, by itself, say that the recipient's account number is wrong, that the account is closed, or that a payment was unauthorized. Verify the affected record and the payment's status before changing a beneficiary or sending another entry.

## R28 at a glance

| Item | Meaning |
|---|---|
| Return code | R28 |
| Return reason | Routing Number Check Digit Error |
| Main issue | The check digit in the routing number is not valid |
| SEC code coverage | Nacha's mapping lists R28 for all SEC codes |
| What the code does not identify alone | The source of the bad value, the correct routing number, or the status of funds |

Nacha's [ACH and ISO 20022 return-code mapping](https://www.nacha.org/system/files/2023-08/NACHA_ISO20022_Guide_camt.053_returns%2008-09-23.pdf#page=59) gives this definition and lists the code for all Standard Entry Class (SEC) codes. The definition identifies the field problem; the file or return detail may be needed to locate the affected entry and understand how the value was produced.

## Where the check digit appears

A U.S. routing transit number has nine digits. In the ACH Entry Detail Record, the Receiving DFI Identification field contains the first eight digits of the receiving bank's routing number. The following field is one numeric digit: the check digit, which is the ninth digit. The recipient's DFI account number is stored in a separate field.

Nacha's [ACH File Details guide](https://achdevguide.nacha.org/ach-file-details) shows these fields and their positions. This separation matters when investigating R28: the return concerns validation of the routing number's check digit, not the recipient's account-number field.

A correct check digit is a validation component, not proof that every part of the routing number is suitable for a particular payment. Use the routing number the bank provides for ACH credits or debits, as applicable, and have the ODFI or processor confirm the expected format.

## What R28 does and does not tell you

R28 identifies a specific routing-number check-digit error. It is narrower than a general file-format issue, but the code alone may not reveal whether the source was a transcription mistake, an outdated saved bank detail, a value placed in the wrong position, or an issue in software that assembled the file. These are possibilities to investigate, not findings established by the code.

R28 also does not identify which routing number should replace the submitted one. Confirm the correct number with the bank or the authorized account holder through an approved channel. Do not infer it from a payment receipt, a bank name alone, or another transaction's details.

Avoid sharing a full routing number together with account details in an ordinary email or public support request. Use the secure process required by the ODFI, processor, or bank when sending file excerpts for investigation.

## How R28 differs from R13 and R42

Related ACH return codes refer to different conditions or record contexts:

- **R13 — Invalid ACH Routing Number:** Nacha describes R13 as an invalid Receiving DFI Identification or Gateway Identification. R28 names an invalid check digit specifically.
- **R28 — Routing Number Check Digit Error:** This is the check-digit condition described in Nacha's mapping, with coverage across all SEC codes.
- **R42 — Routing Number / Check Digit Error:** Nacha lists R42 for ENR entries, where the routing number and check digit in a specified addenda field are invalid or do not meet the stated formula. The record type and SEC code are part of that distinction.

These summaries are orientation only. Use the exact return code, record type, SEC code, and the current file specification when investigating a production entry. Nacha's mapping lists R13, R28, and R42 separately.

## How to investigate an R28 notice

### 1. Match the return to the submitted entry

Use available references such as the file and batch identifiers, trace number, amount, date, Receiver, and SEC code to locate the affected Entry Detail Record. Preserve the submitted file and the return detail through an approved secure process. Avoid changing the record before you can compare it with what was sent.

### 2. Check the routing fields and positions

Confirm that the Receiving DFI Identification contains the correct first eight digits and that the next field contains the ninth digit. Check the record layout rather than relying on a screen label or a copied value. Look for a missing digit, an extra character, a shifted value, or a number pasted into the wrong field.

The exact values and any correction should be confirmed against the bank's ACH instructions or the ODFI's approved setup information. If the routing number was provided by a customer or vendor, use the established verification process before updating a payment profile.

### 3. Ask the ODFI or processor for field-level detail

If the return report does not show the affected field, ask the ODFI or processor to identify the record, position, and validation result. The institution that originated or processed the file may have information not shown in a customer-facing dashboard.

When a file is generated by accounting or payroll software, compare the exported record with the data entered in the application. This can help distinguish an incorrect source value from a formatting or mapping problem.

### 4. Confirm the payment's status before retrying

Ask whether the entry was rejected before processing, returned after submission, or remains pending. A routing-number error does not tell you by itself whether the original entry settled or whether funds moved. Reconcile the original entry and any related return before creating a replacement.

Once the correct value and required correction are confirmed, follow the ODFI's process. Do not simply change the final digit until a checksum passes: a mathematically valid number may still point to the wrong institution or be unsuitable for the intended ACH instruction.

### 5. Record the correction and prevent recurrence

Keep the affected file reference, field-level explanation, source of the corrected bank details, and correction decision together. If the same issue recurs across multiple files, review the application's routing-number validation and field mapping with the responsible provider.

For broader file-structure context, see [ACH File Format Basics: Record Types, Batches, and Control Totals](/posts/英文/ach-file-format-record-types-batches-control-totals/). For a general required-field problem, compare [ACH Return Code R26: Mandatory Field Error](/posts/英文3/ach-return-code-r26-mandatory-field-error/). If the issue instead involves trace-number data, see [ACH Return Code R27: Trace Number Error Explained](/posts/英文3/ach-return-code-r27-trace-number-error/).

## Frequently asked questions

### Does R28 mean the bank account number is wrong?

Not necessarily. The routing number and the recipient's account number are separate fields in the ACH Entry Detail Record. R28 specifically concerns the routing number's check digit. Check the field-level return information before changing account details.

### Does R28 mean the bank account is closed?

No. R28 identifies a check-digit validation error. Account status is a separate question and should be confirmed with the bank or ODFI if relevant.

### Can I calculate the check digit and retry?

A check-digit calculation can help catch some data-entry mistakes, but it does not establish that the routing number belongs to the intended institution or is the correct number for the payment. Verify the full routing number through an approved source, confirm the original entry's status, and follow the ODFI's correction process.

### Is R28 limited to one type of ACH payment?

Nacha's mapping lists R28 for all SEC codes. The applicable record fields and file requirements still depend on the entry type and the ODFI's implementation.

### Should I send the payment again after an R28?

Only after confirming the original entry's status and the required correction with the ODFI or processor. Check for settlement or an existing return first so the correction does not create a duplicate payment.

## Sources and disclaimer

- [Nacha: ACH and ISO 20022 return-code mapping](https://www.nacha.org/system/files/2023-08/NACHA_ISO20022_Guide_camt.053_returns%2008-09-23.pdf#page=59)
- [Nacha ACH Guide for Developers: ACH File Details](https://achdevguide.nacha.org/ach-file-details)

This article provides general educational information about ACH terminology. It is not legal, accounting, or banking advice. The current Nacha Operating Rules, applicable file specifications, and financial-institution procedures govern specific entries. Confirm requirements with your ODFI or qualified adviser.
