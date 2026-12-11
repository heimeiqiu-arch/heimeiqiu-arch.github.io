---
title: "ACH Return Code R16: Account Frozen or Returned per OFAC Instruction"
date: 2026-12-11
slug: "ach-return-code-r16-account-frozen-ofac-instruction"
url: "/posts/英文3/ach-return-code-r16-account-frozen-ofac-instruction/"
description: "Understand ACH return code R16, its account-freeze and OFAC-related meanings, what Originators should confirm before acting, and the planned R90 rule change."
tags:
  - "ACH return code R16"
  - "Account frozen ACH"
  - "OFAC ACH return"
  - "ACH return codes"
  - "ACH sanctions compliance"
draft: false
categories:
  - "Payment Guides"
---

ACH return code **R16** can describe an ACH entry returned because access to the Receiver's account is restricted. Under the current Nacha description, it can also cover an entry returned per an Office of Foreign Assets Control (OFAC) instruction. Those situations may involve different facts and different follow-up, even though they share one return code today.

That distinction matters for Originators and payment teams. An R16 notice does not, by itself, tell the Originator which circumstance applies, why the account was restricted, or whether a future payment will be accepted. The best next step is to ask the ODFI or payment provider what it can confirm and handle the entry through the appropriate exception process.

## R16 at a glance

| Item | Current meaning |
|---|---|
| Return code | R16 |
| Current Nacha title | Account Frozen/Entry Returned Per OFAC Instruction |
| What it may describe | Restricted access to an account due to action by the RDFI or legal action; or a return per OFAC instruction |
| Who initiates the return | The RDFI or, for the OFAC-related wording, a Gateway may be involved under the current table |
| What the code alone does not establish | The specific restriction, the reason for it, or whether another payment attempt is permitted |

The current description appears in Nacha's return-code materials. Nacha also explains that the two circumstances are only broadly related and can require materially different action by an ODFI or Originator. See [Nacha's rule page on the new sanctions-related return code](https://www.nacha.org/rules/new-return-reason-code-sanctions-compliance-obligations).

## What does ACH return code R16 mean?

A **Receiving Depository Financial Institution (RDFI)** is the institution that receives an ACH entry for the Receiver's account. An **Originator** is the business or organization that initiated the payment. The Originating Depository Financial Institution (ODFI) submits entries to the ACH Network on behalf of its Originators and receives return information through the network.

Under the current R16 description, the return may reflect one of two broad circumstances:

1. **Access to the account is restricted.** The restriction may result from specific action by the RDFI or from legal action. The code does not disclose the underlying account details or the complete basis for the restriction.
2. **The entry is returned per an OFAC instruction.** In this case, the entry is connected to a sanctions-related instruction rather than a routine account-data problem.

The code is a processing message, not a complete case summary. An Originator should not infer from R16 alone that the Receiver lacks funds, closed the account, revoked authorization, or was identified as a sanctions match. Those are different issues and may use different return codes or procedures.

## Why the two R16 situations should not be treated the same

An account restriction and a sanctions-related return can call for different review. For an account restriction, a business may need to stop entries to that account and wait for guidance about whether its status changes. A sanctions-related return may require a separate compliance review and careful handling of the parties and payment instructions.

Nacha notes that interpretation by the ODFI or Originator matters because the response can vary significantly. It also explains that OFAC rarely directly instructs an RDFI to return an entry; an RDFI may instead make a return to comply with its sanctions obligations. That context helps explain why a single combined code can be ambiguous. It does not give the Originator authority to decide what happened from the code alone.

## What should a business do after receiving R16?

Use the return information as the start of a review, not as permission to retry automatically.

### 1. Pause an automatic retry

Do not resubmit the same entry just because the account might become available later. First confirm the return reason and the applicable rules with the ODFI or payment provider. A repeated entry may create another return and may be inappropriate while an account or sanctions restriction remains unresolved.

### 2. Ask the ODFI what it can confirm

Provide the ODFI or processor with the return code, original settlement date, amount, entry description, trace or reference information, and any related customer-service record. Ask whether the return appears to concern an account restriction or a sanctions-related instruction, recognizing that the institution may be limited in what it can disclose.

Do not ask a customer-service representative to speculate about protected account or screening information. Follow the bank's established escalation and confidentiality process.

### 3. Route the case to the right team

If the return concerns an account restriction, handle it through the account and payment exception process. If the return may be sanctions-related, route it to the organization's compliance or legal team and follow the ODFI's instructions. Do not change the payment route or use another account to bypass a possible legal or sanctions restriction.

### 4. Resume only after the issue is cleared

An R16 code does not promise that a later entry will succeed. If the restriction is lifted and a payment may lawfully proceed, confirm that the account and payment details are valid and that any required authorization remains in place before creating a new entry. Keep a record of the institution's guidance and the action taken.

## R16 compared with other ACH return codes

R16 should not be confused with return codes that identify a more specific account or authorization issue:

- **R02** refers to a closed account, while **R03** concerns an account number that does not correspond to the Receiver. See [ACH Return Codes R02 and R03: Account Closed or No Account?](/posts/英文3/ach-return-code-r02-vs-r03-account-closed-vs-no-account/).
- **R07** describes an authorization that was revoked; **R10** covers a Receiver's claim that the Originator is unknown or not authorized to debit the account. See [ACH Return Code R07 vs. R10: Revoked or Unauthorized?](/posts/英文3/ach-return-code-r07-vs-r10-revoked-vs-unauthorized/).
- **R01** and **R09** concern insufficient funds or uncollected funds, not an account restriction or sanctions instruction. See [ACH Return Code R01 vs. R09: Insufficient Funds or Uncollected Funds?](/posts/英文3/ach-return-code-r01-vs-r09-insufficient-vs-uncollected-funds/).

A return-code comparison can help narrow the issue, but the receiving institution's actual return information and the current Nacha Operating Rules govern how a specific entry should be handled.

## Planned R90 change in 2028

As of this article's publication in December 2026, the current R16 description still combines account-freeze returns with entries returned per OFAC instruction. Nacha has announced a rule effective **March 17, 2028** that will create **R90** for an RDFI or Gateway return made to comply with sanctions obligations. Under that change, R16 will return to the title **Account Frozen** and will refer to restricted account access due to specific RDFI action or legal action.

The change is intended to make the reason for a return clearer. Until the effective date, businesses should use the code definitions and guidance applicable at the time of the entry, rather than applying the future R90 meaning early. Nacha's [summary of upcoming rule changes](https://www.nacha.org/content/summary-upcoming-rule-changes) lists the planned effective date.

Payment providers and Originators that store ACH return codes may need to update reports, exception queues, and staff guidance when the new code takes effect. Confirm implementation timing and field descriptions with the ODFI or processor.

## Frequently asked questions

### Does R16 always mean an OFAC issue?

No. Under the current description, R16 may refer to an account restriction or to an entry returned per OFAC instruction. The code alone does not identify which situation occurred.

### Does R16 mean the account has insufficient funds?

No. R16 is not a funds-availability code. R01 and R09 address insufficient or uncollected funds.

### Can the Originator retry an R16 entry?

Do not assume that a retry is permitted or useful. Confirm the circumstance and applicable handling with the ODFI or payment provider first. A possible account or sanctions restriction should be resolved before a new payment is initiated.

### Is R16 permanent?

The code does not say whether an account restriction will remain in place. A status may change, but the return itself does not guarantee that a later payment can be accepted. Obtain current guidance before resuming entries.

## Sources

- [Nacha: New Return Reason Code for Sanctions Compliance Obligations](https://www.nacha.org/rules/new-return-reason-code-sanctions-compliance-obligations)
- [Nacha: Summary of Upcoming Rule Changes](https://www.nacha.org/content/summary-upcoming-rule-changes)

This article is general educational information about ACH return codes. It is not legal, sanctions-compliance, or banking advice. Check the current Nacha Operating Rules and follow the instructions of your ODFI, payment provider, and qualified compliance or legal advisers for a specific entry.
