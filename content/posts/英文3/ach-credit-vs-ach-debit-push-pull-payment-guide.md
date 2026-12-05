---
title: "ACH Credit vs. ACH Debit: Push and Pull Payments Explained"
date: 2026-12-05
slug: "ach-credit-vs-ach-debit-push-pull-payment-guide"
url: "/posts/英文/ach-credit-vs-ach-debit-push-pull-payment-guide/"
description: "Understand the difference between ACH credits and debits, who initiates each payment, how funds move, and where authorization and settlement fit."
tags:
  - "ACH credit vs ACH debit"
  - "ACH push payment"
  - "ACH pull payment"
  - "ACH payment flow"
  - "ACH authorization"
draft: false
categories:
  - "Payment Guides"
---

ACH **credits** and **debits** are two ways to move money through the Automated Clearing House (ACH) Network. The simplest distinction is direction: a credit entry pushes funds into the Receiver's account, while a debit entry pulls funds from the Receiver's account. The party that initiates the entry is called the Originator, and the financial institution that receives it for posting is the RDFI.

A familiar credit example is payroll direct deposit. A familiar debit example is an authorized utility bill payment. Both use the ACH Network, but they differ in who provides the funds, what account is credited or debited, and what authorization records the Originator must maintain.

## ACH Credit vs. ACH Debit at a Glance

| Feature | ACH credit | ACH debit |
|---|---|---|
| Common plain-language description | Push payment | Pull payment |
| Receiver's account | Credited | Debited |
| Originator's account | Debited through settlement | Credited through settlement |
| Common examples | Payroll, supplier payment, tax refund | Utility bill, loan payment, recurring membership |
| Who starts the entry? | The Originator sends a credit instruction | The Originator sends a debit instruction under the applicable authorization |
| Authorization | Must follow the applicable rules and arrangement | Must follow the applicable rules and arrangement |

This table describes the payment direction from the ACH entry's perspective. Statements from a bank may show a separate offset or settlement transaction that makes the Originator's account activity look different from the Receiver's.

## How an ACH Credit Works

With an ACH credit, the Originator instructs its bank to send funds to a Receiver's account. The Receiver's bank posts a credit to that account. The Originator's account is debited through the settlement process.

**Example: payroll direct deposit**

1. An employer prepares payroll and sends ACH credit instructions through its ODFI.
2. An ACH Operator sorts and distributes the entry to the employee's RDFI.
3. The RDFI credits the employee's account on the applicable settlement date.
4. The employer's account is debited as part of settlement.

The employee is the Receiver even though the employee did not initiate the ACH entry. The employer is the Originator because it initiated the credit.

Other ACH credit examples include business-to-business payments, benefit payments, and transfers into an account. The exact requirements and timing depend on the entry, the participants, the effective date, the ACH Operator's schedule, and the ODFI's cutoff.

## How an ACH Debit Works

With an ACH debit, the Originator instructs its bank to collect funds from the Receiver's account. The Receiver's account is debited and the Originator's account receives the corresponding credit through settlement.

**Example: monthly utility payment**

1. A customer authorizes a utility to collect a bill from the customer's bank account.
2. The utility, as Originator, sends a debit entry through its ODFI.
3. The ACH Operator routes the entry to the customer's RDFI.
4. The RDFI debits the customer's account, subject to its processing and any applicable exception handling.

The customer is still called the Receiver, even though funds leave the customer's account. “Receiver” refers to the party whose account receives the ACH entry, not necessarily the party receiving money.

## What “Push” and “Pull” Mean

“Push” and “pull” are common explanatory terms:

- **Push:** The Originator sends an instruction to credit the Receiver's account.
- **Pull:** The Originator sends an instruction to debit the Receiver's account under an applicable arrangement or authorization.

These terms describe the entry's direction. They do not tell you the payment's exact speed, whether the entry will post, or whether a customer has the right to dispute it. ACH processing involves multiple financial institutions and operator schedules.

## Authorization Applies to the Payment Arrangement

A common misconception is that only ACH debits need authorization. Nacha's guidance explains that ACH credits should also be properly authorized, even though debit authorization requirements often receive more attention. The applicable authorization, recordkeeping, and notice requirements depend on the entry type and the relationship between the Originator and Receiver.

For a debit, the Originator should retain the required authorization and follow its terms, including amount, timing, and revocation instructions where applicable. A debit that is not in accordance with the authorization can be returned. For more about two authorization-related return reasons, read [ACH Return Code R07 vs. R10: Revoked or Unauthorized?](/posts/英文/ach-return-code-r07-vs-r10-revoked-vs-unauthorized/).

An ACH credit should also be supported by a valid business arrangement and appropriate authorization or instruction. For example, payroll is normally supported by an employment and payroll arrangement, while a refund or benefit payment follows its applicable program instructions. The specific requirements should be verified with the ODFI and current rules.

## ACH Credit and Debit Are Not Card Transactions

An ACH debit is not a debit-card purchase. A debit card transaction uses card network infrastructure and card credentials. An ACH debit is an entry to a bank account through the ACH Network and is typically identified by the Originator and entry information available through the bank.

Likewise, an ACH credit is not a wire transfer or a card refund. Different payment systems have different processing, dispute, timing, and information rules. Use the payment type shown by the bank and confirm transaction details with the bank or Originator rather than assuming that all electronic payments work the same way.

## How to Read the Flow on a Bank Statement

A statement may display a debit, credit, company name, or abbreviated description. That display can be useful for reconciliation, but it may not show all the ACH record fields or explain the entire payment arrangement.

If you are not sure what an entry represents:

1. Note whether your account was credited or debited.
2. Record the transaction date, amount, company name or description, and any trace number shown.
3. Contact the organization that initiated the payment using a verified contact method.
4. Contact your bank or credit union to ask about the ACH details and available dispute process.
5. If you are a business, match the transaction to the payment file, invoice, payroll, or customer authorization record.

Businesses should avoid relying on statement text alone for vendor matching. The ACH Company ID, company name, and payment description are distinct fields; see [ACH Company ID vs. Company Entry Description: What Do They Mean?](/posts/英文/ach-company-id-vs-company-entry-description-guide/).

## Timing and Settlement

An ACH credit or debit does not necessarily settle instantly. Processing depends on when the Originator's ODFI submits the entry, whether the entry is eligible for a requested settlement date, ACH Operator schedules, banking days, and any review by the financial institutions.

The date an Originator requests is not always the date funds become available or leave an account. The ACH Operator inserts a settlement date under the applicable process. See [ACH Effective Entry Date vs. Settlement Date: What’s the Difference?](/posts/英文/ach-effective-entry-date-vs-settlement-date-guide/) for more on those dates.

## Common Questions

### Is an ACH credit a push payment?

Yes. An ACH credit is commonly described as a push because the Originator sends an instruction that credits the Receiver's account.

### Is an ACH debit a pull payment?

Yes. An ACH debit is commonly described as a pull because the Originator initiates an entry that debits the Receiver's account under the applicable authorization and rules.

### Does the Receiver always start an ACH credit?

No. In a payroll direct deposit, the employer initiates the credit and the employee is the Receiver.

### Is a debit card purchase the same as an ACH debit?

No. A debit-card payment uses card network processes. An ACH debit is a bank-account entry processed through the ACH Network.

### Do ACH credits need authorization?

ACH credits should be properly authorized under the applicable arrangement and rules. The specific form of authorization or instruction depends on the transaction and relationship.

### Does ACH mean the payment is immediate?

No. ACH entries are processed according to operator schedules, banking days, eligibility, and the participants' procedures. A requested date does not guarantee instant posting or availability.

## Summary

An ACH credit pushes money to the Receiver's account; an ACH debit pulls money from it. In a credit, the Receiver's account is credited and the Originator's account is debited through settlement. In a debit, the Receiver's account is debited and the Originator receives the corresponding credit through settlement.

Both types require the right authorization or instruction for their context, and both can be subject to processing rules and exceptions. This article is general educational information, not legal, banking, or compliance advice. Consult the current Nacha Operating Rules and your ODFI for a specific transaction.

## Sources

- [Nacha: How ACH Payments Work](https://www.nacha.org/content/how-ach-payments-work)
- [Nacha ACH Guide for Developers: How ACH Works](https://achdevguide.nacha.org/how-ach-works)
- [Nacha: The Importance of Compliant ACH Authorizations](https://www.nacha.org/news/importance-compliant-ach-authorizations)
- [Nacha: RMAG Originator Essentials](https://www.nacha.org/sites/default/files/2024-10/RMAG_Originator_Essentials.pdf)
