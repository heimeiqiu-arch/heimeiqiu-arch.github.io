---
title: "ACH SEC Code WEB vs. PPD: How Are They Different?"
date: 2026-12-05
slug: "ach-sec-code-web-vs-ppd-consumer-ach-guide"
url: "/posts/英文/ach-sec-code-web-vs-ppd-consumer-ach-guide/"
description: "Understand the difference between ACH WEB and PPD SEC Codes, including authorization channels, online debit validation, and when businesses should ask their ODFI."
tags:
  - "ACH WEB SEC Code"
  - "ACH PPD SEC Code"
  - "ACH SEC Codes"
  - "WEB debit"
  - "ACH authorization"
draft: false
categories:
  - "Payment Guides"
---

**WEB** and **PPD** are Standard Entry Class (SEC) Codes used for certain ACH payments to consumer accounts. They describe aspects of how an entry is authorized and processed. They do not identify the payment provider, guarantee approval, or serve as a substitute for valid customer authorization.

In broad terms, a PPD entry is a consumer credit or debit based on written authorization. A WEB debit is a consumer debit authorized through the internet or a wireless network. The right code depends on the transaction and authorization process, including certain rules for standing authorizations and later payment instructions.

## WEB vs. PPD: Quick Comparison

| Feature | WEB | PPD |
|---|---|---|
| Common name | Internet-Initiated/Mobile Entry | Prearranged Payment and Deposit |
| Typical use | A consumer debit authorized through the internet or wireless network | A single or recurring consumer credit or debit authorized in writing |
| Can it be single or recurring? | Yes | Yes |
| Typical examples | Online bill payment or a debit authorized through a website or app | Direct deposit, payroll, or a consumer bill debit with written authorization |
| Special account validation | WEB debit Originators must include account validation in a commercially reasonable fraud-detection system for first use or account-number changes | No identical WEB-specific account-validation requirement attaches merely because an entry is PPD |
| Does it prove authorization? | No. The Originator must retain appropriate authorization evidence | No. The Originator must retain appropriate authorization evidence |

Nacha’s [ACH Guide for Developers](https://achdevguide.nacha.org/how-ach-works) explains that WEB covers internet- or mobile-authorized consumer debits and that PPD covers consumer credits or debits authorized in writing. SEC Codes generally indicate the transaction’s consumer or corporate nature, whether it is single or recurring, and the record format used.

## What Is the WEB SEC Code?

The **WEB SEC Code** identifies a qualifying Internet-Initiated/Mobile Entry. For a consumer debit, WEB generally applies when authorization is communicated through the internet or a wireless network rather than orally through a telephone call. A payment started in a website or mobile application may be a WEB debit, but businesses need to consider the actual authorization and initiation model, not simply where a user views the account.

Nacha requires Originators of WEB debit entries to use a commercially reasonable fraudulent-transaction detection system. The rule makes **account validation** part of this system when an account number is used for the first time or is changed. The minimum standard is to determine that the account is valid, open, and can accept ACH entries. Nacha does not require one specific technology or automatically require ownership verification in every case; the appropriate controls depend on the Originator’s circumstances and risk profile.

Methods may include a prenotification, micro-entry verification, a validation service, or other commercially reasonable approaches. See [ACH Prenote vs. Micro-Entry: Account Verification and Its Limits](/posts/英文/ach-prenote-vs-micro-entry-account-validation-guide/) for how those two methods differ. Validation of an account number is distinct from authenticating the customer and obtaining authorization for the debit.

## What Is the PPD SEC Code?

The **PPD SEC Code** identifies a Prearranged Payment and Deposit Entry. It may be a single or recurring credit or debit to a consumer account, based on appropriate written authorization. Examples include direct deposit and some consumer bill payments.

PPD is not a catch-all for payments that are “prearranged” in everyday language. The Originator needs to examine how the customer authorized the entry and the transaction rules that apply. Certain standing-authorization arrangements can allow flexibility between consumer SEC Codes for particular subsequent entries, while other rules specify how an entry must be coded. The Originator should have its ODFI or ACH processor confirm the code for the complete payment flow.

## Does an Online Payment Always Use WEB?

Not every payment connected to a website should automatically be labeled WEB. The SEC Code depends on the payment type and how the authorization or individual payment instruction is communicated. For example, Nacha materials distinguish a debit authorization received through an online or wireless channel from an oral authorization received through a telephone call. Some standing-authorization cases have specific options for later entries, but those options depend on the authorization terms and how the later payment is initiated.

The Originator should document the user journey: where the authorization is presented, how the customer communicates agreement, whether each payment needs an affirmative instruction, and whether a recurring schedule is already established. A processor’s checkout page alone does not answer all of those questions.

## WEB and PPD Authorization Are Different Questions from Account Validation

Choosing an SEC Code does not by itself establish that the customer authorized the payment. Originators are responsible for obtaining authorization that meets the applicable rules and retaining evidence as required.

For WEB debits, account validation asks whether the account number represents a valid, open account that can accept ACH entries. That is a separate question from whether the person is entitled to use the account, whether the person authenticated successfully, or whether the person agreed to the debit terms. Nacha notes that an Originator may need more rigorous controls depending on its own business model and risk profile.

A good process keeps separate records for:

- The customer’s authorization and its version or effective date
- The account information used for the entry
- The validation method and result, where applicable
- The transaction amount, schedule, and SEC Code
- Changes to customer instructions or bank-account details

## Practical Checklist for Originators

Before submitting consumer ACH entries:

1. **Map the authorization flow.** Identify whether the customer gave written authorization, communicated it via internet or wireless network, used an oral telephone authorization, or later initiated an entry under a standing authorization.
2. **Confirm the SEC Code with the ODFI.** Provide the real customer journey and entry type; do not choose a code based only on a marketing label or a vendor’s generic recommendation.
3. **Validate first-use WEB debit account numbers.** Use a method that meets the commercially reasonable standard for the facts and risk profile, and repeat validation when the account number changes.
4. **Do not confuse validation with authorization.** Keep evidence for both processes as applicable.
5. **Retain records.** Preserve the authorization, account-change history, validation outcome, entry data, and relevant customer communications.
6. **Review returns and notices.** If an entry is returned or a Notification of Change is received, follow the ODFI’s handling procedures before future submissions.
7. **Recheck when the product changes.** A shift from a recurring debit to a customer-initiated payment, or a change in the online flow, may affect classification.

## Common Questions

### Is WEB only for recurring payments?

No. A qualifying WEB debit may be a single entry or a recurring entry. The way authorization is received helps determine whether WEB is appropriate.

### Is PPD only for direct deposit?

No. PPD may identify a single or recurring credit or debit to a consumer account when the entry meets the applicable authorization requirements. Direct deposit is a common PPD credit example, but it is not the only use.

### Does a mobile app payment use WEB?

It may. WEB includes qualifying internet- or wireless-authorized consumer debits. The Originator should confirm the specific authorization and initiation flow with its ODFI.

### Does the WEB Code itself validate the bank account?

No. The code identifies the entry type. For covered WEB debits, the Originator must separately include account validation in its commercially reasonable fraud-detection system for first use or account-number changes.

### Can a business use PPD for an authorization completed online?

Some standing-authorization situations have specific SEC Code flexibility for subsequent entries. The answer depends on the terms and how each entry is initiated. Confirm the exact scenario with the ODFI rather than assuming all online authorizations are PPD or all must be WEB.

## Summary

WEB and PPD are different ACH SEC Codes used in consumer transactions. WEB commonly identifies a consumer debit authorized through the internet or a wireless network; PPD identifies a single or recurring consumer credit or debit based on written authorization. The SEC Code should follow the actual authorization and entry flow.

For WEB debits, first-use and changed account numbers require account validation as part of a commercially reasonable fraud-detection system. Validation, identity checks, and payment authorization remain separate controls. This article is general educational information, not legal, banking, or compliance advice. Consult the current Nacha Operating Rules and your ODFI for transaction-specific decisions.

## Sources

- [Nacha ACH Guide for Developers: How ACH Works](https://achdevguide.nacha.org/how-ach-works)
- [Nacha ACH Guide for Developers: ACH File Details](https://achdevguide.nacha.org/ach-file-details)
- [Nacha: Supplementing Fraud Detection Standards for WEB Debits](https://www.nacha.org/rules/supplementing-fraud-detection-standards-web-debits)
- [Nacha: Account Validation Resource Center](https://www.nacha.org/content/account-validation-resource-center)
- [Nacha: Meaningful Modernization](https://www.nacha.org/rules/meaningful-modernization)
