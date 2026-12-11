---
title: "ACH Return Code R20: Non-Transaction Account Meaning and Next Steps"
date: 2026-12-11
slug: "ach-return-code-r20-non-transaction-account"
url: "/posts/英文3/ach-return-code-r20-non-transaction-account/"
description: "Learn what ACH return code R20 means, how account restrictions differ from closed or frozen accounts, and what Originators should confirm before acting."
tags:
  - "ACH return code R20"
  - "Non-transaction account"
  - "ACH payment return"
  - "ACH account restrictions"
  - "ACH return codes"
draft: false
categories:
  - "Payment Guides"
---

ACH return code **R20** means an ACH entry was sent to a **non-transaction account**: an account against which transactions are prohibited or limited. The account may exist and the account details may be valid, but its policies or applicable rules do not allow the entry that was sent.

R20 is therefore different from a closed-account return or an invalid account number. It is also different from a return saying that an account has been frozen. The receiving financial institution uses R20 to indicate that the entry was not permitted for the account or transaction type. The code alone does not tell an Originator which product rule or account restriction caused the return.

## R20 at a glance

| Item | Meaning |
|---|---|
| Return code | R20 |
| Return reason | Non-Transaction Account |
| Core issue | The entry was sent to an account against which transactions are prohibited or limited |
| Initiating institution | The Receiving Depository Financial Institution (RDFI) |
| What the code does not mean by itself | That the account is closed, the account number is wrong, or the Receiver lacks funds |

Nacha's return-code mapping describes R20 as an ACH entry to a non-transaction account and lists it for all Standard Entry Class (SEC) codes. The entry type and the receiving institution's account rules still matter. See [Nacha's ACH return and ISO 20022 mapping guide](https://www.nacha.org/system/files/2023-08/NACHA_ISO20022_Guide_pain.002_reject%2008-09-23.pdf#page=86).

## What is a non-transaction account?

In this context, a non-transaction account is an account against which a particular transaction is prohibited or limited under the applicable account policy or rules. The important question is not simply whether the account exists or holds money. It is whether the account can accept the ACH entry that was submitted.

Do not assume a product label alone tells you the answer. Accounts with similar names can have different transaction capabilities at different institutions. A bank may permit some ACH activity on an account while restricting other activity, or may not support the specific credit or debit entry involved. Ask the RDFI or ODFI to confirm the relevant capability instead of relying on a generic list of account types.

R20 is not limited to a customer saying “I do not recognize this payment.” It is an institution-level return reason about whether the entry can be processed against the indicated account. The available return information may not explain the full product terms or restrictions.

## Common reasons an ACH entry may receive R20

An R20 return can arise when the destination or funding account does not support the type of ACH activity attempted. For example:

- The account is designed for a limited purpose and does not accept the submitted entry.
- The financial institution restricts ACH debits, ACH credits, or a particular kind of entry on that account.
- The account's setup or product rules limit transactions, even though the account number itself is valid.
- The Receiver provided details for an account that is not eligible for the payment flow being used.

These are examples of possible situations, not a diagnosis of any individual account. The RDFI controls the return information it sends through the ACH process. An Originator should not infer account details from the code alone.

## How should a business handle R20?

Treat the return as an account-eligibility exception rather than as a typo to correct automatically.

### 1. Confirm the entry and return details

Compare the return with the original payment record. Check the amount, settlement date, SEC code, trace or processor reference, and whether the entry was a debit or credit. Keep the return code connected to the original entry so the issue is not misclassified as a generic payment failure.

### 2. Ask the ODFI or processor what is restricted

Ask whether the RDFI can confirm that the account does not permit the entry type that was submitted. The institution may not disclose detailed account information, so use the explanation it is authorized to provide. Do not ask staff to guess which account product the Receiver has.

### 3. Stop automatic resubmission to the same account

Repeating an entry to the same account does not change the account's transaction restrictions. Follow the ODFI's procedures and make sure any recurring-payment system suppresses the same entry from automatic retries while the exception is unresolved.

Nacha's return-code guidance and the ODFI's instructions should determine the appropriate next step. Avoid treating R20 as permission to keep submitting the payment until it clears.

### 4. Request a supported payment method when appropriate

If the Receiver wants to continue the payment and the institution confirms that the original account cannot accept the entry, ask the Receiver to provide another supported payment method through the organization's normal process. Obtain a new authorization when required; do not copy or alter an existing authorization to fit a different account.

For a credit entry, confirm the Receiver's preferred account and any applicable authorization or payment instructions before sending a replacement. For a debit entry, verify that the authorization covers the new account and the entry terms.

### 5. Keep the customer message neutral

A clear explanation can say that the receiving institution did not accept the ACH entry for the account used and that another supported method may be needed. Avoid saying that the account is invalid, closed, or has no funds unless the return information actually says that.

## R20 compared with other ACH return codes

- **R02** indicates that an account is closed. **R03** indicates that the RDFI cannot locate an account matching the information. R20 instead concerns a transaction restriction on an account. See [ACH Return Codes R02 and R03: Account Closed or No Account?](/posts/英文3/ach-return-code-r02-vs-r03-account-closed-vs-no-account/).
- **R16** currently covers an account frozen or an entry returned per OFAC instruction. That is different from an account that exists but cannot accept the entry type. See [ACH Return Code R16: Account Frozen or Returned per OFAC Instruction](/posts/英文3/ach-return-code-r16-account-frozen-ofac-instruction/).
- **R01** and **R09** concern insufficient or uncollected funds. Those codes describe a funds-availability issue, not an account-product restriction. See [ACH Return Code R01 vs. R09: Insufficient Funds or Uncollected Funds?](/posts/英文3/ach-return-code-r01-vs-r09-insufficient-vs-uncollected-funds/).

A code comparison can narrow the question, but it cannot replace the RDFI's return detail or the current Nacha Operating Rules.

## Return timing and proposed rule changes

Nacha's return-code table has listed R20 with a two-Banking-Day return timeframe. Nacha also published a May 2026 request for comment that proposed a shorter return window for selected codes, including R20. The proposal listed September 15, 2028 as a proposed effective date; that proposal should not be treated as an in-force deadline. Confirm the current rule and any later approved changes with the ODFI or payment provider.

See [Nacha's 2026 request for comment on ACH return timeframes](https://www.nacha.org/system/files/2026-05/Proposed%20Modifications%20to%20the%20Rules_3.pdf).

## Frequently asked questions

### Does R20 mean the account number is incorrect?

Not necessarily. R20 indicates that the ACH entry was sent to an account against which transactions are prohibited or limited. The account may be open and the number may be valid.

### Does R20 apply only to ACH debits?

Nacha's mapping guide lists R20 across SEC codes. Check the specific entry type and return details with the ODFI rather than assuming the code is debit-only.

### Should a business retry an R20 entry?

Do not automatically retry the same entry to the same account. Confirm the restriction and follow the ODFI's handling instructions. A replacement payment may require a different supported account and a new authorization.

### Is R20 the same as R16?

No. R20 concerns a restriction on transactions against the account. R16 is used for account-freeze or OFAC-related returns under the current code description. The reason and follow-up can differ.

## Sources

- [Nacha ACH return and ISO 20022 mapping guide](https://www.nacha.org/system/files/2023-08/NACHA_ISO20022_Guide_pain.002_reject%2008-09-23.pdf#page=86)
- [Nacha request for comment on return timeframes, May 2026](https://www.nacha.org/system/files/2026-05/Proposed%20Modifications%20to%20the%20Rules_3.pdf)

This article provides general educational information about ACH returns. It is not legal, banking, or compliance advice. Consult the current Nacha Operating Rules and the ODFI or payment provider when handling a specific returned entry.
