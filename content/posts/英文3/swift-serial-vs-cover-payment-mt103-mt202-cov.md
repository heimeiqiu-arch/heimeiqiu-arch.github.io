---
title: "SWIFT Serial vs. Cover Payments: MT103 and MT202 COV"
date: 2026-12-06
slug: "swift-serial-vs-cover-payment-mt103-mt202-cov"
url: "/posts/英文/swift-serial-vs-cover-payment-mt103-mt202-cov/"
description: "Compare serial and cover payment routes in international banking, including MT103, MT202 COV, and the separate movement of messages and funds."
tags:
  - "SWIFT serial vs cover payment"
  - "MT103"
  - "MT202 COV"
  - "international wire transfer"
  - "correspondent banking"
draft: false
categories:
  - "Payment Guides"
---

International bank payments can use different routes to carry customer instructions and settle funds between institutions. In a **serial payment**, the customer payment instruction passes from one institution to the next along the payment chain. In a **cover payment**, the customer instruction and the interbank funds movement take separate paths that are linked to the same underlying transfer.

In SWIFT MT message terminology, the customer instruction is commonly an **MT103**. A cover payment is commonly supported by an **MT202 COV**, an interbank transfer message containing required information about the underlying customer payment. These are bank-to-bank processing methods; customers normally do not choose or construct the messages themselves.

## Serial vs. Cover at a Glance

| Feature | Serial method | Cover method |
|---|---|---|
| Customer payment information | MT103 is passed through the institutions in the chain | MT103 is sent to the beneficiary's bank, while a related cover message carries the interbank funds |
| Interbank funds path | Moves through the institutions involved in the serial chain | Moves separately through correspondent or settlement institutions |
| Common message types | MT103 | MT103 plus MT202 COV |
| Why it may be used | Institutions pass both payment details and settlement instructions along the chain | Sending and receiving institutions may use a separate correspondent route to settle the transfer |
| What customers should know | Each institution may handle the instruction and settlement as it processes the payment | The two paths must be properly linked; status or timing of each may differ |

A payment provider chooses the route based on its banking relationships, currency, destination, operational setup, and applicable controls. A customer should not assume that a particular route is always faster, cheaper, or more reliable.

## How a Serial Payment Works

In a serial route, the customer credit transfer instruction travels from the sending institution through any intermediary institutions to the beneficiary's bank. Each institution processes the instruction and passes it onward according to its role and arrangements.

Because the payment message proceeds along the chain, the institutions handle the customer and beneficiary information as part of the payment flow. The number and identity of intermediaries depend on the route and currency; there is no fixed chain length for all international payments.

## How a Cover Payment Works

A cover payment separates the customer instruction from the interbank funds movement:

1. The sending bank sends an MT103 with customer and beneficiary payment details to the beneficiary's bank.
2. The sending bank sends an MT202 COV through its correspondent or other settlement route to cover the interbank funds.
3. The institutions involved process the customer information and cover message under applicable rules and controls.
4. The beneficiary's bank reconciles the incoming information and funds before crediting the beneficiary, subject to its procedures.

The MT202 COV is not simply another customer instruction and is not a replacement for the MT103. SWIFT market practice explains that it is an interbank transfer message and that its customer-information sequence carries information about the underlying payment for purposes such as screening.

The MT103 and cover leg can be processed at different times. A beneficiary's bank may receive the customer instruction before it has received or reconciled the cover funds. Its decision about when to credit funds depends on its controls and policies; receipt of an MT103 alone does not necessarily mean the beneficiary's account has been credited.

## What Is the Difference Between MT103 and MT202 COV?

- **MT103** is a customer credit transfer message. It contains information about the ordering customer, beneficiary, amount, and payment details.
- **MT202 COV** is an interbank transfer message used to carry the cover for an underlying customer payment. Its customer-related information supports processing and regulatory screening.
- **MT202 without COV** is a different message type used for financial institution transfers and should not be treated as interchangeable with an MT202 COV.

In ISO 20022 terminology, SWIFT's market practice guidance maps MT103 to **pacs.008** and MT202 COV to **pacs.009 COV**. A specific bank's implementation and supported message formats may vary during standards migration.

## Does One Method Arrive Faster?

Neither route guarantees a faster customer credit. Timing depends on the currencies, operating hours, settlement systems, correspondent arrangements, compliance screening, cutoffs, and the beneficiary bank's posting process. In a cover payment, a delay or mismatch between the information leg and funds leg can require reconciliation. In a serial payment, each institution must process and forward the message and funds according to its arrangements.

If a payment is delayed, ask the sending bank which route was used and what the latest confirmed event is. For a SWIFT payment, ask whether a UETR is available; it can help institutions trace a payment but does not itself prove the beneficiary has been credited. See [What Is a UETR? How SWIFT Payment Tracking Works](/posts/英文/what-is-uetr-swift-payment-reference-tracking/).

## Questions to Ask About a Delayed Transfer

1. Was the payment sent by the serial method or the cover method?
2. Has the beneficiary's bank received the customer payment instruction?
3. If cover was used, has the related interbank funds transfer reached the relevant institution?
4. Is the payment under review, awaiting information, rejected, or returned?
5. Which payment reference or UETR should the receiving bank use for an investigation?
6. Can the sending bank provide an MT103 copy or another confirmation showing the transmitted details?

Keep the transfer amount, currency, date, beneficiary details, bank reference, and UETR if available. Do not send a duplicate payment until the original status is clear. You can also review [how to distinguish correspondent and intermediary banks](/posts/英文/correspondent-bank-vs-intermediary-bank-international-payments/).

## Common Questions

### Does an MT103 prove that the beneficiary received the money?

No. It is a payment message or confirmation of payment details, but by itself it does not prove that funds were credited to the beneficiary's account. Ask the sending bank for the latest status or confirmation available.

### Does the beneficiary receive the MT202 COV?

The beneficiary's institution receives and processes the cover message through the relevant route. The end customer normally sees a bank statement or payment confirmation rather than the interbank message itself.

### Is a cover payment always used for international wires?

No. Route selection depends on the institutions, payment currency, accounts, and their arrangements. Some transfers may use a serial method; others may use cover or another route.

### Can I request a serial or cover payment?

You can ask the sending bank whether it offers a choice for the specific transfer, but routing is usually determined by the bank's operational setup and payment relationships. Do not assume a requested route can be guaranteed.

### Are cover payments less transparent?

Not inherently. A cover route has separate information and funds legs, which can make understanding the status more nuanced. The bank can explain which leg has reached which institution and what information is available to the customer.

## Summary

Serial and cover are different ways of routing customer payment information and interbank funds in cross-border banking. Serial payments pass the customer instruction along the chain. Cover payments send an MT103 customer instruction and a related MT202 COV interbank cover through separate paths. The route alone does not guarantee delivery time or final credit; ask the bank which route was used and what status is confirmed.

This article is general educational information, not financial, banking, or legal advice. Message standards, bank routing choices, and processing steps may change or differ by institution and currency. Confirm the details of a specific payment with the banks involved.

## Sources

- [SWIFT: MT 103 Message Reference Guide](https://www2.swift.com/knowledgecentre/rest/v1/publications/us1m_20230720/2.0/us1m_20230720.pdf?logDownload=true)
- [SWIFT: MT 202 COV Message Reference Guide](https://www2.swift.com/knowledgecentre/rest/v1/publications/us2m_20230720/1.0/us2m_20230720.pdf?logDownload=true)
- [SWIFT Payments Market Practice Group: Cover Payments Market Practice Guideline, April 2026](https://www.swift.com/sites/default/files/files/pmpg-cover-payments-market-practice-guidance-v4.1.1.pdf)
- [SWIFT: Customer Payments Using the MT 103 with the Cover Method](https://www.swift.com/swift-training-catalogue/customer-payments-using-mt-103-cover-method)
- [SWIFT: Customer Payments Using the MT 103 with the Serial Method](https://www.swift.com/swift-training-catalogue/customer-payments-using-mt-103-serial-method)
