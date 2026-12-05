---
title: "What Is an IMAD or OMAD Number in a Fedwire?"
date: 2026-12-06
slug: "what-is-imad-omad-number-fedwire"
url: "/posts/英文/what-is-imad-omad-number-fedwire/"
description: "Learn what IMAD and OMAD identifiers mean on a Fedwire transfer, when a bank may ask for them, and what these references do not prove."
tags:
  - "IMAD number"
  - "OMAD number"
  - "Fedwire reference"
  - "wire transfer tracking"
  - "Fedwire payment status"
draft: false
categories:
  - "Payment Guides"
---

An **IMAD** and an **OMAD** are identifiers associated with messages processed through the Federal Reserve's Fedwire Funds Service. IMAD stands for **Input Message Accountability Data**; OMAD stands for **Output Message Accountability Data**. They can help financial institutions identify and investigate a specific Fedwire message.

A bank may ask for an IMAD or OMAD when researching a U.S. wire transfer. These references are useful for a Fedwire inquiry, but they are not account numbers, and they do not by themselves prove that the beneficiary's bank credited the beneficiary's account.

## IMAD vs. OMAD

| Identifier | Full name | General purpose |
|---|---|---|
| IMAD | Input Message Accountability Data | Identifies a Fedwire message as it is received from a sending participant |
| OMAD | Output Message Accountability Data | Identifies a Fedwire message as it is delivered to a receiving participant |

The Federal Reserve says successfully processed Fedwire messages contain both IMAD and OMAD identifications. The exact fields shown to a customer can depend on the bank's confirmation or statement format. If the receipt displays only one reference, ask the bank whether it can provide the other identifier or locate it internally.

## When Might I Need One?

If a domestic wire is delayed, missing, or under investigation, the sending bank may use its Fedwire details to check whether a payment message was processed and identify the receiving institution. The bank may ask you for the payment date, amount, sender and recipient details, and any reference shown on your receipt.

For a Fedwire return or investigation, participants can use specific messages and identifiers between institutions. The Federal Reserve's current guidance also explains that an IMAD can be included in a rejection message so a participant can reconcile the rejection with the original message.

A customer normally cannot search the Fedwire system directly. Contact the bank that initiated the transfer and ask whether an IMAD or OMAD is available for the payment.

## Does an IMAD or OMAD Prove the Money Was Credited?

No. An IMAD or OMAD identifies a Fedwire message; it is not a beneficiary account statement or proof that the named recipient has posted the funds. A Fedwire transfer may be settled between participating institutions while the receiving bank still has to apply the credit to a customer's account, subject to its processes and applicable rules.

Ask the sending bank what event the reference confirms: message submission, acceptance by Fedwire, delivery to the receiving participant, or another stage. If you are the sender, ask whether the bank can request an investigation to confirm receipt and credit. The Federal Reserve's Fedwire service guidance describes a separate investigation request for this purpose.

For international transfers carried over SWIFT, a UETR is a different reference used in payment tracking. Do not treat an IMAD or OMAD as a UETR; see [What Is a UETR? How SWIFT Payment Tracking Works](/posts/英文/what-is-uetr-swift-payment-reference-tracking/).

## What to Ask Your Bank

If a wire is delayed or a recipient cannot locate it, contact the sending bank and ask:

1. Was the payment sent through Fedwire, another wire route, or a different payment service?
2. Was it accepted and processed, or rejected before processing?
3. Can you provide the IMAD, OMAD, or the reference needed for a Fedwire investigation?
4. What does the current status confirm about delivery to the receiving institution?
5. Can the bank request confirmation that the beneficiary's institution received and credited the payment?
6. Is there a return, correction, or recall request in progress?

Keep the receipt and reference numbers. Do not send another payment until the bank clarifies the original transaction's status and you verify the recipient's instructions.

## IMAD/OMAD vs. Other Payment References

| Reference | Used for | Typical scope |
|---|---|---|
| IMAD/OMAD | Identifying a Fedwire message | Fedwire Funds Service messages |
| UETR | Tracking an eligible SWIFT payment through participating institutions | SWIFT payment chain |
| Bank reference | Locating a transaction in a bank's own systems | One bank or payment provider |
| EndToEndId | Identifying a payment across the SEPA payment chain | SEPA payment processing and reconciliation |

The formats and purposes differ. A customer may see more than one reference for one transfer because a bank, a payment network, and an accounting system can each maintain identifiers for their own processing needs.

## Common Questions

### Are IMAD and OMAD the same number?

No. They are distinct identifiers associated with the input and output sides of a Fedwire message. A bank may have access to both even if its customer receipt displays only one.

### Can I use an IMAD to track a wire online?

Usually, it is a reference for the bank to use in an investigation rather than a public tracking code. Ask the sending bank to look up the payment and explain the latest status.

### Does an IMAD mean the wire was successful?

Not by itself. Ask the bank whether the message was accepted and processed and what evidence confirms the beneficiary institution's receipt or the customer's credit.

### What if my bank cannot find an IMAD?

The payment may have used a different route, the reference may not be displayed in the customer channel, or the institution may need other details to locate it. Provide the date, amount, account details, and bank reference, and ask which payment system handled the transfer.

### Should I share an IMAD publicly?

Treat it as payment-related transaction information. Share it only with the sending or receiving bank, the intended business counterparty, or another authorized party who needs it for reconciliation.

## Summary

IMAD and OMAD are Fedwire message identifiers used by financial institutions to identify and investigate processed messages. They can help a bank locate a wire, but they do not alone show that the beneficiary's account has been credited. Ask the sending bank what each reference confirms and what investigation can verify the recipient-side status.

This article is general educational information, not financial, banking, or legal advice. Payment references and investigation procedures vary by payment route and institution. Confirm the meaning and status of a specific transfer with the bank that sent it.

## Sources

- [Federal Reserve Financial Services: Fedwire Funds Service FAQs](https://www.frbservices.org/financial-services/fedwire-funds-service/)
- [Federal Reserve Financial Services: Fedwire ISO 20022 Format FAQs](https://www.frbservices.org/resources/financial-services/wires/fedwire-services-frequently-asked-questions/fedwire-service-iso-20022-faq/format-faq/)
- [Federal Reserve Financial Services: Fedwire Business Continuity Guide](https://www.frbservices.org/financial-services/fedwire-funds-service/fedwire-funds-service-business-continuity-guide/)
- [Federal Reserve: Fedwire Funds Service Overview](https://www.federalreserve.gov/paymentsystems/fedfunds_about.htm)
