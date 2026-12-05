---
title: "ACH Company ID vs. Company Entry Description: What Do They Mean?"
date: 2026-12-05
slug: "ach-company-id-vs-company-entry-description-guide"
url: "/posts/英文/ach-company-id-vs-company-entry-description-guide/"
description: "Understand the difference between an ACH Company Identification number and Company Entry Description, including the 2026 PAYROLL and PURCHASE requirements."
tags:
  - "ACH Company ID"
  - "Company Entry Description"
  - "ACH batch header"
  - "PAYROLL ACH"
  - "PURCHASE ACH"
draft: false
categories:
  - "Payment Guides"
---

ACH files use several fields that may look like they identify the same thing. **Company Identification** helps identify the Originator, while **Company Entry Description** describes the purpose of a batch of entries. One is an identifier; the other is a short purpose label.

The two fields appear in different positions in the Company/Batch Header Record. Nacha's ACH developer guide lists Company Identification in positions 41–50 and Company Entry Description in positions 54–63. The first is assigned by the Originating Depository Financial Institution (ODFI); the second is supplied by the Originator and can contain up to 10 characters.[Nacha ACH Guide for Developers: ACH File Details](https://achdevguide.nacha.org/ach-file-details)

As of March 20, 2026, Nacha also requires standardized Company Entry Descriptions for certain payroll credits and consumer e-commerce purchase debits. Those labels do not apply to every ACH payment and do not replace the Company ID.[Nacha: Company Entry Descriptions](https://www.nacha.org/rules/risk-management-topics-company-entry-descriptions)

## What Is an ACH Company ID?

In ACH file terminology, Company Identification is a batch-header field used to identify the Originator. It is a 10-character value assigned by the ODFI. Depending on the arrangement, it may be displayed in a bank's transaction details or used by participants to recognize the sender of an ACH entry.

Company Identification is not the same as:

- The Originator's display name or consumer-facing brand
- A bank account number
- A routing number
- A merchant category code
- The short description shown on a statement

The Originator's legal or recognizable company name is carried in a separate Company Name field. A payment processor or service provider may also appear in the broader payment chain without being the Originator identified in the ACH batch. If a statement shows an unfamiliar name or identifier, use the bank's official transaction details and the merchant's verified contact channel to investigate. Do not assume that an unfamiliar Company ID alone proves a payment was unauthorized.

## What Is the Company Entry Description?

Company Entry Description is a short text field used to describe the purpose of the ACH batch. It is up to 10 characters long. In many cases, the Originator chooses a concise label, but Nacha rules require specific descriptions for certain payment types.

The description is shared at the batch level, rather than serving as a long note unique to every payment entry. ACH files group entries based on information such as SEC Code, effective entry date, Company ID, and batch description. If those batch-level details differ, the entries may need to be placed in separate batches under the ODFI's file-processing requirements.

The statement text visible to a consumer may not exactly match the Company Entry Description in the ACH file. The receiving bank may truncate, reformat, or combine information when displaying a transaction. A 10-character field is also not a secure place for passwords, full account numbers, card data, or other sensitive information.

## The 2026 PAYROLL and PURCHASE Requirements

Nacha's standardized Company Entry Description requirements for **PAYROLL** and **PURCHASE** became effective on March 20, 2026. They apply to defined transaction types, not to all ACH credits, debits, or online payments.

### PAYROLL

Originators must use **PAYROLL** for PPD credit entries to consumer accounts that pay wages, salaries, and similar employment compensation. Nacha's examples include tips, bonuses, and commissions. The standard label is intended to help receiving institutions identify compensation-related ACH credits for monitoring and risk-management purposes.

PAYROLL is a payment-purpose label. Nacha states that its use does not represent or guarantee the receiver's employment status for legal or tax purposes. It also should not be applied merely because a business payment is recurring or sent to an individual; the underlying transaction must fit the rule's defined purpose.

### PURCHASE

Originators must use **PURCHASE** for covered consumer e-commerce purchases of goods. Nacha defines the covered transaction as a debit entry authorized by a consumer for the online purchase of tangible goods, including certain recurring purchases first authorized online. The applicable entry generally uses the WEB debit SEC Code, subject to a specific allowance involving standing authorization and TEL.

A service subscription, software license, or other online service is not automatically a PURCHASE simply because the customer checked out on a website. The rule's defined scope concerns online purchases of goods. Originators should confirm the correct SEC Code and Company Entry Description with their ODFI or ACH file processor.

Nacha explains that the ODFI is not required to police whether an Originator used PURCHASE accurately. Receiving institutions may use the standardized labels in their monitoring, but they are not required to take a particular action solely because a label is present.

## Company ID vs. Company Entry Description

| Field | Company Identification | Company Entry Description |
|---|---|---|
| Main purpose | Identifies the Originator in the ACH batch | Describes the payment purpose |
| Batch-header positions | 41–50 | 54–63 |
| Length | 10 characters | Up to 10 characters |
| Set or assigned by | Assigned by the ODFI | Usually selected by the Originator; some uses are rule-defined |
| Example | An ODFI-assigned Originator ID | PAYROLL, PURCHASE, or another permitted description |
| Does it prove authorization? | No | No |

Both fields provide context for ACH processing. Neither one by itself proves that the account holder authorized a debit, that a payment was correctly classified, or that an invoice has been satisfied.

## What Should Consumers Check When an ACH Debit Looks Unfamiliar?

1. **Review the full transaction details.** Check the date, amount, statement descriptor, and any bank-provided Company ID or ACH reference.
2. **Compare the transaction with recent activity.** Consider purchases, subscriptions, insurance, utilities, payroll-related items, and payments handled through a service provider.
3. **Ask the bank what information is available.** The bank may be able to explain the Company ID, Company Entry Description, SEC Code, or trace information associated with the entry.
4. **Contact the Originator through a known channel.** Use a prior invoice, official website, or established customer-service contact. Do not rely only on a phone number in a suspicious email.
5. **Contact the account-holding bank if you still believe the debit was unauthorized.** Explain the facts and ask about the bank's dispute process and deadlines.

A Company Entry Description can help explain a payment, but it is not a substitute for checking the authorization and account records.

## What Should an ACH Originator Confirm?

Before submitting a file, an Originator or its service provider should:

- Obtain the correct Company ID from its ODFI and use it consistently.
- Use a Company Entry Description that matches the actual purpose and applicable rule.
- Apply PAYROLL or PURCHASE only to transactions within the defined scope.
- Group entries according to the ODFI's requirements for SEC Code, date, Company ID, and description.
- Test how statement reporting and downstream accounting systems display or ingest the fields.
- Keep a record connecting each batch and entry to the underlying customer authorization, order, or invoice.

The Entry Description is not a replacement for addenda remittance data. An Originator that needs to attach invoice-level details should confirm the appropriate ACH addenda format and the receiving bank's ability to process it. See [What Is an ACH Addenda Record? CCD+ vs. CTX Remittance Data](/posts/英文/ach-addenda-record-ccd-plus-vs-ctx-remittance-guide/).

## Frequently Asked Questions

### Is an ACH Company ID the same as a routing number?

No. Company Identification identifies the Originator in an ACH batch and is assigned by the ODFI. A routing number identifies a financial institution or payment route.

### Does the Company Entry Description always appear on the consumer's bank statement?

Not necessarily. The receiving bank may truncate or reformat transaction information. Ask the bank which ACH fields it can provide for a specific entry.

### Does PAYROLL prove that the receiver is an employee?

No. It is a standardized purpose description for covered compensation credits. Nacha states that it is not a representation or warranty about the receiver's employment status.

### Should every online purchase use PURCHASE?

No. The requirement applies to defined consumer e-commerce purchases of goods. An online service payment or SaaS subscription is not automatically in scope.

### Can an Originator choose any 10-character Company Entry Description?

Not in every case. Many entries use an Originator-selected description, but some transaction types have required descriptions under Nacha rules. Confirm the applicable requirements with the ODFI.

## Summary

Company Identification and Company Entry Description are different ACH batch-header fields. Company ID identifies the Originator; Entry Description labels the payment purpose. Since March 20, 2026, PAYROLL and PURCHASE are required for specific classes of ACH transactions, but they are not universal labels for all payments.

Consumers can use these fields as clues when reviewing an ACH debit, while Originators should apply them according to the transaction's actual purpose and the ODFI's file specifications. This article is for general educational purposes only and is not legal, tax, accounting, or banking advice. Consult your financial institution and the current Nacha Operating Rules for transaction-specific requirements.
