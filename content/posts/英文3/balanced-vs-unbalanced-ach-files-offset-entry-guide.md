---
title: "Balanced vs. Unbalanced ACH Files: What Originators Should Know"
date: 2026-12-05
slug: "balanced-vs-unbalanced-ach-files-offset-entry-guide"
url: "/posts/英文/balanced-vs-unbalanced-ach-files-offset-entry-guide/"
description: "Learn how balanced and unbalanced ACH files handle offset entries, settlement accounts, file totals, and ODFI processing requirements."
tags:
  - "balanced ACH file"
  - "unbalanced ACH file"
  - "ACH offset entry"
  - "ACH settlement account"
  - "ACH file format"
draft: false
categories:
  - "Payment Guides"
---

A **balanced ACH file** includes an offset or settlement account entry in the file. An **unbalanced ACH file** does not carry the offset entry; the Originating Depository Financial Institution (ODFI) manages that offset outside the file, such as through its own accounting process.

The distinction affects how a business prepares a file and how its bank funds or settles the entries. It does not change what each customer payment entry means or replace the need for accurate authorization, funding, and file controls. The ODFI’s specifications determine which format an Originator should use.

## Balanced vs. Unbalanced ACH Files at a Glance

| Feature | Balanced file | Unbalanced file |
|---|---|---|
| Offset account included in file? | Yes, the file carries the offset entry | No, the offset account is not carried in the file |
| Who manages the offset? | It is part of the submitted file and is processed under ODFI procedures | The ODFI manages the offset outside the file |
| Typical use | When the ODFI accepts or requires the Originator to provide an offset entry | When the bank handles funding and offset outside the Originator’s file |
| What the Originator must confirm | Which account is used and how the entry is formatted | How the bank funds or accounts for the file without an included offset |
| Does the format change customer authorization? | No | No |

Nacha’s [ACH File Overview](https://achdevguide.nacha.org/ach-file-overview) defines an unbalanced file as one that does not carry the offset (settlement) account within the file, while a balanced file does. The ODFI’s program documentation determines the acceptable arrangement.

## What Is an ACH Offset Entry?

An offset entry is an ACH entry that balances the payment activity from the Originator’s perspective. If a business sends ACH credits to pay employees or suppliers, the entries credit recipients’ accounts. A corresponding debit to the business’s funding account can provide the other side of the funds movement. If the business collects ACH debits, the offset direction may be a credit to its account.

The exact design depends on the file, transaction direction, ODFI, and bank arrangement. A bank may offset at the item, batch, or file level, and some arrangements use an internal accounting transfer rather than an offsetting ACH entry. An Originator should not assume every payment file needs its own balancing entry.

## How a Balanced ACH File Works

A balanced file includes the offsetting entry as part of the file data submitted for processing. The file therefore carries both the customer-facing payment entries and the offset entry used under the bank’s arrangement.

For example, a payroll file might contain several credit entries to employees and a debit offset for the employer’s funding account. If the total credits and offset debit match, the file balances. If the amounts do not match, the file may fail validation or require correction according to the ODFI’s requirements.

A balanced file does not mean the ODFI will accept every entry or that the sender’s account has sufficient funds. The bank may apply separate exposure limits, funding checks, file review, and risk controls. A file that balances mathematically can still be rejected or held for other reasons.

## How an Unbalanced ACH File Works

An unbalanced file contains the entries sent for processing but leaves the offset account outside the submitted file. The ODFI manages the offset separately, using the funding and accounting arrangement agreed with the Originator.

For example, a business may send payroll credit entries without including a debit to its own account in the file. Its ODFI may obtain funding through an internal account relationship or apply another approved method. “Unbalanced” does not mean the bank ignores settlement or that the Originator has no funding obligation.

## Which Format Should an Originator Use?

Use the format your ODFI requires. A bank may accept one format and reject the other, require a particular offset account, or configure offsets differently for credits and debits. Ask the bank for its current ACH file specifications before changing a production integration.

Confirm:

- Whether the ODFI expects balanced or unbalanced files
- Which account may be used for an offset
- Whether the offset is applied per entry, batch, or file
- How mixed credit and debit batches are handled
- Whether the file should include an offset for the net amount
- How prefunding, settlement, exposure limits, and returns are handled
- How to test the format before sending live entries

Do not add an offset entry simply because an ACH file appears to need an accounting counterpart. If the ODFI already applies an offset externally, adding one may create a duplicate debit or credit. Conversely, omitting a required offset may cause a file rejection or incorrect funding treatment.

## File Balancing Is Not Authorization or Reconciliation

Balancing is a file and settlement design question. It does not answer whether a customer authorized a debit, whether account information is valid, or whether an entry was later returned.

A complete operation should keep separate controls for:

- Customer authorization or payment instructions
- File and batch totals
- Funding and exposure limits
- Offset account and processing arrangement
- Entry identifiers such as the [ACH trace number](/posts/英文/what-is-an-ach-trace-number-how-to-find-it/)
- Returns, reversals, and later bank reporting

A mathematically balanced file can still contain the wrong amount, wrong account, duplicate entries, or entries without proper authorization. Review file totals alongside entry-level validation and approval controls.

## Common Problems to Watch For

### Duplicate offset entries

If the ODFI applies its own offset and the Originator also inserts one, the funding account could be debited or credited twice. Confirm responsibility for the offset before changing a file.

### A mismatch between the offset and payment totals

The offset amount must follow the bank’s design. Differences in sign, debit or credit direction, or netting treatment can cause the file to fail validation.

### Wrong account selection

An offset affects a funding or settlement account. Confirm the account with the ODFI through an authorized channel; do not rely on an old test file or copied template.

### Assuming file acceptance means funding is complete

A processor’s receipt or format validation may happen before final settlement. Ask which status confirms acceptance, settlement, and funding, and whether a return or hold may still occur.

### Confusing the ERP balance with the ACH file balance

An accounting ledger may show the same total as the ACH file while using different account mappings or timing. Reconcile the bank’s entry report to the business ledger after processing.

## Common Questions

### Does a balanced file include the Originator’s account?

It includes an offset entry tied to the account arrangement used by the ODFI. The exact fields and account details depend on the bank and should come from its approved specifications.

### Does an unbalanced file mean the ACH payment is unfunded?

No. It means the offset account is not carried within the file. The ODFI still has a funding and settlement arrangement with the Originator.

### Can a file contain both ACH credits and debits and still be balanced?

Possibly, depending on the ODFI’s file structure and how it calculates the offset. Ask the bank how it handles mixed batches, netting, and offset entries.

### Will an ODFI accept either file format?

Not necessarily. The ODFI may support only one arrangement for a particular product or customer. Follow the bank’s written specifications.

### Does a balanced file guarantee that every entry will settle?

No. A balanced file only addresses the relationship between its entry totals and offset treatment. Individual entries can still be held, returned, rejected, or processed on a different date.

## Summary

A balanced ACH file carries its offset account entry in the file. An unbalanced file leaves the offset outside the file for the ODFI to manage. Both formats can support ACH processing, but the bank’s file and funding requirements determine which one an Originator should submit.

Confirm offset direction, account, netting, file totals, and funding procedures with the ODFI before implementing a change. This article is general educational information, not legal, banking, or accounting advice. Consult your ODFI’s current ACH specifications for your specific file arrangement.

## Sources

- [Nacha ACH Guide for Developers: ACH File Overview](https://achdevguide.nacha.org/ach-file-overview)
- [Nacha ACH Guide for Developers: How ACH Works](https://achdevguide.nacha.org/how-ach-works)
- [Nacha RMAG: Originator Essentials](https://www.nacha.org/sites/default/files/2024-10/RMAG_Originator_Essentials.pdf)
- [Federal Reserve: The 2013 Federal Reserve Payments Study, Offset Entries](https://www.frbservices.org/wp-content/uploads/2013-fed-res-paymt-study-detailed-rpt.pdf)
