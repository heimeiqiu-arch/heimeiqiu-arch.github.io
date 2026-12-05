---
title: "Verification of Payee (VoP): Match, Close Match, No Match"
date: 2026-12-05
slug: "what-is-verification-of-payee-vop-match-no-match-guide"
url: "/posts/英文/what-is-verification-of-payee-vop-match-no-match-guide/"
description: "Learn how Verification of Payee checks an IBAN against a payee name, what match results mean, and what to do before authorising a SEPA transfer."
tags:
  - "Verification of Payee"
  - "VoP check"
  - "IBAN name verification"
  - "SEPA payment safety"
  - "No Match bank transfer"
draft: false
categories:
  - "Payment Guides"
---

**Verification of Payee (VoP)** is a check that compares the payment account identifier supplied for a transfer, such as an IBAN, with the name or other identifier associated with the intended payee. The check is performed between the payer's PSP and the payee's PSP before the payer authorises a credit transfer.

A VoP result helps a payer spot some payment-detail mismatches before sending a SEPA Credit Transfer (SCT) or SEPA Instant Credit Transfer (SCT Inst). It is not a guarantee that the payee is trustworthy, that the payment request is genuine, or that the funds can be recovered if the payer proceeds with incorrect details.

## What Does a VoP Check Compare?

The payer enters the payee's account identifier and name in the payment flow. The payer's PSP sends those details to the payee's PSP, which compares them with information held for the account. Depending on the payment channel and available data, an additional unambiguous identifier, such as a company number or Legal Entity Identifier, may be used.

The result is returned before authorisation so the payer can review the match status. Under the EU Instant Payments Regulation, covered PSPs must offer the verification service to payers free of charge for standard and instant credit transfers, under the relevant implementation dates and rules.

## VoP Results at a Glance

| Result | What it generally indicates | Practical next step |
|---|---|---|
| Match | The submitted payee details match the information used by the responding PSP | Review the amount and payment purpose; a match does not verify the request's legitimacy |
| Close Match | The submitted name is similar but not identical to the name on the account; the PSP may show the registered name | Check whether the difference is an expected abbreviation, spelling variation, or a different account holder |
| No Match | The submitted account and name do not match the payee information held by the PSP | Stop and independently confirm the account and payee details |
| Verification check not possible | The PSP could not produce a match result, for example because the account or service could not be checked | Confirm the details with the payee through a trusted channel or ask the bank what caused the result |

Exact messages and display wording vary by PSP. The EPC's current VoP scheme rulebook (version 2.0, published November 27, 2026) defines response types and requires the payer's PSP to communicate non-match results and, where applicable, the payee name for a close match.

## What Should You Do With a Close Match?

A close match may result from a legitimate difference, such as a company's registered name appearing instead of its trading name, a middle name, punctuation, or an account held jointly. It may also reveal that the account is not held by the intended payee.

Do not assume the difference is harmless. Review the suggested name, compare it with the beneficiary's verified records, and contact the payee using a phone number or contact method already on file. If a supplier has sent changed bank details, verify the change with a known contact independently. Avoid using only a phone number or link in the same message that requested the change.

## What Should You Do With a No Match?

A no-match response is a warning that the entered payee and account details do not correspond as expected. It does not necessarily tell the payer why the mismatch occurred, and it does not identify whether the cause is a typo, a different legal name, or a fraudulent instruction.

Before authorising the payment:

1. Recheck the IBAN and payee name character by character.
2. Confirm the intended account holder's legal or registered name.
3. Ask the payee to confirm the account details using an established communication channel.
4. For an invoice or supplier change, call a known contact or use an established vendor portal.
5. If the mismatch remains unexplained, contact your PSP before proceeding.

The system is designed to inform the payer. It does not necessarily prevent the payer from authorising a transfer after a warning. The EPC says the payer decides whether to proceed based on the result; a PSP must not block the transfer solely because of a VoP result. A payer who disregards a warning may face the risk of sending funds to an account that does not belong to the intended payee.

## What If Verification Is Not Possible?

A verification check may not be possible if the receiving PSP cannot respond, the account identifier is incomplete or not managed by that PSP, or the verification service is unavailable. In this case, a missing result is not a confirmation that the beneficiary details are correct.

Use the payment receipt, prior trusted records, and direct confirmation from the payee. For an urgent or high-value payment, ask the PSP what it can confirm about the receiving account and what alternative checks are available. Do not treat “verification not possible” as equivalent to “match.”

## VoP Does Not Detect Every Scam

A match result only indicates that the supplied details align with information used by the receiving PSP. Scammers can still provide a matching account they control, impersonate a real supplier, or exploit a payer's decision to proceed after a warning.

VoP also does not replace:

- Confirming that the payment request came from the intended person or business.
- Checking the invoice, amount, due date, and purpose.
- Using an approved internal payment-approval process.
- Verifying bank-detail changes independently.
- Asking the PSP to investigate a payment that may have been sent to the wrong account.

An IBAN identifies an account in a country-specific standard, while a BIC identifies an institution. For a short comparison, see [IBAN vs. SWIFT/BIC: Which Details Do You Need?](/posts/英文/iban-vs-swift-bic-international-payment-details/).

## Who Offers VoP and When?

The EU Instant Payments Regulation requires covered PSPs to offer VoP for euro credit transfers. The main deadlines for PSPs in euro-area Member States were October 9, 2025; non-euro Member States have a later deadline of July 9, 2027. Different timelines apply to some payment institutions and electronic money institutions.

The precise implementation depends on the PSP, the country, the payment channel, and the transaction context. VoP applies to standard and instant credit transfers; it is not a general verification service for every payment type such as card payments, direct debits, or cash transfers. Check with your bank or PSP to see how the service appears in your transfer flow.

## Common Questions

### Is VoP the same as verifying that a bank account is open?

No. The service compares the payment details supplied by the payer with information associated with the payee account. It does not provide a full account-validation report or prove that the account is safe to pay.

### Does a match mean the payment is safe?

No. A match does not verify the invoice, the sender's identity, or the business relationship. Independently confirm unexpected payment requests and account changes.

### Can I still make a payment after a no-match result?

The result informs the payer, who decides whether to proceed. The PSP must not prevent a credit transfer solely because of a VoP outcome under the EPC scheme rules. Proceed only after resolving the mismatch and understanding the risk.

### Is Verification of Payee free?

For payment users of PSPs covered by the EU Instant Payments Regulation, the verification service must be offered free of charge to the payer. Confirm the service and applicable rules with your provider.

### Does VoP apply to instant payments only?

No. The EU requirement covers standard and instant euro credit transfers for the relevant PSPs. A provider may present the result differently depending on its payment channel.

### What if a supplier tells me to ignore the warning?

Pause and verify the bank-detail change using a known contact method. Do not rely only on email, messaging apps, or contact information in the payment-change request.

## Summary

Verification of Payee checks whether an account identifier and payee name match before a payer authorises a SEPA credit transfer. A match, close match, no match, or unavailable result should be read carefully. VoP can help reveal some errors, but it does not prove a payment request is genuine or guarantee recovery. Independently confirm discrepancies and unexpected bank-detail changes before sending funds.

This article is general educational information, not legal, financial, or banking advice. Check the current EPC scheme materials, applicable law, and your PSP's instructions for a specific payment.

## Sources

- [European Central Bank: Instant Payments Regulation](https://www.ecb.europa.eu/paym/retail/instant_payments/html/instant_payments_regulation.en.html)
- [European Payments Council: Verification of Payee Scheme](https://www.europeanpaymentscouncil.eu/what-we-do/other-schemes/verification-payee-vop)
- [EPC: Verification of Payee Scheme Rulebook](https://www.europeanpaymentscouncil.eu/document-library/rulebooks/verification-payee-scheme-rulebook)
- [EPC FAQ: What Should a PSP Do With a No Match or Verification Not Possible Result?](https://www.europeanpaymentscouncil.eu/faq/verification-payee-scheme/rulebook/what-should-psp-do-not-do-when-no-match-or-verification)
- [EUR-Lex: Regulation (EU) 2024/886](https://eur-lex.europa.eu/eli/reg/2024/886/oj)
