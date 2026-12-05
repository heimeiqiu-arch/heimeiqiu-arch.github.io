---
title: "ACH File Format Basics: Record Types, Batches, and Control Totals"
date: 2026-12-05
slug: "ach-file-format-record-types-batches-control-totals"
url: "/posts/英文/ach-file-format-record-types-batches-control-totals/"
description: "Understand the basic ACH file layout, including 94-character records, batch and entry records, addenda, control totals, and padding."
tags:
  - "ACH file format"
  - "ACH record types"
  - "ACH batch header"
  - "ACH file control record"
  - "ACH file validation"
draft: false
categories:
  - "Payment Guides"
---

An ACH file is a structured text file made up of fixed-width records. Each record contains fields in defined positions, and the records appear in a required order. A file generally contains one or more batches, with entry details that carry individual ACH payments.

Understanding the basic layout helps operations and software teams read bank files, interpret validation errors, and reconcile payment activity. A format overview is not a substitute for the ODFI’s current file specifications or the Nacha Operating Rules.

## ACH File Structure at a Glance

An ACH file uses records that are **94 characters long**. The first character of a record identifies its type. A typical sequence is:

1. **File Header Record (type 1)** — identifies file-level information, including the immediate origin and destination.
2. **Company/Batch Header Record (type 5)** — begins a batch and provides group details such as the Company ID, SEC Code, description, and Effective Entry Date.
3. **Entry Detail Record (type 6)** — carries payment-level information, including the receiving account, amount, transaction code, and trace number.
4. **Addenda Record (type 7)** — carries optional payment-related information when the entry type permits it.
5. **Batch Control Record (type 8)** — closes a batch and summarizes entry counts, totals, and a hash total.
6. **File Control Record (type 9)** — closes the file and summarizes the number of batches and entries along with file-level totals.
7. **Padding records (type 9)** — may be added to meet the required blocking factor.

Not every Entry Detail Record has an Addenda Record. The permitted addenda count and purpose depend on the Standard Entry Class (SEC) Code and transaction type.

## Why ACH Files Use Fixed-Width Records

Each record has a fixed length and fields at assigned positions. That lets financial institutions and ACH processing systems read information consistently, including routing information, account data, amounts, SEC Codes, and trace numbers.

An ACH file is not a comma-separated spreadsheet. A missing space, an incorrectly padded number, or a value placed in the wrong character position can make a record invalid or cause a file to be rejected. The format includes rules for numeric and alphanumeric fields, and the ODFI may have validation requirements beyond the general format.

## File, Batch, and Entry Levels

ACH data is organized at more than one level:

- **File-level fields** apply to the overall submission, including where the file is going and who is sending it.
- **Batch-level fields** describe a group of related payments. Entries are commonly batched using shared attributes such as SEC Code, effective date, Company ID, and batch description.
- **Entry-level fields** describe one payment instruction, including its amount, account information, transaction code, and trace number.
- **Addenda information** may accompany an entry to carry additional remittance or payment-related details when supported.

This structure is why changing a batch-level value can require entries to be separated into different batches, even if they are part of the same payroll or vendor payment run. The ODFI’s specifications determine which fields must match for a batch.

## What Do the Batch and File Control Records Do?

The Batch Control Record closes a batch and summarizes information such as the number of entries, debit and credit totals, and a hash total. The File Control Record provides corresponding summaries for the file, including batch and entry counts and totals.

These control records support balancing and file validation. They do not prove that each individual entry is correct, authorized, funded, or eventually settled. A file can have internally consistent control totals and still contain an incorrect account number or a duplicate payment.

A hash total is a numeric control used to help detect certain data inconsistencies. It is not a cryptographic signature or security proof. Follow the ODFI’s specific calculation rules and test examples; do not substitute a software library’s generic checksum.

## What Is the ACH Blocking Factor?

ACH files use a blocking factor of **10**. The number of records in the file is padded so that the total is a multiple of 10. When padding is needed, the file uses records filled with nines.

Padding is a file-format requirement and is separate from payment and batch totals. Padding records do not represent additional customer payments. A processor or bank may report a different logical entry count from the raw line count because the latter can include padding.

## How Do ACH Trace Numbers Fit In?

Each Entry Detail Record has a Trace Number assigned by the ODFI. Nacha’s ACH developer guide places the field in positions 80–94 and describes it as a unique identifier for each entry within a batch and file.

The trace number helps a financial institution research an ACH entry, but it is not a public tracking number. See [What Is an ACH Trace Number? How to Find and Use It](/posts/英文/what-is-an-ach-trace-number-how-to-find-it/) for where it may appear and what information to provide when asking a bank to locate a payment.

## Balanced and Unbalanced Files

A balanced file includes an offset or settlement account entry within the file. An unbalanced file does not carry that offset entry; the ODFI manages the offset outside the submitted file under its arrangement with the Originator.

Whether a file should be balanced depends on the ODFI’s implementation. Do not add or omit an offset entry based solely on a generic file-format example. For more detail, see [Balanced vs. Unbalanced ACH Files: What Originators Should Know](/posts/英文/balanced-vs-unbalanced-ach-files-offset-entry-guide/).

## A Practical ACH File Validation Checklist

Before submitting a file, an Originator or service provider should:

1. **Check record length.** Verify that each record is exactly 94 characters before line endings.
2. **Check record order.** Confirm that file, batch, entry, addenda, and control records appear in the expected sequence.
3. **Validate required fields.** Check values, field positions, numeric formatting, and padding for the applicable SEC Code.
4. **Validate batch grouping.** Confirm that entries sharing a batch have the appropriate SEC Code, date, Company ID, and other required fields.
5. **Recalculate control totals.** Compare batch and file entry counts, debit and credit totals, and hash totals to the entries.
6. **Check the trace number sequence.** Ensure trace numbers follow the ODFI’s rules and are unique as required.
7. **Confirm addenda rules.** Verify that the SEC Code permits the addenda records included and that their format is correct.
8. **Confirm offset treatment.** Follow the bank’s balanced or unbalanced file requirements.
9. **Use a test process.** Submit test data through the approved channel and review validation feedback before production.

Never use real account information in an unapproved test environment. Follow the ODFI’s security procedures for transmitting ACH data.

## Common Questions

### How many characters are in an ACH record?

An ACH record is 94 characters long, excluding line-ending characters used by a computer system.

### Does every entry have an addenda record?

No. Addenda records are optional or restricted depending on the SEC Code and entry type. Check current file specifications for the transaction.

### Are control totals a guarantee that the payment file is correct?

No. They help validate structure and totals. They do not verify every account number, customer authorization, funding source, or settlement outcome.

### Do padding records count as ACH payments?

No. They help complete the file to the required blocking factor. They are not additional payment entries.

### Is the ACH trace number the same as the batch number?

No. A trace number identifies an entry; the batch number identifies a batch within a file. The two fields serve different purposes.

## Summary

An ACH file is a fixed-width 94-character record format with file, batch, entry, addenda, and control records. Batch and file control records summarize counts and totals, and padding may be used to meet the 10-record blocking factor.

These structures make payment files easier to validate and process, but correct formatting alone does not guarantee correct authorization, funding, posting, or settlement. This article is general educational information, not legal, banking, or compliance advice. Use the current ODFI specifications and Nacha Operating Rules for implementation.

## Sources

- [Nacha ACH Guide for Developers: ACH File Overview](https://achdevguide.nacha.org/ach-file-overview)
- [Nacha ACH Guide for Developers: ACH File Details](https://achdevguide.nacha.org/ach-file-details)
- [Federal Reserve Financial Services: Fundamentals of Financial EDI — ACH File Structure](https://www.frbservices.org/wp-content/uploads/fedpayments-reporter-fundamentals.pdf)
