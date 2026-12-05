---
title: "SEPA Direct Debit Core vs. B2B: What’s the Difference?"
date: 2026-12-05
slug: "sepa-direct-debit-core-vs-b2b-sdd-scheme-guide"
url: "/posts/英文/sepa-direct-debit-core-vs-b2b-sdd-scheme-guide/"
description: "Compare SEPA Direct Debit Core and B2B schemes, including eligible payers, mandate checks, refund treatment, and business setup."
tags:
  - "SEPA Direct Debit Core vs B2B"
  - "SDD Core"
  - "SDD B2B"
  - "SEPA direct debit mandate"
  - "SEPA business payments"
draft: false
categories:
  - "Payment Guides"
---

SEPA Direct Debit (SDD) has two main schemes: **SDD Core** and **SDD Business-to-Business (B2B)**. Both let a creditor collect euro payments from a payer's account under a mandate, but they differ in who can use the scheme, how the payer's bank handles mandate data, and whether an authorised collection can be refunded under the scheme.

The choice is not just a label a biller selects for convenience. The payer's account type and eligibility, the mandate, the participating payment service providers (PSPs), and their procedures all matter. Confirm the suitable scheme with the creditor and both banks before setting up collections.

## SDD Core vs. SDD B2B at a Glance

| Feature | SDD Core | SDD B2B |
|---|---|---|
| Typical payer | Consumers; businesses may also use the scheme | Business/non-consumer payers eligible to opt out of the refund right under applicable law |
| Creditor | Businesses and other eligible billers | Businesses and other eligible billers |
| Mandate | Payer authorises collections under the Core scheme | Payer authorises collections under the B2B scheme |
| Payer bank mandate handling | The payer PSP receives mandate-related information with the first collection and does not perform the same mandate registration checks as under B2B | The payer PSP must confirm and register mandate data and check collections against the stored information |
| Refund for an authorised collection | A payer can request a refund within eight weeks without giving a reason under the scheme | No refund right for an authorised collection under the scheme |
| Unauthorised collection | A refund request can be made up to 13 months after the debit under EPC guidance | The B2B mandate confirmation process is designed to establish the authorised mandate; contact the PSP immediately about a disputed or unauthorised collection |

The scheme rules and local laws can affect a specific case. “No refund for an authorised collection” under B2B should not be interpreted as meaning that an unauthorised transaction, processing error, or legal claim can never be raised.

## What Is SEPA Direct Debit Core?

SDD Core is the scheme commonly used for consumer direct debits, such as utility bills, insurance premiums, and subscriptions. A consumer signs or electronically accepts a mandate authorising a creditor to collect funds through its PSP.

Under the scheme, a payer may request a refund for an authorised Core collection within eight weeks of the debit without supplying a reason. For a collection the payer says was unauthorised, EPC guidance says a refund request can be made up to 13 months after the debit. The payer should contact their PSP promptly and follow its process.

The Core scheme is not limited to household bills, and business payers may also use Core. The key point is that Core includes the refund treatment described above for authorised collections.

## What Is SEPA Direct Debit B2B?

SDD B2B is designed for eligible non-consumer payers and business-to-business collection arrangements. The payer cannot generally be a private individual acting as a consumer. EPC guidance also recognizes that, where national law allows, a physical person may qualify as a non-consumer who opts out of the refund right for authorised transactions. A PSP can confirm whether a payer and account meet the scheme's eligibility requirements.

B2B has a more involved mandate-confirmation process. Before the collection is executed, the payer's PSP must have confirmation of mandate data from the payer, register the data, and check collections against it. If the payer's bank has not received or registered the mandate data, it may reject the collection. This means the payer may need to provide the mandate information to their own bank, even after signing the mandate with the creditor.

Under the B2B scheme, the payer is not entitled to a refund from their bank for an authorised collection. Because this is a significant difference from Core, both sides should understand the scheme and mandate before the creditor submits the first debit.

## How the SDD Mandate Works

A mandate is the payer's instruction authorising the creditor to send collection instructions and authorising the payer's bank to debit the account in accordance with those instructions. It can be issued on paper or electronically, subject to the applicable scheme requirements and PSP processes.

For B2B, signing the mandate with the creditor may not complete every required step. The payer should ask their bank how to confirm or register the mandate data before the first collection. The creditor should also ensure that the mandate details used in the collection match the payer's instruction.

A mandate record commonly includes the creditor's identity, mandate reference, payer information, account identifier, date, signature or electronic acceptance, and whether the payment is one-off or recurring. Exact fields and presentation requirements depend on the scheme rulebook, payment type, and relevant implementation guidance. An IBAN identifies the account in the SEPA payment context; for a basic identifier comparison, see [IBAN vs. SWIFT/BIC: Which Details Do You Need?](/posts/英文/iban-vs-swift-bic-international-payment-details/).

## Choosing a Scheme: Questions for Businesses

Before enrolling a customer or supplier for direct debit, review the following:

1. **Who is the payer?** Confirm whether the account is a consumer or an eligible non-consumer account and whether the payer is eligible for B2B.
2. **Which PSPs support the scheme?** Check that both the creditor's PSP and the payer's PSP participate in or support the requested route.
3. **What refund treatment applies?** Make sure the payer understands the Core refund period or the B2B treatment for authorised collections.
4. **How will the mandate be captured?** Confirm whether a paper or electronic mandate is supported and how the payer's authorization is evidenced.
5. **Does the payer need to register mandate data with its bank?** This is especially important for B2B collections before the first debit.
6. **How are changes and cancellations handled?** Record how a payer can revoke a mandate and how future collections are stopped.
7. **Can operations identify the correct scheme?** Make sure billing, payment files, and customer records use the same scheme and mandate details.
8. **What exception process applies?** Ask each PSP how to handle rejected collections, refunds, disputed payments, and mandate mismatches.

Do not select B2B solely to avoid Core refunds. The payer and payment arrangement must meet the scheme's eligibility and authorization requirements.

## What Payers Should Check

If you are asked to sign an SDD mandate, check:

- The creditor's legal name and payment purpose.
- Whether it is a Core or B2B mandate.
- Whether the collection is one-off or recurring.
- How amounts and collection dates are determined.
- How to change or revoke the mandate.
- Whether your bank requires you to confirm or register the B2B mandate.
- Which refund or dispute process applies through your bank.

Use the bank's official app, secure message system, or branch to confirm requirements. Do not send online banking passwords or one-time verification codes to a biller or anyone claiming to register a mandate.

## Common Questions

### Can a consumer use SDD B2B?

Generally, no: B2B is for non-consumer payers who can opt out of the refund right for authorised transactions. EPC guidance notes that a physical person may qualify in some circumstances if national law permits them to act as a non-consumer. Ask the bank to confirm eligibility for the payer and account.

### Can a business use SDD Core?

Yes. Core is often used for consumer collections, but businesses may also use it. The right scheme depends on the payer, the arrangement, and the PSPs involved.

### Does B2B mean the payer can never dispute a debit?

No. The scheme does not provide a refund right for an authorised B2B collection. A payer who believes a debit was unauthorised or erroneous should contact their PSP promptly and follow the applicable bank and legal process.

### Does the payer need to give the B2B mandate to their bank?

The payer's PSP must confirm and register mandate data before processing B2B collections. How the payer submits that information depends on the PSP's procedures. Confirm this before the first collection.

### Is Core available at every bank?

The EPC says SDD Core is mandatory for PSPs offering euro direct debit for consumers in the European Economic Area, while PSPs may choose whether to offer B2B. Actual service availability and account eligibility should be checked with the payer's and creditor's PSPs.

### Are SEPA direct debits always in euros?

The SDD scheme processes direct debits in euros. Accounts located in SEPA may be held in another SEPA currency, but the collection itself is in euro under the scheme.

## Summary

SDD Core and SDD B2B both use mandates to collect euro payments in SEPA, but they differ in eligibility, mandate checks, and refund treatment. Core allows a refund request for an authorised debit within eight weeks under EPC guidance. B2B requires mandate data to be confirmed and registered with the payer's PSP and does not provide a refund right for an authorised collection. Confirm eligibility and bank procedures before choosing the scheme.

This article is general educational information, not legal, banking, or compliance advice. EPC scheme materials and applicable national law govern specific cases; ask the PSP for current instructions.

## Sources

- [European Payments Council: SEPA Direct Debit Schemes](https://www.europeanpaymentscouncil.eu/what-we-do/sepa-direct-debit)
- [EPC: Clarification Paper on SDD Core and B2B Rulebooks](https://www.europeanpaymentscouncil.eu/document-library/guidance-documents/clarification-paper-sepa-direct-debit-core-and-sepa-direct)
- [EPC: SDD Core Rulebook and Implementation Guidelines](https://www.europeanpaymentscouncil.eu/what-we-do/epc-payment-schemes/sepa-direct-debit-sdd/sepa-direct-debit-core-rulebook-and)
- [EPC: SDD B2B Rulebook and Implementation Guidelines](https://www.europeanpaymentscouncil.eu/what-we-do/epc-payment-schemes/sepa-direct-debit-sdd/sepa-direct-debit-b2b-rulebook-and)
- [EPC: The SDD Mandate](https://www.europeanpaymentscouncil.eu/what-we-do/epc-payment-schemes/sepa-direct-debit/sdd-mandate)
