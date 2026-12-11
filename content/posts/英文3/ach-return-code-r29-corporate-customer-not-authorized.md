---
title: "ACH Return Code R29: Corporate Customer Advises Not Authorized"
date: 2026-12-11
slug: "ach-return-code-r29-corporate-customer-not-authorized"
url: "/posts/英文/ach-return-code-r29-corporate-customer-not-authorized/"
description: "Learn what ACH return code R29 means for CCD and CTX debits to non-consumer accounts, how it differs from R10, and what businesses should review."
tags:
  - "ACH return code R29"
  - "Corporate ACH debit"
  - "Unauthorized ACH return"
  - "CCD and CTX entries"
  - "ACH authorization"
draft: false
categories:
  - "Payment Guides"
---

ACH return code **R29** means a corporate Receiver has told its bank that a specific ACH entry was not authorized. Nacha describes R29 for CCD and CTX entries to non-consumer accounts. The code identifies the Receiver's authorization claim; it does not, by itself, explain the underlying disagreement or determine the parties' rights outside the ACH process.

## When Is R29 Used?

R29 is associated with a debit entry to a non-consumer account when the corporate Receiver advises its bank that the specific entry was not authorized. It is distinct from **R10**, which addresses certain consumer-account claims, and from **R11**, which concerns an entry that does not comply with the terms of an authorization.

The Standard Entry Class (SEC) code and account type matter. Do not select a return code solely because the word “unauthorized” appears in a complaint. The receiving financial institution (RDFI) determines the applicable return reason under the Nacha Operating Rules and its procedures.

## R29 Compared with R10 and R11

| Code | General distinction | Context |
|---|---|---|
| R29 | Corporate customer advises that a specific entry was not authorized | CCD or CTX to a non-consumer account |
| R10 | Consumer advises that the Originator is unknown or not authorized to debit the account | Consumer account |
| R11 | Customer says the entry does not match the authorization terms | A claim about an authorized relationship, but an entry detail is inconsistent |

The summaries above are practical orientation, not a substitute for the full return-code definitions and current Nacha Operating Rules. See Nacha's [guidance on differentiating unauthorized return reasons](https://www.nacha.org/rules/differentiating-unauthorized-return-reasons).

## What Should an Originator Review?

When a business receives an R29 return, it can reconcile the returned entry to its ACH file and customer records. Useful items to review may include:

- The Receiver's account and the entry's SEC code.
- The authorization or agreement applicable to the debit, including its scope and effective date.
- The amount, date, frequency, and purpose of the entry against the authorization.
- The company name, Company ID, and description presented to the Receiver.
- Related invoices, service records, and communications that may clarify the dispute.

Keep records consistent with applicable rules, contractual duties, and your financial institution's requirements. If the authorization is unclear or the Receiver disputes it, contact your ODFI or payments provider for case-specific guidance.

## Can the Debit Simply Be Sent Again?

A returned debit should not be reinitiated automatically. First establish why it was returned, whether a valid authorization covers a new debit, and whether reinitiation is permitted under the current rules and the ODFI's instructions. Repeating an entry without addressing the underlying authorization concern may create additional returns and compliance risk.

A return is also not the same as a reversal. Reversals are limited to specific erroneous-entry circumstances and time requirements. See this overview of [ACH reversals versus returns](/posts/英文/ach-reversal-vs-ach-return-difference-guide/).

## R29 and ACH Return Monitoring

Nacha includes R29 among unauthorized debit return codes used in ACH Network risk monitoring. Originators and third-party senders should monitor their return data, investigate patterns, and work with their ODFI on applicable thresholds and corrective steps. A single code should be interpreted with the surrounding transaction facts and the current rules.

For broader context, review the guide to [ACH return code R07 versus R10](/posts/英文/ach-return-code-r07-vs-r10-revoked-vs-unauthorized/) and the explanation of [CCD versus PPD SEC codes](/posts/英文/ach-sec-code-ccd-vs-ppd-business-vs-consumer/).

## Frequently Asked Questions

### Does R29 mean the account is closed?

No. R29 concerns an authorization claim by a corporate Receiver. Account closure has a different return reason.

### Is R29 the corporate version of every R10 return?

No. R29 applies in the relevant non-consumer context, while R10 concerns consumer claims under its definition. The entry type and circumstances determine the appropriate code.

### Does R29 prove that the Originator acted improperly?

No. It reports the reason the entry was returned. The parties may need to review the authorization, transaction details, and applicable agreements to understand the dispute.

### Should a business retry an R29 debit?

Not without investigating the return and confirming that a new debit is properly authorized and allowed. Ask the ODFI or provider about the specific case.

---

This article is general educational information about ACH terminology. It is not legal, accounting, or banking advice. Nacha Operating Rules and financial-institution procedures govern the handling of specific entries. Verify requirements with your ODFI or qualified adviser.
