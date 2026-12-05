---
title: "What Is an ACH Trace Number? How to Find and Use It"
date: 2026-12-05
slug: "what-is-an-ach-trace-number-how-to-find-it"
url: "/posts/英文/what-is-an-ach-trace-number-how-to-find-it/"
description: "Learn what an ACH trace number identifies, how its 15-digit format works, where to find it, and what information to provide when tracking a payment."
tags:
  - "ACH trace number"
  - "trace an ACH payment"
  - "ACH transaction ID"
  - "ACH payment status"
  - "bank transfer reference"
draft: false
categories:
  - "Payment Guides"
---

An **ACH trace number** is a reference assigned to an ACH entry by the Originating Depository Financial Institution (ODFI). It helps financial institutions and payment teams identify a particular entry in an ACH file and investigate its status.

The trace number is useful when asking a bank or payment provider to research an ACH credit or debit. It is not a public tracking code that lets anyone see the real-time location of funds, and it does not prove that a payment has settled or become available.

## What Does an ACH Trace Number Look Like?

The ACH Entry Detail Record includes a **15-digit Trace Number** in positions 80–94. Nacha’s ACH developer guide says it is assigned by the ODFI in ascending sequence and uniquely identifies each entry within a batch and the file.

The trace number is constructed from the first eight digits of the ODFI’s routing transit number, followed by a seven-digit entry detail sequence number. It is different from the Receiver’s routing number, which identifies the financial institution where the account is held. An ACH file also has other identifiers at the file and batch level.

## What Is an ACH Trace Number Used For?

Banks, Originators, and service providers can use the trace number to locate and discuss an entry. It may help when:

- A consumer is trying to locate a direct deposit or tax payment.
- A business is researching a supplier payment.
- An Originator is reviewing an ACH return or correction.
- A bank or processor is investigating a missing or delayed transaction.
- A business is reconciling payment records with bank reporting.

The trace number identifies the ACH entry; it does not independently explain the full outcome. A bank may need the amount, settlement date, account information, direction of payment, and Originator details to find the right record.

## Where Can You Find an ACH Trace Number?

The exact location depends on the bank, payroll provider, payment processor, or accounting system. Try these places:

1. **Bank transaction details.** Open the posted or pending ACH item and look for “trace,” “ACH reference,” or additional transaction details. Some consumer banking apps do not display the trace number.
2. **Payroll or benefits portal.** Direct-deposit information may show a trace or transaction reference, or it may direct you to the paying organization.
3. **Business bank reports.** Treasury portals and ACH reporting files often provide trace numbers for individual entries.
4. **Processor or ODFI reports.** If a business sends or receives ACH files through a provider, ask for the entry-level report or file details.
5. **Contact the Originator or bank.** If you cannot see the number, ask the institution handling the payment whether it can retrieve the trace number using the payment details.

Nacha’s consumer guidance recommends contacting the financial institution or organization involved in the payment for questions about a specific ACH transaction. Nacha itself does not process individual payments or have access to consumer payment records.

## What Information Should You Provide to Trace a Payment?

When contacting your bank or payment provider, provide enough detail to distinguish the entry from other transactions:

- Payment amount and currency
- Expected or actual settlement date
- Whether the payment is a credit or debit
- Originator or company name shown in the account
- Account ending digits, when requested through a verified channel
- ACH trace number, if available
- Payroll, invoice, or payment reference from the Originator

Do not send a full account number, login password, one-time verification code, or complete card details through an unsolicited email or message. Use the institution’s official app, website, or known phone number to ask for help.

## Trace Number vs. Other Payment References

| Reference | What it generally identifies | Commonly used by |
|---|---|---|
| ACH trace number | An individual ACH entry in the ACH file and processing records | Banks, Originators, processors, and treasury teams |
| Routing number | A financial institution or payment route | Account setup and payment routing |
| Account number | A customer’s deposit account at a financial institution | The account holder and authorized payment participants |
| Payroll or invoice ID | A record in an employer’s or seller’s system | Employer, merchant, customer, or accounting team |
| Card authorization code | A response reference for a card authorization | Merchant, processor, acquirer, or card issuer |
| Card Acquirer Reference Number (ARN) | A reference used to trace certain card transactions | Card issuers, acquirers, merchants, and processors |

A trace number is specific to ACH processing. If the payment was made by card, a card ARN or transaction reference may be more appropriate. The payment method determines which reference a bank or provider can use.

## What an ACH Trace Number Cannot Tell You

A trace number does not show a public, step-by-step map of a payment. It does not, on its own, tell you:

- Whether the payment is still pending, settled, posted, or available
- Why a receiving bank placed a hold or delayed posting
- Whether the customer authorized a debit
- Whether a payment was reversed, refunded, or returned
- The account holder’s identity or full account details

For the current status, ask the bank or Originator to look up the entry. Ask specifically whether it was submitted, accepted, settled, posted, or returned, because those are different events.

## How Businesses Can Use Trace Numbers in Reconciliation

Businesses that originate or receive ACH payments should store the trace number alongside the business’s own payment identifiers. It is often useful to retain:

- Customer, vendor, or payroll record ID
- Invoice or remittance reference
- Entry amount, direction, and effective date
- SEC Code and Originator name
- ACH trace number and any return information
- File and batch identifiers from the ODFI report

The internal record lets a support or finance team link a bank-side entry to its own ledger without treating the trace number as the business’s only record. If a payment was submitted with an error, the trace number can help the ODFI locate the original entry when determining whether a correction is available. For permitted corrections, see [ACH Reversal vs. ACH Return: What’s the Difference?](/posts/英文/ach-reversal-vs-ach-return-difference-guide/).

## Common Questions

### Is an ACH trace number the same as a confirmation number?

Not always. A provider may give a confirmation number for an instruction or file submission, while the ACH trace number identifies the individual entry in the ACH file. Ask the provider which reference it supplied.

### Is an ACH trace number always 15 digits?

The ACH Trace Number field in the Entry Detail Record is 15 numeric digits. A bank or app may display only part of a reference or use a different internal transaction ID, so the visible value may not look like the full ACH field.

### Can I use the trace number to track a payment online?

Usually, it is not a public tracking number. Give it to the bank, Originator, or payment provider through a verified support channel so they can search their records.

### Does a trace number mean the ACH payment went through?

No. It identifies an entry, but the status could still depend on processing, settlement, posting, or a later return. Ask the relevant institution for the current status.

### What should I do if the Originator cannot provide a trace number?

Ask the Originator for the submission or settlement date and its payment reference. The bank or provider may be able to research the entry with those details. For a missing direct deposit, contact both the employer or agency and the bank as appropriate.

## Summary

An ACH trace number is a 15-digit reference assigned to an entry by the ODFI. It helps banks and payment teams locate an ACH transaction in processing records, but it is not a public tracking link and does not prove that funds are available.

Find it in transaction details or provider reports, or ask the Originator or bank to retrieve it. When requesting help, share the amount, date, payment direction, Originator, and trace number if known. This article is general educational information, not banking, legal, or accounting advice. Contact the financial institution involved for transaction-specific status.

## Sources

- [Nacha ACH Guide for Developers: ACH File Details](https://achdevguide.nacha.org/ach-file-details)
- [Nacha ACH Guide for Developers: ACH File Overview](https://achdevguide.nacha.org/ach-file-overview)
- [Federal Reserve Financial Services: Payment Trace Request](https://www.frbservices.org/resources/financial-services/fedach-services-resources/exception-resolution-service-quick-reference-guide-qrg/exception-resolution-service-case-types/payment-trace-request-ptr/)
- [Nacha: Consumer FAQs on ACH Payments](https://www.nacha.org/content/consumer-faqs-ach-payments)
