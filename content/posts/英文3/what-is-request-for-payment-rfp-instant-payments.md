---
title: "What Is a Request for Payment (RFP) in Instant Payments?"
date: 2026-12-06
slug: "what-is-request-for-payment-rfp-instant-payments"
url: "/posts/英文/what-is-request-for-payment-rfp-instant-payments/"
description: "Learn how a Request for Payment works on instant payment networks, why it is not an automatic debit, and what to check before approving one."
tags:
  - "Request for Payment"
  - "RFP instant payments"
  - "FedNow RFP"
  - "RTP Request for Payment"
  - "instant payment request"
draft: false
categories:
  - "Payment Guides"
---

A **Request for Payment (RFP)** is a message that asks a customer to send a payment. It is not itself a transfer of funds and does not automatically debit an account. The recipient of the request must review it and, if they choose to pay, initiate or authorize a separate payment through their financial institution.

The RTP Network and the FedNow Service support request-for-payment capabilities for participating institutions, but availability and customer experience depend on the bank or payment provider. A request is not proof that an invoice is valid or that the requester is who they claim to be.

## How a Request for Payment Works

A typical flow looks like this:

1. A business or individual sends a payment request through a participating provider.
2. The recipient's financial institution delivers the request through an available customer channel.
3. The recipient reviews the amount, requester, due date, and any invoice or payment details.
4. If the recipient chooses to pay, they authorize a separate credit transfer.
5. The payment network processes that separate transfer under its rules, and the provider shows its status.

The request and the payment are distinct messages. A person can receive a request without paying it. Depending on the bank's service, the recipient may be able to pay, decline, ignore, or manage notifications. Available controls differ by provider.

## RFP vs. Automatic Debit

| Feature | Request for Payment | Direct debit or preauthorized debit |
|---|---|---|
| How it starts | A requester sends a message asking for payment | A payee initiates a debit based on a mandate or authorization |
| Does the message itself move money? | No | The debit instruction initiates the payment process |
| Recipient action | The recipient reviews and authorizes a payment if they choose | A valid authorization or mandate governs the debit process |
| Best known use | Invoices, bills, or payment reminders through supported bank channels | Recurring bills or collections under the applicable scheme rules |

Do not treat an RFP as an automatic payment authorization or assume that it has collected an amount from your account. Check the payment screen and bank terms for the action required.

## Where FedNow and RTP Fit

The Federal Reserve lists request-for-payment capability as an optional FedNow feature for participating institutions. The service is offered to banks and credit unions; it is not a standalone consumer app. A bank decides whether and how to expose the capability to its customers.

The Clearing House's RTP Operating Rules define an RFP as a payment-related message submitted to request an RTP payment from a customer of a receiving participant. The RTP Network also supports other payment-related messages, such as remittance advice. Institutions determine what channels and options they make available. For a comparison of the two U.S. instant payment networks, see [FedNow vs. RTP: How U.S. Instant Payment Networks Differ](/posts/英文/fednow-vs-rtp-us-instant-payment-networks/).

An RFP received through one provider does not mean every bank supports the same format or workflow. Ask your institution whether it supports incoming requests, how it verifies the sender, and how to report a suspicious request.

## How to Review a Request Safely

Before authorizing any payment in response to a request:

- Confirm that you recognize the requester and expected the bill or invoice.
- Compare the amount, due date, and invoice number with your own records.
- Check the displayed recipient and account information before confirming.
- For a supplier or account change, independently verify the new details through a contact method already on file.
- Be cautious of urgent threats, secrecy demands, unexpected refunds, or requests to send money to a different person.
- If the request is unexpected, contact the requester through a trusted channel before paying.

A payment request message can be used in a legitimate billing flow, but its presence does not validate the underlying claim. The same care used for an invoice or payment link still applies.

## RFP vs. Payment Request Link or Invoice

An RFP is a payment-related message transmitted through a supported payment service. An invoice is a document or record requesting payment and describing the underlying goods or services. A payment link is a web or app experience that may lead a user to pay through a card, bank transfer, or another method.

They can be used together, but they are not the same thing. An invoice can exist without an RFP, and an RFP message does not necessarily contain all supporting documentation. Keep the invoice or contract and verify that the amount and recipient match before authorizing payment.

## Common Questions

### Does an RFP take money from my account automatically?

No. An RFP asks you to pay. The payment itself requires a separate payment instruction or authorization through your financial institution.

### Do I have to pay an RFP?

The message itself does not establish whether you legally owe the amount. Review the underlying agreement, invoice, or bill and contact the requester if the amount is wrong or unexpected.

### Can I reject or ignore an RFP?

The choices shown depend on your bank or payment provider. Check its instructions for declining, blocking, or reporting requests. Ignoring a notification may not cancel an underlying invoice or obligation.

### Is an RFP the same as a direct debit mandate?

No. A direct debit generally relies on an authorization or mandate that permits a payee to initiate debits under applicable rules. An RFP is a message asking the recipient to make a payment.

### Does a request mean the payment is already sent?

No. The request is not the payment. If you authorize a payment, check the separate transaction confirmation and status in your bank's channel.

## Summary

A Request for Payment is a message asking someone to send money through a supported payment service. It does not by itself move funds or authorize an automatic debit. Verify the requester and invoice details, and review the payment confirmation separately if you choose to pay.

This article is general educational information, not financial, banking, or legal advice. RFP availability, customer options, and payment rules depend on the network, financial institution, account, and jurisdiction. Verify the details through your bank's official channel.

## Sources

- [Federal Reserve: FedNow Service Additional Questions and Answers](https://www.federalreserve.gov/paymentsystems/fednow-additional-questions-and-answers.htm)
- [The Clearing House: RTP Network for Financial Institutions](https://www.theclearinghouse.org/payment-systems/rtp/institution)
- [The Clearing House: RTP Operating Rules](https://www.theclearinghouse.org/-/media/New/TCH/Documents/Payment-Systems/RTP_Operating_Rules_June-16-2025.pdf)
- [The Clearing House: RTP Technical Documentation](https://www.theclearinghouse.org/payment-systems/rtp/technical-documentation)
