---
title: "ACH Notification of Change (NOC) vs. Return Entry: Key Differences"
date: 2026-12-05
slug: "ach-notification-of-change-noc-vs-return-entry-guide"
url: "/posts/英文/ach-notification-of-change-noc-vs-return-entry-guide/"
description: "Learn how an ACH Notification of Change (NOC) differs from a return entry, what common C codes indicate, and how Originators should handle corrections."
tags:
  - "ACH Notification of Change"
  - "ACH NOC"
  - "ACH return vs NOC"
  - "ACH change codes"
  - "ACH account information"
draft: false
categories:
  - "Payment Guides"
---

An **ACH Notification of Change (NOC)** and an **ACH return entry** are both exception messages, but they communicate different outcomes. A return sends an entry back because it could not be processed or should not remain posted. An NOC generally tells the Originator that a posted entry contained information that should be corrected for future entries.

That distinction matters for reconciliation, account maintenance, and authorization controls. An NOC is not a new payment, a reversal, or permission to submit another debit. A return does not itself provide corrected account data.

## ACH NOC vs. Return at a Glance

| Item | Notification of Change (NOC) | Return entry |
|---|---|---|
| Main purpose | Reports information that should be corrected on future entries | Sends an entry back under an applicable return reason |
| Typical effect | The original payment may already have posted; the NOC is non-monetary | The original entry is returned and funds are handled through the return process |
| Identifying code family | Common NOC change codes begin with C | Return reason codes begin with R |
| Typical follow-up | Review the corrected data and update the relevant record | Investigate the return reason and decide on an allowed next step |
| Does it authorize another debit? | No | No |

The exact outcome depends on the entry, the applicable Nacha Operating Rules, and the financial institutions’ procedures. Ask the ODFI or payment provider when an exception record is unclear.

## What Is an ACH Notification of Change?

An NOC is a non-monetary ACH entry used by a Receiving Depository Financial Institution (RDFI) to report that information in an entry should be corrected. It can include a change code and corrected data that the Originator can use when preparing future entries.

The correction is associated with an entry that has been processed. It does not mean the transaction amount was returned. Nacha’s ACH developer materials describe an NOC as a way for the RDFI to provide corrected customer information, such as a deposit account number or transaction code. The message should be handled as a controlled data update, not as a request to infer missing information. See [Nacha’s ACH developer guide to return and change-code fields](https://achdevguide.nacha.org/ach-file-details) and its [ISO 20022 guide for ACH returns and notifications of change](https://www.nacha.org/ISOresources).

### Common NOC change codes

Some frequently encountered change codes include:

- **C01 — Incorrect DFI Account Number:** the account number should be corrected.
- **C02 — Incorrect Routing Number:** the routing number should be corrected.
- **C03 — Incorrect Routing Number and Incorrect DFI Account Number:** both fields need correction.

The code and corrected-data field should be read together. Change codes describe the reported data issue; they do not prove that the Originator’s customer record, authorization, or business relationship is otherwise valid. Check the current Nacha Operating Rules and the ODFI’s implementation guidance for the complete code set and formatting requirements.

## What Is an ACH Return Entry?

A return entry communicates that an ACH entry is being sent back under a specific return reason code. The reason may relate to account status or data, authorization, funds, or another condition defined by the applicable rules.

For example, an account-data return such as R03 or R04 is not the same message as an NOC. R03 and R04 identify different account-number conditions; see [ACH Return Codes R03 vs. R04: No Account or Invalid Number?](/posts/英文/ach-return-codes-r03-vs-r04-no-account-invalid-number/). A return code tells the Originator why the entry was returned, while an NOC communicates a correction for future entries.

A return does not automatically tell the Originator what the corrected account information should be. Do not use an R code as a reason to guess at a new routing or account number.

## Why an NOC Is Not a Return or Reversal

An NOC is a notice to correct information. It does not, by itself, move money back or cancel the original payment. A return is an exception that returns the entry under its applicable reason code. A reversal is a separate process used only in defined circumstances; it should not be treated as a general way to undo a payment.

This distinction affects payment operations:

1. **Reconcile the original entry separately.** Do not record an NOC as a second payment or assume it changed the original settlement.
2. **Identify the message type.** Confirm whether the record is an NOC, a return, or another exception before assigning follow-up.
3. **Keep authorization review separate.** Correct account data does not create or renew authorization for a debit.
4. **Use the actual bank-provided reason and data.** Do not replace missing fields with assumptions or reverse-engineered values.

## How Businesses Should Handle an NOC

Nacha’s Originator guidance states that, in most cases, the Originator must make requested changes within six Banking Days or before initiating another entry, whichever is later. Some situations may have different treatment, so confirm the applicable rule and timing with the ODFI. See [Nacha’s Originator Essentials guidance](https://www.nacha.org/sites/default/files/2024-10/RMAG_Originator_Essentials.pdf).

A practical review process is:

1. **Capture the complete NOC record.** Retain the trace number, original entry details, change code, corrected data, and receipt date.
2. **Match it to the right account and payment record.** Use established identifiers and reconciliation controls; do not rely on a name alone.
3. **Validate the requested update against the record.** Confirm that the corrected fields map to the expected customer or vendor record and that the data is correctly formatted.
4. **Update the source record through a controlled workflow.** Record what changed, when, by whom, and which NOC supplied the information.
5. **Propagate the correction to future payment files.** Review billing, payroll, vendor, or other systems that may hold a separate copy of the old details.
6. **Meet the applicable deadline.** Apply the change in the timeframe required by the current Rules and the ODFI’s procedures.
7. **Escalate mismatches or unclear data.** Contact the ODFI or payment provider rather than guessing or silently editing the value.

The details in the NOC should be protected as sensitive payment information. Limit access to staff who need it, use approved secure systems, and avoid sharing complete account details through ordinary email or chat.

## Does an NOC Validate an Account or Authorize a Debit?

An NOC supplies corrected information through a network process; it does not replace the Originator’s authorization records or general account-management controls. Nacha guidance for WEB debits explains that an account-number change requested by an RDFI through the NOC process is warranted by the RDFI and need not be independently revalidated by the Originator, provided the Originator correctly applies the change. That specific rule context should not be generalized to every transaction type or every data field. See [Nacha’s WEB debit account-validation guidance](https://www.nacha.org/rules/supplementing-fraud-detection-standards-web-debits).

Account validation and authorization answer different questions. Validation methods can help check account information or whether an account can accept entries; authorization concerns whether the Originator has the required permission for the payment. A prenote or micro-entry also has its own rules and limitations; see [ACH Prenote vs. Micro-Entry: Account Verification and Its Limits](/posts/英文/ach-prenote-vs-micro-entry-account-validation-guide/).

## Common Questions

### Does an NOC mean the payment failed?

Not necessarily. An NOC is generally sent after a posted entry when the RDFI reports information that should be corrected for future entries. It is not itself a return of the payment.

### Does an NOC return the money?

No. An NOC is non-monetary. A return entry is the process that reports an entry being sent back under a return reason code.

### How quickly must an Originator apply an NOC?

Nacha’s guidance says that in most cases the change must be made within six Banking Days or before initiating another entry, whichever is later. Confirm the current rule and any transaction-specific exception with the ODFI.

### Can the Originator use an NOC to debit a new account?

An NOC is not debit authorization. Follow the applicable authorization requirements and confirm that the correction is accurately applied before preparing a future entry.

### What should an Originator do if the NOC data does not match its records?

Do not guess or overwrite the record. Preserve the notice, check the original payment and customer or vendor records, and ask the ODFI or payment provider how to resolve the mismatch.

### Are all NOC change codes C01, C02, or C03?

No. These are common examples, not a complete list. Consult the current Nacha Operating Rules and your ODFI’s instructions for the full code set and correct data format.

## Summary

An ACH NOC reports information to correct on future entries, while a return entry sends an entry back under a return reason code. The NOC does not itself return funds, reverse a payment, or provide debit authorization. Match the notice to the original entry, apply verified corrections through a controlled workflow, and follow the applicable timing and ODFI procedures.

This article is general educational information, not legal, banking, or compliance advice. ACH participants should consult the current Nacha Operating Rules and their ODFI for guidance on a specific entry.

## Sources

- [Nacha ACH Guide for Developers: ACH File Details](https://achdevguide.nacha.org/ach-file-details)
- [Nacha ISO 20022 Resources: Returns and Notifications of Change](https://www.nacha.org/ISOresources)
- [Nacha: RMAG Originator Essentials](https://www.nacha.org/sites/default/files/2024-10/RMAG_Originator_Essentials.pdf)
- [Nacha: Supplementing Fraud Detection Standards for WEB Debits](https://www.nacha.org/rules/supplementing-fraud-detection-standards-web-debits)
