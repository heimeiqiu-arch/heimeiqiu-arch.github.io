---
title: "ACH Return Code R08: Payment Stopped"
date: 2026-12-06
slug: "ach-return-code-r08-payment-stopped-guide"
url: "/posts/英文/ach-return-code-r08-payment-stopped-guide/"
description: "Learn what ACH return code R08 means, how a stop-payment order differs from revoked authorization, and what businesses should check next."
tags:
  - "ACH return code R08"
  - "R08 payment stopped"
  - "ACH stop payment"
  - "ACH return codes"
  - "ACH debit authorization"
draft: false
categories:
  - "Payment Guides"
---

**ACH return code R08** means **Payment Stopped**. It indicates that the account holder, called the Receiver in ACH terminology, placed a stop-payment order on the debit entry. A stop can apply to a particular payment or, depending on the account holder's instructions and bank process, a defined series of payments.

R08 does not by itself mean the account is closed, that there were insufficient funds, or that the original debit was necessarily unauthorized. It reports a stop-payment condition. The Originator should review the underlying authorization and the customer's instructions before trying to collect again.

## What R08 Means

Nacha lists R08 as “Payment Stopped” and describes it as a stop-payment order placed by the Receiver on a debit entry. The code can apply across ACH entry types. It may occur with a scheduled recurring debit, but the return code alone does not explain the full scope of the customer's stop request or whether the underlying authorization has been revoked.

For an Originator, R08 is a signal to pause and determine what the customer asked the bank to stop. Review the entry, authorization, payment schedule, and any customer communication. Do not assume that sending the same debit again will resolve the issue.

## R08 vs. R07 vs. R11

| Return code | Meaning | Key distinction |
|---|---|---|
| R08 | Payment Stopped | A stop-payment order was placed on the debit entry |
| R07 | Authorization Revoked by Customer | The Receiver revoked authorization previously given for the debit |
| R11 | Customer Advises Entry Not in Accordance with Authorization | An authorization exists, but the specific entry did not comply with its terms |

These codes describe different situations. A stop order on one debit is not automatically the same as revoking authorization for all future debits. Likewise, a debit that violates the amount, timing, or other terms of an authorization may involve a different return reason. For another authorization-code comparison, see [ACH Return Code R07 vs. R10: Revoked or Unauthorized?](/posts/英文/ach-return-code-r07-vs-r10-revoked-vs-unauthorized/).

## One Stop Payment or All Future Debits?

A Receiver can ask their financial institution to stop a payment. The scope and handling depend on the request, account type, and bank's procedures. If a customer wants to end a recurring authorization, they should also contact the Originator to cancel or revoke that authorization under the agreed terms.

Nacha's guidance notes that stopping all future debits from a particular Originator is essentially a revocation of the authorization, which the Receiver should communicate directly to the Originator. In some consumer situations, the receiving bank may require written confirmation of the revocation. Consumers should ask their bank what process applies and keep a record of the request.

A bank stop-payment order and cancellation of a service agreement are separate actions. Stopping a bank debit does not necessarily end the underlying contract, membership, loan, or subscription.

## What an Originator Should Do After an R08

1. **Pause automatic retries.** Confirm the return has been received and handled in your system before scheduling another entry.
2. **Review the authorization.** Check whether the payment was one-time or recurring, and whether the authorization covers the amount and date submitted.
3. **Check for customer instructions.** Look for a request to stop a particular debit, end recurring payments, or dispute the authorization terms.
4. **Contact the customer through a verified channel when appropriate.** Clarify whether the customer wants to stop one entry or cancel future debits.
5. **Correct the account or schedule only with a valid basis.** Obtain a new or updated authorization when required; do not treat a stop as permission to re-present the debit.
6. **Keep records.** Retain the original authorization, stop/cancellation request, communications, return details, and any new authorization.

An ACH debit should not be reinitiated simply because the original was returned. Whether another entry is permitted depends on the reason, the authorization, the rules, and the facts. Consult your ODFI or payment provider before resubmitting a payment when the customer has placed a stop.

## What a Consumer Can Do

If a debit was stopped, review your bank's notice and contact the bank to confirm the order's scope and duration. If you want recurring payments to end, contact the Originator as well and follow the account's cancellation process. Keep written confirmation and check later statements for entries you did not expect.

If you believe a debit was unauthorized or differed from the authorization, tell your bank what specifically happened. A stop-payment request, a revoked authorization, and a claim that an entry was unauthorized are not necessarily the same type of request. The bank can explain its process and any applicable timing requirements.

## Common Questions

### Does R08 mean the account holder has no money?

No. R08 means a stop-payment order was placed. It is different from insufficient funds, which is reported under a different return reason.

### Does R08 cancel a subscription or service?

Not necessarily. It concerns the ACH debit. The customer may need to separately cancel the service or revoke authorization with the Originator under the applicable agreement.

### Can a business retry an R08 debit?

Do not retry automatically. Review the stop order, authorization, customer instructions, and applicable Nacha Rules with your ODFI or provider before initiating another debit.

### Is R08 the same as an unauthorized debit?

No. R08 indicates a stop-payment order. Other return codes address authorization revoked, unauthorized claims, or entries that do not match the terms of an authorization.

### Can a stop-payment order cover future recurring debits?

The customer should ask their bank what the specific order covers. If they want all future debits from an Originator to end, they should also contact the Originator to revoke or cancel the authorization.

## Summary

ACH return code R08 means a Receiver placed a stop-payment order on a debit entry. It is distinct from revoked authorization and from a claim that a debit did not comply with authorization terms. Originators should pause retries, review the authorization and customer instructions, and confirm the permitted next step with their bank or ODFI.

This article is general educational information, not financial, banking, or legal advice. ACH return handling and stop-payment procedures depend on the applicable Nacha Rules, account type, bank process, and transaction facts. Confirm current requirements with the financial institution or ODFI.

## Sources

- [Nacha: ISO 20022 Guide for ACH Returns, R08 definition](https://www.nacha.org/system/files/2023-08/NACHA_ISO20022_Guide_camt.053_returns%2008-09-23.pdf)
- [Nacha: ACH Network Rules FAQs on Stop Payments](https://www.nacha.org/rules/ach-network-rules-pandemic-related-faqs)
- [Nacha: Differentiating Unauthorized Return Reasons](https://www.nacha.org/rules/differentiating-unauthorized-return-reasons)
- [Nacha: ACH Return Reason Code Guide](https://www.nacha.org/products/return-reason-code-guide)
- [Nacha: ACH Authorization Requirements](https://www.nacha.org/news/importance-compliant-ach-authorizations)
