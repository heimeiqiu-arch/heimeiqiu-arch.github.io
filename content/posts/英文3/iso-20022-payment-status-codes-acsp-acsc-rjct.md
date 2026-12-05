---
title: "ISO 20022 Payment Status Codes: ACSP, ACSC, RJCT"
date: 2026-12-06
slug: "iso-20022-payment-status-codes-acsp-acsc-rjct"
url: "/posts/英文/iso-20022-payment-status-codes-acsp-acsc-rjct/"
description: "Understand common ISO 20022 payment statuses such as PDNG, ACSP, ACSC, ACCC, and RJCT, and what each code does not confirm."
tags:
  - "ISO 20022 payment status codes"
  - "ACSP payment status"
  - "ACSC status"
  - "RJCT payment code"
  - "pacs.002 status"
draft: false
categories:
  - "Payment Guides"
---

Banking and payment systems may show short ISO 20022 status codes instead of a plain-language explanation. Codes such as **PDNG**, **ACSP**, **ACSC**, **ACCC**, and **RJCT** describe different stages or outcomes of a payment instruction.

The exact codes available and their meaning in a customer screen depend on the message, payment scheme, and provider. A status is a report about processing; it is not always proof that the beneficiary has received usable funds.

## Common ISO 20022 Payment Statuses

| Code | Common name | General meaning |
|---|---|---|
| RCVD | Received | The instruction has been received for processing |
| PDNG | Pending | Additional checks or a later status update are expected |
| ACTC | Accepted Technical Validation | Technical and message validation checks succeeded |
| ACCP | Accepted Customer Profile | Technical validation and customer profile checks succeeded |
| ACSP | Accepted Settlement In Process | The instruction was accepted for execution; settlement is in process |
| ACSC | Accepted Settlement Completed | Settlement on the debtor's account has completed in the relevant usage |
| ACCC | Accepted Credit Settlement Completed | Settlement on the creditor's account has completed in the relevant usage |
| RJCT | Rejected | The payment initiation or transaction was rejected |

ISO 20022 status definitions are used within specific message and scheme contexts. For example, the ISO definition for ACSC describes settlement on the debtor's account as completed and notes usage constraints. SWIFT's gpi payment tracking API uses statuses including ACCC, ACSP, and RJCT, with definitions tied to its tracker.

## What Does ACSP Mean?

ACSP means **Accepted Settlement In Process**. It indicates that preceding checks succeeded and the payment initiation has been accepted for execution. It does not mean that interbank settlement or beneficiary credit is necessarily complete.

If your bank shows ACSP, ask whether it reflects the payment instruction as a whole or a particular transaction, what the next expected event is, and when a further update may be available.

## What Do ACSC and ACCC Mean?

ACSC and ACCC can both sound like “completed,” but they refer to different aspects in the applicable status context:

- **ACSC** is generally described as settlement on the debtor's account being completed.
- **ACCC** is used in certain payment tracking contexts to indicate settlement on the creditor's account has completed.

Do not treat the abbreviations as interchangeable. A bank may display one code, a translated label, or a status from its own system. Confirm what account or processing event the specific status refers to.

## What Does RJCT Mean?

RJCT means **Rejected**. The payment initiation or individual transaction has been rejected. A status report may include a reason code or additional information that explains why. The reason can be related to the instruction, account details, validation, eligibility, or a provider-specific rule.

Read the reason and contact the bank or payment provider that submitted the instruction. Correcting and resubmitting a rejected payment may be appropriate, but first confirm whether the original was rejected before settlement and whether any fees or processing limits apply.

## Why Status Codes Do Not Always Form a Simple Sequence

It is tempting to read status codes as a guaranteed path from received to pending, accepted, settled, and credited. Real payment flows can differ:

- A scheme or API may report a group status or an individual transaction status.
- A provider may translate several technical statuses into a simpler customer-facing label.
- An accepted instruction may be awaiting settlement or a downstream institution's action.
- A payment may be rejected before execution, or returned after a separate event.
- A status can refer to the debtor side, the creditor side, or a specific payment tracker.

As a result, an “accepted” status does not always mean the same thing across every app, rail, or message type. Ask which event the status confirms and which institution supplied it.

## How to Investigate a Payment Using Its Status

If a payment is delayed or the beneficiary cannot find it:

1. Save the status code, reason code, timestamp, and any payment reference shown.
2. Ask the sending provider whether the status applies to the whole payment or one transaction in a batch.
3. Confirm whether the payment was accepted for execution, settled between institutions, credited to the beneficiary's bank, or posted to the recipient account.
4. Ask for the reference the next institution needs to investigate it. For SWIFT payments this may include a UETR; for other rails, the reference differs.
5. Do not submit a duplicate payment until the bank confirms the original status and next steps.

For international SWIFT transfers, a UETR can help participating institutions identify the payment, but it is separate from a status code. See [What Is a UETR? How SWIFT Payment Tracking Works](/posts/英文/what-is-uetr-swift-payment-reference-tracking/). If the record shows different dates, see [what a bank transfer value date means](/posts/英文/what-is-value-date-bank-transfer-vs-transaction-date/).

## Common Questions

### Does ACSP mean the money has arrived?

Not necessarily. ACSP indicates acceptance for execution and settlement in process in the relevant status context. Ask the bank for a status that confirms the creditor side or beneficiary account credit.

### Does ACSC prove the beneficiary received the funds?

Not by itself in every context. The ISO definition describes completion on the debtor's account. A different code or confirmation may be used for settlement on the creditor's account. Ask the provider what event its status represents.

### Is ACCC the same as ACSC?

No. In the relevant definitions, ACSC relates to settlement on the debtor's account, while ACCC can indicate settlement completed on the creditor's account. Usage depends on the message or tracker profile.

### What should I do if I see RJCT?

Check for a reason code or explanation from your bank. Ask whether the payment was rejected before it was executed and what information must be corrected before making a new payment.

### Are these codes used by every bank?

No. Payment schemes and APIs use different status profiles, and customer apps may show plain-language labels instead of ISO codes. Check the documentation for the specific service.

## Summary

ISO 20022 payment status codes describe processing states and outcomes. PDNG means pending, ACSP indicates acceptance for execution with settlement in process, RJCT means rejected, and settlement-completed codes must be read in their specific context. Ask the provider what a status confirms before assuming that a beneficiary has been paid.

This article is general educational information, not financial, banking, or legal advice. Status-code usage varies by payment message, scheme, tracker, and financial institution. Confirm a specific transaction's meaning and status with the provider that sent it.

## Sources

- [ISO 20022: Payment Status Code Definitions](https://www.iso20022.org/sites/default/files/2020-12/ISO20022_MDRPart2_ExceptionsAndInvestigations_2020_2021_v1_ForSEGReview.pdf)
- [SWIFT Developer Portal: GPI Customer Credit Transfer Status](https://docs.developer.swift.com/docs/api-guides/gpi-apis/gpi-customer-credit-transfer-api-reference)
- [SWIFT: Universal Confirmations](https://www.swift.com/payments/universal-confirmations)
- [European Payments Council: SEPA Credit Transfer Rulebook and Implementation Guidelines](https://www.europeanpaymentscouncil.eu/what-we-do/epc-payment-schemes/sepa-credit-transfer-sct/sepa-credit-transfer-rulebook-and)
