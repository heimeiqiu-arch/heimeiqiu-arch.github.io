---
title: "Nostro vs. Vostro Accounts: Correspondent Banking"
date: 2026-12-05
slug: "nostro-vs-vostro-account-correspondent-banking"
url: "/posts/英文/nostro-vs-vostro-account-correspondent-banking/"
description: "Understand nostro and vostro accounts, why the same bank balance has two names, and how correspondent accounts support cross-border settlement."
tags:
  - "nostro vs vostro"
  - "nostro account"
  - "vostro account"
  - "correspondent banking"
  - "cross-border settlement"
draft: false
categories:
  - "Payment Guides"
---

**Nostro** and **vostro** describe the same correspondent account from two banks' perspectives. A respondent bank calls its balance held at another bank “our account with you” (nostro). The bank maintaining that account calls it “your account with us” (vostro).

These are interbank accounts, not a consumer's personal account and not a type of payment message. They help banks hold balances and settle payment obligations in a currency or market where they use a correspondent relationship.

## Nostro vs. Vostro at a Glance

| Term | Point of view | Plain-language meaning |
|---|---|---|
| Nostro | The bank that owns or uses the balance held at another institution | “Our account with you” |
| Vostro | The bank that maintains the account for another institution | “Your account with us” |
| Correspondent account | The underlying account relationship between the banks | An account used to provide services or settle obligations between institutions |

The same account can be called nostro by one bank and vostro by the other. The labels are not two separate accounts by default; they describe ownership and account-keeping perspectives.

## What Is a Nostro Account?

A nostro account is an account a bank holds at another bank, often in a currency needed for payments in that market. For example, a bank may maintain a U.S. dollar balance at a correspondent bank so it can make or receive payments in dollars.

From the respondent bank's perspective, the balance is an asset: it is money held with the correspondent. The respondent's treasury or operations team monitors the balance and related entries to ensure sufficient liquidity for payment activity.

The term itself does not specify how a particular customer payment is funded, when a beneficiary is credited, or which party pays a transaction fee. Those details depend on the bank arrangements and payment route.

## What Is a Vostro Account?

A vostro account is that same account viewed by the bank that holds it for the respondent. The correspondent bank records the balance as a liability owed to the respondent bank.

If Bank A holds an account for Bank B, Bank B refers to it as its nostro account at Bank A. Bank A refers to the account as Bank B's vostro account with Bank A. The account may be used to support payment services, foreign exchange settlement, or other interbank activity agreed between the institutions.

## Simple Example of a Cross-Border Payment

Suppose a bank in Country A needs to send a payment in a currency used in Country B:

1. The payer instructs their bank to make a cross-border payment.
2. The payer's bank sends a payment instruction through its chosen route.
3. Its correspondent may debit the bank's nostro balance held on the correspondent's books.
4. The correspondent may credit another bank or intermediary according to the payment route.
5. The beneficiary's bank receives the instruction and handles the recipient's account under its own process.

The payment instruction and account entries are related but distinct steps. A message stating that one bank has sent an instruction does not, on its own, confirm that the beneficiary's account has been credited. For more on the banks' routing roles, see [Correspondent Bank vs. Intermediary Bank: What’s the Difference?](/posts/英文/correspondent-bank-vs-intermediary-bank-international-payments/).

## Why Banks Use Correspondent Accounts

A bank may not have a branch, clearing membership, or direct account relationship in every country or currency where its customers need to pay. A correspondent account gives it access to services through another bank that operates in that market.

Correspondent accounts can support:

- Holding balances in a foreign currency.
- Sending or receiving payment instructions.
- Settling payment obligations between participating banks.
- Providing access to local payment or banking services.
- Managing liquidity needed for payment and foreign-exchange activity.

A payment chain may involve multiple correspondent relationships. Which banks participate depends on the sending and receiving institutions, currency, route, and agreements. See [What Is a UETR? How SWIFT Payment Tracking Works](/posts/英文/what-is-uetr-swift-payment-reference-tracking/) for information about the reference banks may use to identify related SWIFT payment messages.

## Reconciliation and Liquidity

Banks reconcile nostro balances against statements and transaction records supplied by their correspondent banks. A payment instruction, a debit or credit on the correspondent statement, and the beneficiary's account posting can occur at different stages.

A bank's operations team may compare:

- The payment instruction and bank reference.
- The corresponding debit or credit on the nostro statement.
- The currency and value date.
- Fees or adjustments applied under the correspondent agreement.
- Confirmation from the next institution or beneficiary bank.

For institutions, accurate reconciliation helps detect missing or delayed entries and manage available balances. For customers, it explains why a bank may be investigating a payment even after the sending bank has instructed a correspondent.

## What Nostro/Vostro Accounts Do Not Mean

The terms do not, by themselves, tell a customer:

- Which intermediary bank handled a particular transfer.
- Whether a specific payment has reached the beneficiary.
- Whether a bank guarantee or segregated customer account exists.
- Which fees will be deducted or the final amount received.
- Whether the account is used only for one customer or one payment.

Ask the sending bank for the relevant payment status and reference rather than trying to infer a transfer's outcome from the terms “nostro” or “vostro.”

## Common Questions

### Are nostro and vostro accounts different accounts?

Not necessarily. The terms can refer to the same correspondent account from the respondent bank's and correspondent bank's perspectives.

### Is a nostro account always in a foreign currency?

It is often used to hold funds in a currency or market where the bank relies on a correspondent relationship. The exact currency and account purpose depend on the banks' agreement.

### Is a nostro account the same as an intermediary bank?

No. A nostro account is an account relationship between banks. An intermediary bank is a routing role within a particular payment chain. A bank may be a correspondent and also act as an intermediary.

### Does a customer have a nostro or vostro account?

Usually those terms describe accounts between financial institutions, not a consumer's retail bank account. A customer's own account is separately maintained by their bank.

### Does a debit on a nostro statement mean the beneficiary has received the money?

Not by itself. It records an entry in the correspondent account. The payment may still need to pass through another institution or be posted by the beneficiary's bank.

### Can several banks use correspondent accounts in one transfer?

Yes. Depending on account relationships and payment route, multiple correspondent banks may participate. The sending bank can explain which information is available for a specific transfer.

## Summary

Nostro means “our account with you” from the respondent bank's perspective; vostro means “your account with us” from the correspondent bank's perspective. They describe the same correspondent account relationship from opposite sides. Banks use these accounts to hold balances and settle obligations across currencies and markets, but the terms do not prove a customer payment's final status.

This article is general educational information, not banking, financial, or legal advice. Account structures and settlement arrangements depend on the banks' agreements and the payment route.

## Sources

- [European Central Bank: Reporting in the Case of Nostro/Vostro Accounts](https://www.ecb.europa.eu/pub/pdf/other/ecb.eleventhsurveycorrespondentbankingeuro202011~c280262151.en.pdf)
- [European Central Bank: Correspondent Banking Survey](https://www.ecb.europa.eu/pub/pdf/other/ecb.eleventhsurveycorrespondentbankingeuro202011~c280262151.en.pdf)
- [Bank for International Settlements: Foreign Exchange Risks](https://www.bis.org/committees/bcbs/basel-consolidated-guidelines/module/rma/20)
- [Bank for International Settlements: Correspondent Banking and Cross-Border Payments](https://www.bis.org/committees/cpmi/payment)
