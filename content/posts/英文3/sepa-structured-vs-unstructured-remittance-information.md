---
title: "SEPA Remittance Information: Structured vs. Unstructured"
date: 2026-12-06
slug: "sepa-structured-vs-unstructured-remittance-information"
url: "/posts/英文/sepa-structured-vs-unstructured-remittance-information/"
description: "Compare structured and unstructured SEPA remittance information, including RF creditor references, invoice matching, and what banks may display."
tags:
  - "SEPA remittance information"
  - "structured creditor reference"
  - "RF creditor reference"
  - "SEPA payment reference"
  - "invoice reconciliation"
draft: false
categories:
  - "Payment Guides"
---

When sending a SEPA Credit Transfer, the payer can include **remittance information** to help the beneficiary understand what the payment is for. It can be free text or structured data. A structured creditor reference, often called an **RF reference**, follows a standard format designed to support automated processing.

The two formats serve a similar business goal but are not identical fields. The best choice depends on what the recipient's accounting system expects and what the sending bank's payment form supports.

## Structured vs. Unstructured Remittance Information

| Format | What it contains | When it may help |
|---|---|---|
| Unstructured | Free-text payment description, such as “Invoice 4821” | When the recipient needs a readable note and does not require a structured reference |
| Structured | A designated reference type and value, such as an ISO 11649 RF Creditor Reference | When the beneficiary's accounting system can validate and match a standard reference automatically |

The European Payments Council says SEPA Credit Transfers can carry up to 140 characters of remittance information, either structured or unstructured. A bank's interface may impose its own field labels, validation, or display limits, so check the form and the beneficiary's instructions.

## What Is Unstructured Remittance Information?

Unstructured remittance information is plain text entered by the payer. Examples include an invoice number, customer number, or short explanation. It is easy for a person to read, but automated matching can be harder if people use inconsistent wording, punctuation, or formats.

For example, one payer might enter “INV-4821,” another might enter “Invoice 4821,” and a third might add the company name and date. A person can infer that these refer to the same invoice; a reconciliation system may need extra rules to match them.

Free text is not necessarily private. It may appear in the beneficiary's statement, a payment export, or other records shared with the parties involved. Avoid putting passwords, authentication codes, or unnecessary personal data in the field.

## What Is a Structured Creditor Reference?

A structured creditor reference separates the reference from other payment text so that a system can recognize and validate its format. One standard used for this purpose is ISO 11649, which defines the **RF Creditor Reference**.

An RF reference begins with the letters “RF,” followed by check digits and the reference itself. The check digits can help identify certain typing errors, but they do not prove that the reference belongs to a particular invoice or recipient. The payer should copy the reference from a verified invoice or payment instruction.

The ISO standard defines the format; it does not mean every bank or accounting product handles the field in the same way. Confirm with the beneficiary which reference format and field it expects.

## When Should a Business Use Each Format?

Use the structured reference when the beneficiary supplies an RF Creditor Reference and your bank's form has a matching structured field. This can make automated invoice matching more reliable if both sides use compatible systems.

Use unstructured text when the payment form or recipient expects a readable description instead, or when the beneficiary has provided a specific plain-text format. Do not place an RF reference into a field that changes or truncates it without checking how it will be transmitted.

For recurring supplier payments, agree on the format once and use it consistently. Keep the invoice, EndToEndId, remittance details, and payment confirmation together in your accounting record. For the separate transaction identifier, see [What Is an End-to-End ID in a SEPA Payment?](/posts/英文/what-is-end-to-end-id-sepa-payment-reference/).

## Remittance Information vs. EndToEndId

The **EndToEndId** identifies the payment transaction across the SEPA processing chain. Remittance information describes the payment for the beneficiary, often by carrying an invoice or customer reference. A company may use the same invoice number in both places if its bank and accounting workflow allow it, but the fields have different purposes.

If the recipient says it cannot find a transfer, provide the payment date, amount, payer name, EndToEndId if available, and the remittance information. A reference helps with identification and reconciliation; it does not itself confirm that the payment has settled or reached the correct account.

## Common Problems and Checks

- **Wrong field:** A bank may label both fields “reference.” Ask whether the form maps to EndToEndId, remittance information, or a local reference.
- **Truncated text:** A recipient may receive only part of an overlong description if a channel applies different limits. Follow the bank's character limit.
- **Invalid RF reference:** A typo may fail format validation. Copy the full reference, including the RF prefix and check digits, from a verified source.
- **Reference not displayed:** The receiving bank's app may not show every field even if it was transmitted. Ask the bank or beneficiary's finance team to check the payment record.
- **Slash or character restrictions:** EPC implementation guidelines include format rules for references and identifiers. Use the bank's validation message and avoid unsupported punctuation.

## Common Questions

### Is an RF reference the same as an invoice number?

It can contain an invoice-related reference, but it is not automatically the invoice number. Use the value supplied by the creditor and confirm it matches the invoice or payment request.

### Does structured information guarantee automatic reconciliation?

No. It can support automated matching, but the beneficiary's systems must be configured to process that reference and associate it with the correct receivable.

### Can I include both an RF reference and a payment note?

The payment form may offer separate fields, or it may allow only one type of remittance information. Follow the bank's instructions and the creditor's preferred format. Do not assume that text entered in one field will be forwarded as a separate field.

### Is remittance information a way to track a SEPA payment?

It helps identify the purpose of a payment but is not necessarily a live tracking tool. Ask the sending bank for the reference it uses to investigate the transaction.

### What should I do if the beneficiary cannot match my payment?

Share the confirmation and the payment details through an appropriate channel. Ask the bank which reference was transmitted and ask the recipient to search both the remittance information and the transaction identifier.

## Summary

SEPA remittance information can be plain text or structured data. Free text is readable and flexible; an ISO 11649 RF Creditor Reference is designed to support standardized validation and processing. Use the format requested by the beneficiary, confirm which field your bank transmits, and keep the reference alongside the payment record.

This article is general educational information, not financial, banking, or legal advice. Field support, character limits, and customer-facing labels can vary by payment service provider and implementation. Confirm the required format with the bank and beneficiary.

## Sources

- [European Payments Council: SEPA Credit Transfer Scheme](https://www.europeanpaymentscouncil.eu/what-we-do/sepa-credit-transfer)
- [European Payments Council: 2025 SEPA Credit Transfer Rulebook and Implementation Guidelines](https://www.europeanpaymentscouncil.eu/what-we-do/epc-payment-schemes/sepa-credit-transfer-sct/sepa-credit-transfer-rulebook-and)
- [ISO: ISO 11649 Structured Creditor Reference](https://www.iso.org/standard/50649.html)
- [European Payments Council: Clarification Paper on References, Identifications, and Identifiers](https://www.europeanpaymentscouncil.eu/document-library/guidance-documents/clarification-paper-use-slashes-references-identifications-and)
