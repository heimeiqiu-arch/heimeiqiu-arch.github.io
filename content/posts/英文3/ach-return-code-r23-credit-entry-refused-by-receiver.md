---
title: "ACH Return Code R23: Meaning, Timing, and Next Steps"
date: 2026-12-11
slug: "ach-return-code-r23-credit-entry-refused-by-receiver"
url: "/posts/英文3/ach-return-code-r23-credit-entry-refused-by-receiver/"
description: "Learn what ACH return code R23 means, why a Receiver may refuse a credit entry, how the return deadline is measured, and what an Originator should verify next."
tags:
  - "ACH return code R23"
  - "Credit Entry Refused by Receiver"
  - "ACH return codes"
  - "ACH credit entries"
  - "Payment returns"
draft: false
categories:
  - "Payment Guides"
---

ACH return code **R23** means **Credit Entry Refused by Receiver**. It applies when the person or organization receiving an ACH credit declines the entry and the Receiving Depository Financial Institution (RDFI) returns it. Nacha’s return-code mapping says any credit entry refused by the Receiver may be returned by the RDFI, and lists R23 for all Standard Entry Class (SEC) codes.

R23 describes a refusal of a **credit entry**. It does not by itself say that a debit was unauthorized, that an account number is invalid, or that the original payment was a duplicate. The exact reason may depend on the Receiver’s circumstances and the return information available through the ODFI or processor.

## R23 at a glance

| Item | Meaning |
|---|---|
| Return code | R23 |
| Return reason | Credit Entry Refused by Receiver |
| Entry direction | ACH credit |
| Return initiated by | RDFI, after the Receiver declines the credit |
| SEC codes | Nacha’s mapping lists all SEC codes |
| Timing reference | The RDFI’s receipt of the Receiver’s notice that it declined the entry |

Nacha’s [ACH and ISO 20022 return-code mapping guide](https://www.nacha.org/system/files/2023-08/NACHA_ISO20022_Guide_camt.053_returns%2008-09-23.pdf#page=58) describes R23 and notes that the reason can be provided as narrative information. That narrative may help clarify the case, but it should be interpreted with the original entry and the ODFI’s explanation.

## What does “Receiver refused” mean?

In an ACH credit, the Originator initiates a payment to a Receiver’s account. The RDFI is the Receiver’s financial institution. R23 is the return code used when the Receiver declines that credit and the RDFI sends a return through the ACH network.

The refusal may relate to the payment itself or to the Receiver’s situation. Examples in the R23 rule text reproduced in Nacha’s May 2026 request for comment include a required minimum or exact amount not being remitted, a transaction that would create an overpayment, an Originator the Receiver does not recognize, a credit the Receiver did not authorize for that account, or an account subject to litigation where the Receiver will not accept the transaction. These are examples rather than a complete list. The applicable Nacha Operating Rules and the RDFI’s information govern a specific return.

A business should not treat every R23 as proof of fraud or a mistake by the Receiver. The code gives a return reason, but it may not identify the full context. Ask the ODFI or payment processor whether additional information is available before deciding what to change.

## How is the R23 return deadline measured?

The timing rule is tied to when the RDFI receives notice from the Receiver that the entry has been declined. The rule text says the RDFI must transmit the return to its ACH Operator by the relevant deposit deadline so that it is available to the ODFI no later than the opening of business on the second Banking Day after the RDFI receives that notice.

That starting point differs from a simple count beginning on the original settlement date. Nacha’s page about the future R90 sanctions return code says the R90 deadline is aligned with the existing R23 obligation and quotes the R23 timing language. The page also states that R90 takes effect on March 17, 2028; that future rule change does not change R23’s meaning. See [Nacha’s R90 rule explanation](https://www.nacha.org/rules/new-return-reason-code-sanctions-compliance-obligations) and the [May 2026 request-for-comment document](https://www.nacha.org/system/files/2026-05/Proposed%20Modifications%20to%20the%20Rules_3.pdf#page=17), which reproduces the timing provision.

“Banking Day” and ACH Operator deposit deadlines follow the applicable rules and processing schedules. An Originator should use the return record and its ODFI’s procedures rather than calculate a deadline from the date a customer first noticed the payment.

## R23 compared with other ACH return codes

- **R23 vs. R24:** R23 means the Receiver refused a credit. R24 means the RDFI received what appears to be a duplicate entry. A duplicate may already be addressed by a reversal, so confirm the trace number, amount, date, and related entries before issuing a second refund or payment. See [ACH return code R24: Duplicate Entry](/posts/英文3/ach-return-code-r24-duplicate-entry/).
- **R23 vs. R20:** R20 means the account is a non-transaction account against which the submitted transaction is prohibited or limited. It does not simply mean that the Receiver refused a particular credit. See [ACH return code R20: Non-Transaction Account](/posts/英文3/ach-return-code-r20-non-transaction-account/).
- **R23 vs. R29:** R29 is the corporate customer’s notice that a specific entry was not authorized, and Nacha’s mapping limits it to CCD and CTX entries. R23 is the broader return reason for a refused credit entry. Do not substitute one code for another without confirming the entry type and return facts. See [ACH return code R29: Corporate Customer Advises Not Authorized](/posts/英文3/ach-return-code-r29-corporate-customer-not-authorized/).

If a return instead says an account is closed or cannot be located, compare [R02 and R03](/posts/英文3/ach-return-code-r02-vs-r03-account-closed-vs-no-account/). Those codes describe account-status issues rather than a Receiver’s refusal of a credit.

## What should an Originator do after receiving R23?

### 1. Match the return to the original entry

Use the trace number and payment records to match the return to the original credit. Review the amount, settlement date, Receiver details, SEC code, company or entry description, and any addenda or narrative information. Confirm that the return has not already been recorded under another status in the processor’s system.

### 2. Ask the ODFI or processor for the available explanation

The ODFI may receive narrative information with the return. Ask whether the return record contains a reason beyond the R23 code and what response the ODFI expects. A Receiver’s bank may limit what it can disclose, so avoid assuming that an Originator is entitled to confidential account or litigation details.

### 3. Pause automatic resubmission

Do not automatically resend the same credit. If the Receiver declined the payment because of the amount, recipient, payment purpose, or authorization, repeating it unchanged may create another return or a second payment obligation. First resolve the specific issue with the Receiver and follow the ODFI’s procedures.

### 4. Reconcile any reversal, return, or replacement payment

Nacha’s R23 notes caution that the Originator may already have generated a reversal if the file was duplicated. Check the original entry, any reversal, the return, and the customer ledger together. Do not issue a replacement or separate refund until the responsible finance team confirms what has settled and what remains due.

### 5. Keep the audit trail

Retain the original authorization or payment instruction, entry details, trace number, return record, related communications, and the decision to retry, cancel, or replace the payment. This helps distinguish an ordinary refusal from a duplicate, account restriction, or separate authorization issue.

## What should the Receiver do?

A Receiver who sees an unexpected ACH credit should contact the organization that sent it and, where needed, the RDFI using official contact channels. The Receiver should explain that the credit is being declined and ask what identifying details are needed. The Receiver should not share online-banking passwords or one-time security codes with the Originator.

If the credit is connected to a disputed transaction, legal matter, or possible fraud, the Receiver should ask the RDFI what steps apply to that specific situation. R23 is an ACH return reason; it is not a stand-alone legal conclusion about ownership of funds or liability.

## Frequently asked questions

### Does R23 mean the ACH debit was unauthorized?

No. R23 is titled “Credit Entry Refused by Receiver.” It concerns a credit entry. A debit return follows different return-code rules and should be classified using the actual entry and facts.

### Does R23 mean the Receiver received the money?

The code identifies a return of a credit entry, but it does not show every posting or settlement detail in a bank or processor interface. Reconcile the original entry and return with the ODFI before concluding that funds are available, reversed, or owed.

### Can the Originator send the credit again?

Only after resolving why it was refused, confirming the payment is still due, and following the ODFI’s requirements. A return code alone is not approval to retry.

### Is R23 the same as a duplicate return?

No. R24 is the duplicate-entry return reason. Because a reversal may already have been initiated when a file is duplicated, check all related entries before taking another action.

## Sources and disclaimer

- [Nacha: ACH and ISO 20022 return-code mapping guide](https://www.nacha.org/system/files/2023-08/NACHA_ISO20022_Guide_camt.053_returns%2008-09-23.pdf#page=58)
- [Nacha: New Return Reason Code for Sanctions Compliance Obligations](https://www.nacha.org/rules/new-return-reason-code-sanctions-compliance-obligations)
- [Nacha: Proposed Modifications to the Rules, Return Efficiencies (May 2026)](https://www.nacha.org/system/files/2026-05/Proposed%20Modifications%20to%20the%20Rules_3.pdf#page=17)

This article provides general educational information about ACH terminology. It is not legal, accounting, or banking advice. The current Nacha Operating Rules and financial-institution procedures govern specific entries. Confirm requirements and deadlines with your ODFI or qualified adviser.
