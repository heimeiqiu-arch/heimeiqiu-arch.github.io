---
title: "ACH Return Code R07 vs. R10: Revoked or Unauthorized?"
date: 2026-12-05
slug: "ach-return-code-r07-vs-r10-revoked-vs-unauthorized"
url: "/posts/英文/ach-return-code-r07-vs-r10-revoked-vs-unauthorized/"
description: "Compare ACH return codes R07 and R10: revoked authorization versus an Originator the Receiver does not know or did not authorize."
tags:
  - "ACH return code R07"
  - "ACH return code R10"
  - "Authorization revoked ACH"
  - "Unauthorized ACH debit"
  - "ACH return codes"
draft: false
categories:
  - "Payment Guides"
---

ACH return codes **R07** and **R10** both concern a consumer's claim about authorization for a debit, but they describe different situations. **R07 (Authorization Revoked by Customer)** means the Receiver had previously authorized the debit and later revoked that authorization. **R10** means the Receiver advises the bank that the Originator is not known to the Receiver, there is no relationship with the Originator, or the debit was not authorized.

The code is assigned through the financial institution's return process. It is not a complete explanation of the customer's history or intent, and a business should not decide an authorization dispute from a code alone. The applicable rules, entry type, evidence, and bank procedures matter.

## R07 vs. R10 at a Glance

| Return code | Nacha name | Core distinction | Typical implication for the Originator |
|---|---|---|---|
| R07 | Authorization Revoked by Customer | A prior authorization existed, but the Receiver revoked it | Stop debits under the revoked authorization; review when and how revocation was received |
| R10 | Customer Advises Originator Is Not Known to Receiver and/or Originator Is Not Authorized by Receiver to Debit Receiver's Account | The Receiver reports not knowing the Originator, having no relationship with it, or not authorizing the debit | Treat as an unauthorized-return claim and follow the applicable restrictions and ODFI guidance |

Nacha lists R07 as applicable to consumer entries with specified SEC Code exceptions, while R10 applies across many consumer debit types with its own SEC Code exclusions. Consult the current Nacha Operating Rules and your ODFI for the code's application to a particular entry.

## What Does ACH Return Code R07 Mean?

R07 is titled **Authorization Revoked by Customer**. It indicates that the Receiver had previously authorized the Originator to debit the account and then revoked that authorization. Revocation may be communicated to the Originator, and in certain circumstances the Receiver may communicate through the bank's process.

An R07 return does not necessarily mean that the customer never had a relationship with the business or that every earlier payment was unauthorized. Its central distinction is that the authorization was revoked. The Originator should review the authorization record, the revocation date, the payment schedule, and the relevant account or customer record.

For recurring payments, maintain a clear way for customers to revoke authorization and ensure that cancellation requests are routed promptly to the system that creates payment entries. A delay between a service desk and a billing system can result in a debit being initiated after a revocation request.

## What Does ACH Return Code R10 Mean?

R10 is used when the Receiver advises the RDFI that the Originator is not known to the Receiver, the Receiver has no relationship with the Originator, or the Receiver did not authorize the debit. It is a different claim from “I once authorized this payment, then revoked it.”

The key point is not to treat R10 as an ordinary account-data error or an invitation to try the debit again. Nacha's rules and guidance restrict reinitiating a debit returned as unauthorized. An Originator should follow its ODFI's procedures, investigate the authorization record, and avoid resubmitting the same debit based only on an assumption that the return was mistaken.

Nacha also distinguishes **R11**, used when a relationship and authorization exist but an entry does not follow the authorization's terms—for example, when the amount or timing is inconsistent with the authorization. For that separate distinction, see [Nacha's guidance on differentiating unauthorized return reasons](https://www.nacha.org/rules/differentiating-unauthorized-return-reasons).

## Why the Difference Matters

The difference between revocation and lack of authorization affects how an Originator reviews the record and whether a future debit may be considered.

- **R07 points to a change in authorization status.** Review the revocation notice and make sure future entries under that authorization are stopped.
- **R10 points to an unauthorized-debit claim.** Treat it as a formal exception and follow the applicable return and reinitiation rules.
- **Neither code is a fraud determination.** A return code is not, by itself, a finding about intent or evidence of a crime.
- **Neither code grants permission for another debit.** Verify the current authorization status before preparing a future payment.

Do not relabel a return as R07, R10, or another code yourself. The RDFI assigns the return reason through the network process. The Originator can review and correct its own records, then consult its ODFI about appropriate next steps.

## How Businesses Should Respond to an R07 or R10

1. **Confirm the exact code and entry details.** Match the return to the original entry using the trace number, amount, settlement date, account record, and customer or vendor reference.
2. **Pause the affected debit workflow.** Avoid automatic retry logic until the return has been reviewed and the authorization status is clear.
3. **Review the authorization and revocation records.** Check the original authorization, the terms presented, any cancellation or revocation request, and when it was received.
4. **Separate a revoked authorization from an unauthorized claim.** An R07 and an R10 communicate distinct circumstances; do not substitute one for the other.
5. **Contact the customer through an established channel when appropriate.** Do not request online-banking passwords, one-time codes, or full credentials to investigate a return.
6. **Ask the ODFI or payment provider about the applicable procedure.** They can advise on entry-specific timing, documentation, and whether a new authorization is required.
7. **Document the outcome and update downstream systems.** Make sure billing schedules, customer service tools, and payment files reflect the verified status.

Businesses should maintain records that connect each payment to the authorization on which it relies. Useful controls include recording when an authorization was received or revoked, making cancellation updates visible to payment operations, and checking for queued entries before the next file is transmitted.

## What Consumers Can Do

If you see an unfamiliar or disputed ACH debit, contact your bank or credit union using the contact details on its official website or statement. You can also contact the organization identified in the transaction if you recognize it and need to cancel future payments. Ask your bank about the applicable reporting timeline and any documents it needs.

Nacha's consumer guidance recommends contacting the account-holding financial institution or the organization involved for help with a specific ACH payment. The bank handles the consumer's dispute through its process; a merchant should not ask for a consumer's banking password or one-time passcode.

For context on a different kind of ACH exception, see [ACH Notification of Change (NOC) vs. Return Entry: Key Differences](/posts/英文/ach-notification-of-change-noc-vs-return-entry-guide/). An NOC communicates a data correction for future entries; it is not an R07 or R10 return.

## Common Questions

### Does R07 mean the customer never authorized the debit?

No. R07 specifically concerns an authorization that was revoked. The code alone does not show when or how the authorization was originally given, so an Originator should review its records.

### Does R10 always mean the customer has never interacted with the Originator?

No. Nacha's definition includes several situations: the Receiver does not know the Originator, has no relationship with it, or says the debit was not authorized. The code does not tell the Originator which explanation applies in every case.

### Can a business retry an R10 debit?

Do not automatically retry it. Nacha's rules restrict reinitiating an unauthorized debit. Follow the ODFI's instructions and obtain a new authorization when the applicable rules and circumstances require it.

### Can a business debit an account after an R07 return?

Not under an authorization that has been revoked. If there is a new, valid authorization or a different payment arrangement, verify it and follow the applicable rules and bank procedures before initiating a future entry.

### Is an R07 or R10 proof of fraud?

No. These codes describe the return reason communicated through the ACH process. They do not, by themselves, determine a person's intent or establish fraud.

### How is R11 different from R10?

R11 is used when an authorization and relationship exist but the entry does not conform to the authorization's terms. R10 concerns a claim that the Originator is not known, there is no relationship, or the debit was not authorized. Check the current rules and ODFI guidance for a specific case.

## Summary

R07 means a previously authorized debit authorization was revoked. R10 means the Receiver advises the bank that the Originator is not known, there is no relationship, or the debit was not authorized. Review the actual authorization and return records, stop automated retries while investigating, and follow the current Nacha Rules and ODFI procedures.

This article is general educational information, not legal, banking, or compliance advice. It does not determine the result of any consumer dispute or authorize a debit.

## Sources

- [Nacha: Differentiating Unauthorized Return Reasons](https://www.nacha.org/rules/differentiating-unauthorized-return-reasons)
- [Nacha ISO 20022 Guide: ACH Return Reason Codes](https://www.nacha.org/system/files/2023-08/NACHA_ISO20022_Guide_pain.002_reject%2008-09-23.pdf)
- [Nacha: ACH Network Risk and Enforcement Topics](https://www.nacha.org/rules/ach-network-risk-and-enforcement-topics)
- [Nacha: Consumer FAQs on ACH Payments](https://www.nacha.org/content/consumer-faqs-ach-payments)
