---
title: "What Is an ACH Addenda Record? CCD+ vs. CTX Remittance Data"
date: 2026-12-05
slug: "ach-addenda-record-ccd-plus-vs-ctx-remittance-guide"
url: "/posts/英文/ach-addenda-record-ccd-plus-vs-ctx-remittance-guide/"
description: "Learn what an ACH addenda record carries, how CCD+ differs from CTX, and what businesses should check when matching ACH payments to invoices."
tags:
  - "ACH addenda record"
  - "CCD+"
  - "CTX payment"
  - "ACH remittance data"
  - "EDI payments"
draft: false
categories:
  - "Payment Guides"
---

When a U.S. business sends or receives an ACH payment, the bank statement may show the payment amount without enough detail to match it to an invoice. An **ACH addenda record** can carry payment-related remittance information alongside an ACH entry, such as an invoice reference or other details used for reconciliation.

The addenda record is separate from the payment entry. It does not change the amount being transferred or prove that an invoice has been paid; it provides related information that participating systems may use to identify the purpose of the payment. Whether a receiving bank or accounting platform displays the information depends on the format, the bank's capabilities, and how the business accesses its account.

Nacha's ACH developer guide describes the addenda record's Payment Related Information field as an optional, up-to-80-character field for PPD, CCD, and WEB entries. It also explains that CCD permits one addenda record, while CTX supports multiple addenda records for remittance details.[Nacha ACH Guide for Developers: ACH File Details](https://achdevguide.nacha.org/ach-file-details) Nacha's ACH origination overview describes CCD as allowing up to one remittance addenda record and CTX as allowing up to 9,999, often used when a business payment needs to reference multiple invoices.[Nacha: Understanding ACH Origination](https://www.nacha.org/sites/default/files/2025-05/CMS-1159_Nacha%20Consulting%20Value%20Prop%20of%20ACH%20Origination_175_White%20paper%20%281%29.pdf)

## What Is an ACH Addenda Record?

In the standard ACH file structure, an addenda record follows an entry detail record and carries information related to that entry. For common PPD, CCD, and WEB formats, the record is identified by record type code 7 and addenda type code 05. The Payment Related Information field can contain up to 80 characters; the record also includes sequence information that connects it to the related entry.

Think of the payment entry as the instruction to debit or credit an account, and the addenda as a short data attachment that travels with the entry. The addenda is not a second payment, a separate invoice payment, or a guarantee that the receiver's statement will show the full text.

Businesses may use payment-related information for invoice numbers, remittance references, or other permitted details. The exact content should follow the ODFI's file specifications and any applicable ACH rules. An addenda field is not a secure channel for passwords, full card numbers, bank login credentials, or other sensitive information.

## CCD+ vs. CTX: What Is the Difference?

**CCD** stands for Corporate Credit or Debit. It is used for ACH entries between organizations. A CCD entry can include one addenda record. When a CCD entry includes addenda information, the format is commonly called **CCD+**.

**CTX** stands for Corporate Trade Exchange. It is also used for business-to-business ACH credits or debits, but it can support many addenda records for a single entry. That makes CTX useful when the payment needs to carry more extensive remittance details, such as references for multiple invoices.

| Format | Typical use | Addenda capacity | Reconciliation consideration |
|---|---|---:|---|
| CCD | Corporate ACH credit or debit | Up to one addenda record | Suitable when one short remittance reference is enough |
| CCD+ | CCD entry with one addenda record | Up to one addenda record | The receiving workflow must be able to read the remittance field |
| CTX | Corporate ACH credit or debit with richer remittance data | Up to 9,999 addenda records under the format | Requires compatible bank, file-processing, and accounting systems |

These descriptions are a high-level comparison. Availability, file requirements, and the formats supported by a business's banks or service providers can vary. Confirm the specific transaction type and addenda requirements with the ODFI, receiving institution, and ACH file processor before building a production workflow.

## What Information Can an Addenda Carry?

The field is limited in length for common PPD, CCD, and WEB addenda records, so businesses often use a compact reference instead of a full narrative. Examples may include:

- An invoice or purchase order reference
- A customer or supplier account reference
- A short description of the payment purpose
- A structured remittance reference agreed with the receiving business

The allowed information depends on the entry type and applicable rules. Some payments have specific addenda requirements or formats. Healthcare EFT transactions, for example, have a required remittance format in the relevant ACH records. Do not assume that free-form text is appropriate for every transaction.

If a remittance reference must be matched against an invoice, use a stable identifier that both the sender's and receiver's systems understand. Avoid placing several unrelated invoice numbers into one short field if the receiving process cannot reliably parse them. A CTX format may support multiple addenda records, but the receiver still needs software and procedures that can import and reconcile those records.

## Why Addenda Data May Not Appear on a Bank Statement

Sending an addenda record does not guarantee that every online banking screen, statement, or accounting export will display all of its contents. Nacha's developer guide notes that payment-related information may or may not be shown to the receiver, depending on bank capabilities and the method used to access the account.

The receiving organization may need to obtain a detailed ACH file, a bank reporting service, or a separate remittance advice to retrieve the information. Before relying on ACH addenda for automatic invoice matching, confirm:

1. Whether the sending bank supports the chosen format and addenda fields.
2. Whether the receiving bank receives and exposes the remittance data.
3. Whether the accounting or ERP system can ingest the relevant fields.
4. How longer CTX remittance details are linked to the payment and invoices.
5. What happens when data is missing, truncated, duplicated, or formatted unexpectedly.

A business should test a representative payment with its banks and accounting provider before depending on the data for reconciliation.

## How to Plan ACH Remittance Reconciliation

### Agree on the payment format first

The sender and receiver should confirm whether the payment will use CCD+, CTX, or another supported entry type. The ODFI may impose formatting, authorization, or file-submission requirements. A format that works for one bank relationship may not be available in another.

### Define a stable reference convention

Agree whether the addenda will carry an invoice number, remittance advice identifier, or another reference. Document allowed characters, separators, maximum lengths, and how multiple invoices will be represented. If the receiving system expects one format and the sender submits another, the payment may arrive while automatic matching fails.

### Reconcile the payment entry and addenda together

The receiving team should match the addenda to the associated ACH entry rather than treating the remittance text as a separate transaction. Use bank-provided trace or reference data together with the amount, date, account, and invoice details. Keep an exception queue for unmatched or incomplete records.

### Keep a separate remittance process when needed

If the addenda capacity or bank display is not sufficient for the receiver's process, send remittance details through an agreed secure channel in addition to the ACH payment. The payment amount and the invoice detail should still be reconciled to the same transaction reference.

## Common Problems and What to Check

**The payment arrived, but the invoice reference is missing.** Ask the receiving bank which ACH details are available for the entry and whether the addenda field is included in the account reporting service. Also confirm that the sender's file contained the expected addenda.

**The sender used CCD+, but the receiver expected CTX.** Confirm the agreed entry format with both banks and the accounting system. Do not assume that a CCD+ addenda record can hold the same remittance structure as a CTX payment.

**The addenda text was cut off or hard to read.** Review the sending bank's character, length, and formatting rules, then test how the receiving bank presents the data. Use concise, consistent references rather than relying on a long free-form description.

**The amount matches several invoices.** Use CTX or another bank-supported remittance process if the payment needs to reference multiple invoices. The receiving system must be able to associate each detail with the corresponding payment.

**The payment is returned.** An addenda record does not prevent a return or prove that the receiver's account is valid. The sender should obtain the bank's return information and follow its normal investigation process.

## Frequently Asked Questions

### Is an ACH addenda record another payment?

No. It carries information related to an ACH entry. The payment entry contains the credit or debit instruction; the addenda provides associated remittance information.

### What does CCD+ mean?

CCD+ commonly refers to a CCD entry accompanied by one addenda record. It can carry a short remittance reference, subject to the bank's processing rules and the receiver's ability to access the data.

### When should a business use CTX instead of CCD+?

CTX may be appropriate when a business needs multiple addenda records for more detailed remittance information, such as invoice-level references for a payment covering multiple invoices. Both sides' banks and systems must support the format and agree on its use.

### Will the receiver always see the addenda on its bank statement?

No. Display depends on the receiving bank's capabilities and access channel. Confirm whether the information is available in online banking, statement files, or a separate reporting service.

### Can an addenda record prove that an invoice is paid?

It can help identify the intended payment purpose, but it is not proof that a particular invoice has been settled. Reconcile the ACH transaction status, amount, and receiver account with the invoice and bank records.

## Summary

An ACH addenda record carries information related to a payment entry. CCD+ can include one addenda record, while CTX can support many records for more extensive business remittance details. The format alone does not guarantee that the receiver's bank statement or accounting system will display or match the data.

Before using addenda for automated reconciliation, confirm format support with both banks, agree on a consistent reference convention, and test the complete data flow. This article is for general educational purposes only and is not financial, legal, or accounting advice. Follow your bank's current ACH file specifications and applicable Nacha Operating Rules.
