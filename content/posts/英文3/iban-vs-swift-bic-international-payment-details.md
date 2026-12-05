---
title: "IBAN vs. SWIFT/BIC: Which Details Do You Need?"
date: 2026-12-05
slug: "iban-vs-swift-bic-international-payment-details"
url: "/posts/英文/iban-vs-swift-bic-international-payment-details/"
description: "Learn what an IBAN and SWIFT/BIC identify, how they differ, and what to verify when preparing an international bank transfer."
tags:
  - "IBAN vs SWIFT BIC"
  - "IBAN international transfer"
  - "SWIFT BIC code"
  - "international payment details"
  - "beneficiary bank details"
draft: false
categories:
  - "Payment Guides"
---

An **IBAN** and a **SWIFT/BIC** identify different things in an international payment. An IBAN identifies a bank account in an ISO-standardized format used by participating countries. A BIC identifies a business party, such as a financial institution, for addressing messages and routing transactions.

They are not interchangeable. A payment may require an IBAN, a BIC, both, or different local account and bank identifiers. The required fields depend on the destination country, currency, payment route, and the sending and receiving banks. Always use the beneficiary bank's official instructions.

## IBAN vs. SWIFT/BIC at a Glance

| Detail | What it identifies | Typical role |
|---|---|---|
| IBAN | An individual account at a financial institution in a country with an IBAN format | Helps identify the beneficiary's account for cross-border processing |
| BIC (often called SWIFT code) | A financial or other business institution, and optionally an organizational unit or branch | Helps identify or address an institution in a payment message |
| Local account number | An account using the destination country's domestic format | May be required where the country or bank does not use IBAN |
| Local bank code | A local clearing or institution identifier, where required | Helps route a domestic or cross-border payment within that market |

The IBAN includes structured country-specific account information, including a bank identifier within its format. The BIC is a separate institution identifier. One does not replace the other when the beneficiary's instructions request both.

## What Is an IBAN?

IBAN stands for **International Bank Account Number**. It is an ISO 13616 account-number standard designed to make account information easier to exchange and process for cross-border payments. The format varies by country.

An IBAN starts with a two-letter country code and check digits, followed by a country-specific Basic Bank Account Number (BBAN). Depending on the national format, that BBAN contains account and bank-identification information. The exact length and composition differ between countries.

A format or check-digit validation can identify some typing errors, but it does not prove that an account is open, belongs to the intended beneficiary, or will accept a payment. Confirm the full IBAN with the recipient or bank through a trusted channel.

## What Is a SWIFT/BIC?

BIC stands for **Business Identifier Code**. It is an ISO 9362 standard used to identify business parties and to address or route business transactions. Financial institutions often use BICs in international payment instructions; many people call the code a “SWIFT code.”

A BIC has eight characters, with an optional three-character element that can identify an organizational unit or branch. A valid BIC identifies a business party, but not the beneficiary's personal or business account. A payment instruction may therefore require both a beneficiary account identifier and an institution identifier.

Not every BIC is connected to the SWIFT network. Do not assume that seeing a BIC on a directory entry proves a bank can receive a particular payment through the route you intend. The sending bank or beneficiary bank can confirm which identifier to use.

## Why an International Payment May Need Both

A cross-border payment can need to identify both:

1. **Where the money should be credited:** the beneficiary's account, often identified by an IBAN where that standard is used.
2. **Which institution should receive or route the instruction:** the beneficiary bank or another institution, identified by a BIC or a local bank code as required.

Some payment schemes can determine or derive a bank identifier from the account identifier. For example, the European Payments Council explains that for euro credit transfers and direct debits within SEPA, payment service users generally are not asked to provide the payer's or payee's BIC under the “IBAN-only” rule. That does not mean a BIC is unnecessary for every international wire, currency, or route. Follow the instructions for the exact transfer.

## IBAN vs. BIC Examples by Payment Context

### Euro payment within SEPA

A euro transfer within SEPA may use the beneficiary's IBAN without requiring the customer to enter a BIC, depending on the payment service and instructions. The bank may determine the relevant institution information from the IBAN. Confirm the required fields in the sending bank's form.

### International wire outside SEPA

A bank may request the beneficiary's IBAN or local account number and the beneficiary bank's BIC. It may also request an intermediary bank's information for the particular currency or route. Use the exact fields supplied by the beneficiary's bank.

### Payment to a country without an IBAN format

Some countries do not use the IBAN standard. Their banks may instead require a local account number, routing code, sort code, transit number, or another domestic identifier, along with a BIC or other payment-routing data. Do not try to convert a local account number into an IBAN.

## How to Check Beneficiary Details

Before initiating an international transfer:

1. **Get the details from the beneficiary's bank or an established business contact.** Do not rely on a search result or a payment instruction copied from an unknown message.
2. **Confirm whether an IBAN is used for the destination account.** If the bank provides a local account format, use that format instead.
3. **Check the BIC separately.** Verify whether the form requests the beneficiary bank's BIC, an intermediary BIC, or a local code.
4. **Confirm the currency and route.** A bank may request different instructions depending on whether the transfer is in euros, dollars, or another currency.
5. **Review any intermediary bank fields.** Enter them only when required by the beneficiary's official instructions or the sending bank.
6. **Independently verify changes.** If a supplier changes its account or BIC, call a contact number already on file or use another trusted channel.
7. **Save the payment receipt and reference.** Bank references help with reconciliation and investigations but do not prove that the beneficiary's account has been credited.

The IBAN and BIC are technical identifiers, not substitutes for verifying the payee. A valid-looking number can still be the wrong account or the wrong bank for the payment.

## Common Mistakes

- **Putting a BIC in the account-number field:** the BIC identifies a business party; it is not the beneficiary's account number.
- **Assuming every international transfer uses IBAN:** destination markets and payment systems differ.
- **Assuming an IBAN replaces the BIC everywhere:** some schemes support IBAN-only processing, while other routes request a BIC.
- **Using an intermediary's details in the beneficiary bank field:** follow the sending bank's field labels and the recipient bank's instructions.
- **Treating a successful format check as proof of ownership:** syntax and check digits do not establish who controls an account.
- **Reusing details from an old payment:** beneficiary banks can update their instructions; verify the current details before a new or changed payment.

For more on how correspondent and intermediary banks participate in a payment route, read [Correspondent Bank vs. Intermediary Bank: What’s the Difference?](/posts/英文/correspondent-bank-vs-intermediary-bank-international-payments/).

## Common Questions

### Is an IBAN the same as an account number?

An IBAN is a standardized international account identifier that includes a country-specific structure and the underlying basic account number information. It is not a separate bank-routing code like a BIC. Use the full identifier the beneficiary bank provides.

### Is a SWIFT code the same as a BIC?

“SWIFT code” is a common name for a BIC used in payment instructions. The standard name is Business Identifier Code. The exact BIC to use depends on the bank and payment route.

### Does every international payment need an IBAN and BIC?

No. Requirements vary by destination country, currency, payment type, and bank. Some SEPA euro payments use the IBAN-only approach, while other routes may ask for both an IBAN and BIC or for local identifiers.

### Does a valid IBAN guarantee the payment reaches the correct person?

No. Validation may check structure or check digits, but it does not establish that the account belongs to the intended person or business. Verify the beneficiary's details independently.

### Can I use an IBAN to find the BIC?

A financial institution or payment provider may be able to derive or verify a related BIC from an IBAN using reference data. Do not rely on an unverified lookup to choose a route; confirm the required identifier with the sending or beneficiary bank.

### What should I do if the recipient gives me an IBAN but the bank asks for a local account number?

Do not guess or reformat the details. Ask the beneficiary's bank which account identifier applies to the requested transfer and give that information to the sending bank.

## Summary

An IBAN identifies an account in a standardized, country-specific format. A BIC identifies an institution or business party. Depending on the payment route, an international transfer may require one, both, or different local identifiers. Confirm current beneficiary instructions through trusted channels and do not treat a formatting check as proof of account ownership.

This article is general educational information, not financial, banking, or legal advice. Payment identifier requirements vary by country, currency, and payment service.

## Sources

- [SWIFT: International Bank Account Number (IBAN)](https://www.swift.com/standards/data-standards/iban-international-bank-account-number)
- [SWIFT: Business Identifier Code (BIC)](https://www.swift.com/standards/data-standards/bic-business-identifier-code)
- [SWIFT: IBAN Registry](https://www.swift.com/standards/data-standards/iban-international-bank-account-number)
- [European Payments Council: IBAN and BIC in SEPA Schemes](https://www.europeanpaymentscouncil.eu/what-we-do/epc-payment-scheme-management/schemes-rely-global-open-standards)
