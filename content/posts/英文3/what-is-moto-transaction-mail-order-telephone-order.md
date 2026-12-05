---
title: "What Is a MOTO Transaction in Card Payments?"
date: 2026-12-06
slug: "what-is-moto-transaction-mail-order-telephone-order"
url: "/posts/英文/what-is-moto-transaction-mail-order-telephone-order/"
description: "Learn what mail order and telephone order (MOTO) card payments are, how they differ from e-commerce, and what merchants should verify."
tags:
  - "MOTO transaction"
  - "mail order telephone order"
  - "card-not-present payment"
  - "telephone card payment"
  - "e-commerce payment"
draft: false
categories:
  - "Payment Guides"
---

**MOTO** means **Mail Order/Telephone Order**. It describes a card payment in which a customer orders goods or services by mail, telephone, or another remote communication method, without the card and cardholder being present at the merchant's location.

A MOTO payment is a type of card-not-present transaction. It is different from an in-person chip or contactless payment and is not identical to an online checkout. Merchants should use the transaction type and data fields specified by their acquirer or payment processor; the label does not determine whether a transaction will be approved or who is responsible in a dispute.

## How a MOTO Payment Works

A typical flow is:

1. The customer places an order by phone, mail, or another remote channel.
2. The merchant collects the payment details and order information using its approved process.
3. The merchant sends an authorization request through its acquirer or processor, identifying the transaction according to applicable rules.
4. The issuer evaluates the request and returns an authorization response.
5. The merchant fulfills the order and submits the transaction for clearing under its provider's process.

The physical card is not read at the merchant's point of sale. This means the transaction is processed in a card-absent environment. Visa's rules glossary describes card-absent environments as including mail order, telephone order, and internet merchants or sales environments.

## MOTO vs. E-Commerce vs. Card-Present

| Transaction type | Customer interaction | Card at merchant location? |
|---|---|---|
| MOTO | Order is placed by telephone, mail, or another remote communication method | No |
| E-commerce | Customer enters or uses payment credentials in an online checkout or app | No |
| Card-present | Customer pays at a physical or attended/unattended terminal with the card or device present, according to the applicable acceptance method | Yes or an accepted payment device is presented |

These categories describe how a transaction is initiated or accepted. They do not by themselves determine the authorization outcome. The network, acquirer, issuer, merchant setup, and applicable transaction indicators all matter. For a broader overview, see [what card-not-present payments mean](/posts/英文/card-present-vs-card-not-present-transactions/).

## MOTO Is Not the Same as a Subscription

A recurring payment describes a schedule or commercial arrangement, such as a subscription billed monthly. MOTO describes a remote order or acceptance channel. These concepts are related in some payment systems but are not interchangeable.

For example, a customer may place a one-time order over the phone. A separate subscription may be set up online and later charged as a merchant-initiated transaction using stored credentials. The correct transaction indicators and authorization records depend on the network rules, processor setup, and the customer's agreement.

Do not label a recurring card-on-file payment as MOTO solely because the customer is not present when each later charge occurs. Ask the processor which classification and indicators apply to the original transaction and subsequent payments.

## What Merchants Should Check

Before accepting MOTO orders, a merchant should understand its acquirer's requirements and maintain clear records:

- **Customer authorization:** Record what the customer ordered, the amount or pricing basis, and the customer's agreement to pay.
- **Order and fulfillment details:** Keep the order date, goods or services, delivery information, and communications.
- **Transaction classification:** Use the MOTO indicators and card-entry data required by the acquirer and applicable network rules.
- **Customer verification:** Follow the provider's guidance for checking suspicious or inconsistent orders. Do not ask for passwords, one-time passcodes, or unnecessary sensitive information.
- **Data security:** Use approved payment collection tools and avoid storing sensitive authentication data outside permitted processes.
- **Customer receipt and support:** Provide a clear receipt, order reference, and contact method so the customer can identify the charge.

Never record full payment card data in an unsecured email, ordinary chat, or paper process without controls approved for your business. Confirm payment data-handling requirements with your acquirer or qualified security adviser.

## Authorization, Fraud, and Disputes

MOTO is card-not-present, so the merchant cannot inspect a physical card or chip at the time of the order. Issuers and networks may evaluate the transaction with other information, and a successful authorization is not a guarantee that a charge will never be disputed.

Merchants should keep evidence that connects the order, customer, authorization, and fulfillment. If a cardholder later disputes a transaction, the evidence requested and the response process depend on the reason, card network, acquirer, and applicable rules. Do not treat an authorization code as proof of identity or completed fulfillment.

## Common Questions

### Is a MOTO transaction online?

Not necessarily. MOTO covers orders made by mail or telephone and certain other remote communication methods. E-commerce is an online checkout or app transaction. Both are generally card-not-present, but they can use different transaction indicators.

### Can a customer dispute a MOTO card payment?

A customer may contact their issuer about a transaction under the issuer's and network's procedures. Whether a dispute is valid and what evidence is required depend on the facts and applicable rules.

### Is a MOTO transaction less secure than an online payment?

The channels have different verification options and risks. A phone order does not include the same online authentication steps as a browser checkout, and a website transaction may use different security controls. Merchants should follow their provider's controls for the specific channel.

### Can a virtual card be used for a MOTO transaction?

Acceptance depends on the card program, issuer, merchant, processor, and how the transaction is submitted. A card intended only for online purchases may not support every telephone or mail order flow. Check the card terms and provider before relying on it.

### Does MOTO mean the payment is recurring?

No. MOTO describes the remote order channel, not the billing frequency. A MOTO order can be one-time; a recurring payment can be set up through other channels.

## Summary

MOTO means Mail Order/Telephone Order and describes a card payment made through a remote order channel without the card and cardholder present at the merchant location. It is a type of card-not-present transaction, distinct from an online checkout and from a recurring-payment arrangement. Merchants should use the right transaction indicators and follow the acquirer's security and recordkeeping requirements.

This article is general educational information, not financial, legal, or payment-network advice. Card acceptance rules and transaction indicators vary by network, acquirer, processor, country, and merchant setup. Confirm the applicable requirements with your payment provider.

## Sources

- [Visa Core Rules and Product and Service Rules: Mail/Phone Order Glossary](https://usa.visa.com/content/dam/VCOM/download/about-visa/visa-rules-public.pdf)
- [Visa: Dispute Management Guidelines, Card-Absent Definition](https://by.visa.com/content/dam/VCOM/global/support-legal/documents/merchants-dispute-management-guidelines.pdf)
- [Visa Developer: Transaction Controls and MOTO/E-commerce Categories](https://developer.visa.com/docs/vctc)
- [Visa Developer: MOTO ECI Indicator Codes](https://developer.visa.com/api-reference/request-response-codes)
