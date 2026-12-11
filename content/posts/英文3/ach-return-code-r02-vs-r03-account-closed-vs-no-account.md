---
title: "ACH Return Code R02 vs. R03: Account Closed or Not Found?"
date: 2026-12-11
slug: "ach-return-code-r02-vs-r03-account-closed-vs-no-account"
url: "/posts/英文/ach-return-code-r02-vs-r03-account-closed-vs-no-account/"
description: "Compare ACH return codes R02 and R03: learn when an account is closed versus not found, what to verify, and why the codes are not interchangeable."
tags:
  - "ACH return code R02"
  - "ACH return code R03"
  - "Account closed ACH"
  - "No account ACH return"
  - "ACH return codes"
draft: false
categories:
  - "Payment Guides"
---

ACH return codes **R02** and **R03** both indicate that an ACH entry could not be processed because of an account problem, but they describe different conditions. **R02 means the account was previously active and has been closed. R03 means the account number does not correspond to the identified Receiver, or the designated account does not exist.** Use the return details to investigate the data; do not treat one code as a synonym for the other.

## R02 vs. R03 at a Glance

| Code | Nacha return reason | What it generally means |
|---|---|---|
| R02 | Account Closed | An account that was previously active has been closed by the customer or the receiving financial institution |
| R03 | No Account/Unable to Locate Account | The account number structure is valid, but it does not match the identified Receiver, or the designated account is not an existing account |

These are return reasons reported through the ACH process. The code alone may not tell an Originator whether the account was entered incorrectly, changed, or closed for another reason.

## What Does ACH Return Code R02 Mean?

R02 identifies a previously active account that has been closed. A customer may have closed it, or the receiving depository financial institution (RDFI) may have closed it. R02 is an administrative return, not a statement that the debit lacked authorization or that the account merely had insufficient funds.

If a business receives R02, it should stop relying on the closed account details. Contact the customer through a known, appropriate channel to confirm whether there is a replacement account and obtain any new authorization required before initiating another debit. Do not assume the bank will provide replacement account details.

## What Does ACH Return Code R03 Mean?

R03 means the account number is structurally valid but cannot be matched to the Receiver named in the entry, or the account number designated is not an existing account. The account may have been mistyped, may belong to a different account holder, or may no longer be available. The code does not identify which of these explanations applies.

Verify the account details with the Receiver using a trusted channel. Compare the account number and Receiver name with the source authorization and the information supplied for the payment. If the data is corrected, follow the Originator's standard validation and authorization steps before sending a new entry.

## How R02 and R03 Differ from Other Common Returns

R02 and R03 are different from **R01 (Insufficient Funds)**, which means the available balance or cash reserve is not sufficient to cover the debit. See the guide to [R01 vs. R09 insufficient and uncollected funds](/posts/英文/ach-return-code-r01-vs-r09-insufficient-vs-uncollected-funds/).

They also differ from **R04 (Invalid Account Number Structure)**. R04 concerns an account number that fails the required structure or check-digit validation; R03 concerns a structurally valid number that cannot be located for the Receiver or account. The existing guide to [R03 vs. R04 account errors](/posts/英文/ach-return-codes-r03-vs-r04-no-account-invalid-number/) explains that distinction.

A returned item is also not automatically an ACH reversal. A reversal is limited to specified erroneous-entry circumstances. Read [ACH reversal vs. ACH return](/posts/英文/ach-reversal-vs-ach-return-difference-guide/) before deciding which process may apply.

## Timing and Next Steps

Nacha's return-code table gives the ordinary timeframe for these return entries as two banking days from settlement, subject to the applicable Rules and processing details. Nacha has also described same-day processing options for RDFIs returning administrative codes such as R02 and R03. Timing in a specific case depends on the RDFI, ACH Operator processing, and applicable rules.

For an Originator, practical steps include:

1. Record the return code, trace information, settlement date, and affected customer or invoice.
2. Stop repeat attempts to the same details while the reason is unresolved.
3. Check the stored account data against the original instruction and recent changes.
4. Contact the Receiver through a previously verified channel if updated information is needed.
5. Confirm authorization and processing requirements with the ODFI or payments provider before submitting a new entry.

For recurring business payments, clear procedures for account changes and authorization records can reduce avoidable returns. A prenote or micro-entry may be used in certain account-validation processes, but neither should be described as a guarantee that a later debit will succeed. See [prenotes vs. micro-entries for account validation](/posts/英文/ach-prenote-vs-micro-entry-account-validation-guide/).

## Frequently Asked Questions

### Does R02 mean insufficient funds?

No. R02 means the account has been closed. Insufficient funds are described by R01.

### Does R03 prove the customer gave an invalid account number?

No. R03 reports that the account could not be located for the Receiver or does not exist as designated. The code does not establish how the mismatch occurred.

### Can a business retry an R02 or R03 debit?

Do not simply resend the same entry. First resolve the account issue, confirm current details with the Receiver, and follow the required authorization and ODFI procedures.

### Are R02 and R03 consumer-only codes?

No. These return reasons can apply to consumer or non-consumer accounts. The underlying entry and applicable ACH rules still matter.

---

This article provides general educational information about ACH terminology. It is not legal, accounting, or banking advice. Nacha Operating Rules and financial-institution procedures govern specific entries. Confirm current requirements with your ODFI or qualified adviser.
