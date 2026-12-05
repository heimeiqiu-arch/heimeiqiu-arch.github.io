---
title: "ACH Return Code R24: Duplicate Entry"
date: 2026-12-06
slug: "ach-return-code-r24-duplicate-entry"
url: "/posts/英文/ach-return-code-r24-duplicate-entry/"
description: "Learn what ACH return code R24 means, how a possible duplicate is identified, and how to distinguish an R24 return from an ACH reversal."
tags:
  - "ACH return code R24"
  - "R24 duplicate entry"
  - "ACH duplicate payment"
  - "ACH return reason codes"
  - "ACH reversal"
draft: false
categories:
  - "Payment Guides"
---

**ACH return code R24** means **Duplicate Entry**. It is used when a receiving financial institution (RDFI) receives an ACH entry that appears to duplicate another transaction. Nacha's definition points to matching data such as the trace number, date, dollar amount, or other transaction information.

R24 reports a possible duplicate; it does not by itself explain how the duplicate was created. The issue could involve a repeated file, an entry sent twice, or another situation that causes transactions to look alike. The originating business and its bank should review the payment records before taking action.

## What Does R24 Mean?

Under Nacha's return reason code definition, R24 is “Duplicate Entry.” An RDFI may return an entry that appears to match another transaction based on its trace number, date, amount, or other data. The receiving institution uses the return code to tell the originating side that it treated the entry as a duplicate.

The code does not prove that the originator intentionally sent the payment twice, nor does it identify which system or event caused the match. Reconcile the original and returned entries using the transaction details and ask the ODFI or payment provider to help investigate if the records do not align.

## R24 vs. an ACH Reversal

| Process | Who initiates it? | What it generally means |
|---|---|---|
| R24 return | Receiving Depository Financial Institution (RDFI) | The RDFI is returning an entry it believes is a duplicate |
| ACH reversal | Originator or its ODFI, under applicable rules | A new entry is sent to correct certain errors in a previously originated payment |

An R24 is a return entry that reports a receiving-bank decision. A reversal is a separate correcting entry initiated on the originating side and is subject to specific rules and timing. Nacha lists duplicate entries among the types of errors that may qualify for reversal, but the originating institution must determine whether the circumstances meet the requirements.

For more context, see [ACH Reversal vs. ACH Return: What’s the Difference?](/posts/英文/ach-reversal-vs-ach-return-difference-guide/). Do not send a reversal and also treat an R24 return as a separate refund without first reconciling the original, returned, and correcting entries.

## How an Originator Should Investigate an R24

1. **Identify the original and returned entries.** Compare amount, settlement date, account, trace number, company ID, and entry description.
2. **Check file and application logs.** Look for a repeated file upload, batch retry, duplicate job, timeout recovery, or manual resubmission.
3. **Confirm the settlement and return status.** Determine whether one or both entries reached the RDFI and whether the return has been received and posted.
4. **Reconcile the customer or vendor ledger.** Avoid issuing a separate refund until you know which entry was posted and which was returned.
5. **Ask your ODFI or provider about the return details.** It can help identify what data caused the receiving institution to treat the entry as a duplicate.
6. **Correct the originating process.** Apply appropriate file controls, idempotency checks, approval steps, and reconciliation alerts before future submissions.

If two legitimate payments happen to share data, do not assume the R24 was necessarily an error by the RDFI. Provide supporting records through your bank's investigation process.

## How to Reduce Duplicate ACH Entries

Businesses can reduce accidental duplicates by using a unique payment identifier in internal systems, preventing multiple workers from submitting the same batch, and recording file-level acknowledgements. After a timeout or uncertain upload, check the provider's status before resubmitting the file.

A file can be rejected before processing or accepted and later appear delayed. Those are different cases. Make sure retry logic distinguishes a technical acknowledgment from the payment's processing status, and use the bank's supported method for checking the original submission.

## What a Consumer Can Do

If you see two ACH debits that look alike, check whether each is pending, posted, or returned. Contact your bank promptly if both have posted or if you do not recognize one of them. Provide the dates, amounts, merchant names, and any reference available.

The same merchant name and amount on a statement do not always prove a duplicate; a business could have initiated separate legitimate entries. Ask the merchant and your bank to review the transaction details before assuming how the payment was handled.

## Common Questions

### Does R24 mean I was charged twice?

Not necessarily. R24 means the receiving institution returned an entry as a duplicate. Check whether another matching debit posted and whether the returned entry was credited or removed.

### Who sends an R24 return?

The receiving depository financial institution sends the return through the ACH process when it identifies an entry as a duplicate under the applicable rules.

### Is R24 the same as insufficient funds or an unauthorized debit?

No. R24 concerns a possible duplicate. Insufficient funds and authorization disputes use different return reason codes.

### Can an ACH reversal fix a duplicate entry?

A reversal may be allowed to correct certain erroneous duplicate entries when the requirements are met. The originator should confirm eligibility and procedure with its ODFI; a reversal is not a general-purpose refund.

### Should I resubmit a batch if I do not see the payment?

Not until you confirm the original file's status. A delayed display or timeout does not necessarily mean the entry was never processed. Check with the provider to avoid creating another duplicate.

## Summary

ACH return code R24 means the receiving institution identified an entry as a possible duplicate based on matching transaction data. It is different from a sender-initiated ACH reversal. Reconcile the entries, investigate whether a file or instruction was submitted more than once, and confirm the allowed correction with the ODFI before retrying or refunding.

This article is general educational information, not financial, banking, or legal advice. ACH return handling and reversal requirements depend on current Nacha Rules, the transaction details, and the financial institutions involved. Confirm the correct procedure with your ODFI or payment provider.

## Sources

- [Nacha: ISO 20022 Guide for ACH Returns, R24 definition](https://www.nacha.org/system/files/2023-08/NACHA_ISO20022_Guide_camt.053_returns%2008-09-23.pdf)
- [Nacha: Understanding ACH Reversals](https://www.nacha.org/news/second-chance-understanding-ach-reversals)
- [Nacha: ACH Network Rules on Reversals and Enforcement](https://www.nacha.org/rules/reversals-and-enforcement)
- [Nacha: ACH Return Reason Code Guide](https://www.nacha.org/products/return-reason-code-guide)
