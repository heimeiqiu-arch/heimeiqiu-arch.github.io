---
title: "OUR vs. SHA vs. BEN: Who Pays International Wire Fees?"
date: 2026-12-05
slug: "our-vs-sha-vs-ben-international-wire-fees"
url: "/posts/英文/our-vs-sha-vs-ben-international-wire-fees/"
description: "Understand OUR, SHA, and BEN charge options for international wires, how they affect the amount received, and what to confirm with your bank."
tags:
  - "OUR SHA BEN charges"
  - "international wire transfer fees"
  - "SWIFT MT103 charges"
  - "cross-border payment costs"
  - "correspondent bank fees"
draft: false
categories:
  - "Payment Guides"
---

When sending an international bank transfer, the payment form may ask who should pay transaction charges. In SWIFT customer payment messages, common charge codes include **OUR**, **SHA**, and **BEN**. The choice allocates charges under the payment instructions; it does not guarantee that every bank on every route will debit fees in the same way or that the recipient will receive a particular net amount.

Ask the sending bank how its selected option works for the specific currency, destination, and route. Also distinguish bank charges from exchange-rate conversion: choosing a charge code does not by itself fix the exchange rate.

## OUR, SHA, and BEN at a Glance

| Code | General allocation in SWIFT customer payment instructions | What the sender should expect |
|---|---|---|
| OUR | Charges are assigned to the ordering customer under the applicable message rules | The sender may be debited the transfer amount plus charges. Confirm whether the quote covers all charges on the route. |
| SHA | The ordering customer bears charges of its account-servicing institution; other transaction charges are borne by the beneficiary under the message definition | The recipient's net credit may be lower than the instructed amount. |
| BEN | Transaction charges are assigned to the beneficiary | Charges may reduce the amount sent and the amount ultimately credited. |

These are message-level definitions. The exact fee collection and settlement depend on the banks, payment route, currency conversion, and applicable local requirements. Your bank may show its own product-specific explanation at checkout.

## What Does OUR Mean?

Under the SWIFT message definition, OUR assigns transaction charges to the ordering customer. In practice, the sender's bank may collect its own fee and any other charges it can quote or collect for the route. The payer should ask whether the quoted amount includes intermediary and receiving-bank charges or only the charges known at initiation.

Do not assume “OUR” means the sender can know every possible deduction in advance. A transfer can involve several institutions, and charge handling can depend on arrangements among those institutions. If a precise beneficiary amount matters, ask the bank whether it offers an amount-guaranteed service and what conditions or extra costs apply.

## What Does SHA Mean?

SHA means shared charges. In SWIFT's customer payment definition, charges other than those of the financial institution servicing the ordering customer's account are borne by the beneficiary customer. The sender generally pays the fee charged by their own account-servicing institution, while other charges may be deducted from the transfer amount or charged to the recipient.

For example, if an invoice is for EUR 1,000, the sender may instruct EUR 1,000 and choose SHA, but charges collected by other banks may reduce what reaches the beneficiary. This is an illustration only; it does not predict a particular bank's fee or route.

## What Does BEN Mean?

BEN assigns transaction charges to the beneficiary under the payment message definition. The amount credited can be lower because charges may be deducted along the route, including by the receiving institution. Some payment forms may show a smaller net amount in the payment details before the transfer is sent.

If the recipient must receive a minimum amount, confirm the expected deductions with the sending institution and agree who will cover any shortfall. Do not rely on the BEN label alone to calculate the final credit.

## How the Choice Can Affect the Amount Received

The sender's instructed amount, interbank settlement amount, and beneficiary's final credit are not always identical. SWIFT's MT 103 guidance describes how the message amount and charge fields interact for different charging options. Separate conversion from charges when reconciling a transfer:

- **Transfer charges** may be collected by the sender's bank, intermediary institutions, or the beneficiary's bank.
- **Currency conversion** may change the amount according to the rate and conversion terms applied by a provider.
- **Account posting** may show a net credit after charges or conversion, depending on the receiving bank's process.

The payment receipt, bank statement, and MT 103 or equivalent confirmation can contain different views of these amounts. For a general explanation of the message and key fields, see [MT103 fields used in an international wire](/posts/中文5/mt103-fields-50-56-57-59-international-wire-guide/). When tracking a cross-border payment, a UETR may also help institutions locate its status; see [What Is a UETR? How SWIFT Payment Tracking Works](/posts/英文/what-is-uetr-swift-payment-reference-tracking/).

## How to Choose a Charge Option

Before sending, ask the bank these questions:

1. **What does each option mean for this payment route and currency?** Confirm whether the interface's explanation follows the message definition and local rules.
2. **Which charges are included in the quote?** Ask about the sending bank, intermediary or correspondent institutions, and the beneficiary bank.
3. **Could the recipient receive less than the instructed amount?** If so, ask for the likely deductions and whether they can be estimated.
4. **How is currency conversion priced?** Ask which rate is used, when it is applied, and whether a separate conversion fee or margin applies.
5. **Can the recipient's required amount be guaranteed?** If the bank offers such a service, request its conditions, price, and exclusions in writing.
6. **What reference should both parties keep?** Save the payment confirmation, charge option, amount, currency, reference, and any UETR supplied.

If you are paying an invoice, clarify the charge arrangement with the recipient before remitting funds. The invoice may specify that a beneficiary must receive the full invoice amount, but the receiving amount still depends on the banks' available service and the agreed instruction.

## Common Questions

### Does OUR always mean the recipient receives the full amount?

Not necessarily. OUR assigns charges to the ordering customer under the message rules, but actual collection can depend on the route, banks, currency, and service terms. Ask the sending bank exactly which fees its quote covers.

### With SHA, does the recipient pay every fee?

SHA generally assigns charges of the ordering customer's account-servicing institution to the sender and other transaction charges to the beneficiary. The specific charges and collection method can vary. Check the provider's explanation and applicable rules.

### Is BEN always the cheapest option for the sender?

It may assign more transaction charges to the beneficiary, but the total cost still depends on bank fees, exchange rates, and route. Compare the complete terms rather than only the sender-side debit.

### Do OUR, SHA, or BEN determine the exchange rate?

No. They concern transaction charges. Currency conversion is a separate part of the payment and may affect the amount received.

### Where can I find the charge code on an MT 103?

The charge option is commonly carried in field 71A, “Details of Charges,” in an MT 103. A customer receipt may display a plain-language label instead. Ask the bank if the confirmation does not identify the option.

## Summary

OUR, SHA, and BEN describe who bears international payment charges in SWIFT customer payment instructions. They can affect both the sender's debit and the amount the beneficiary receives, but they do not alone guarantee a net amount or set the exchange rate. Confirm the route-specific fee treatment, currency conversion, and recipient amount with the bank before sending.

This article is general educational information, not financial, banking, or legal advice. Payment message rules, local requirements, bank fees, and available charge options may vary. Confirm current terms with the sending and receiving institutions.

## Sources

- [SWIFT: MT 103 Message Reference Guide, Field 71A and Charge Options](https://www2.swift.com/knowledgecentre/rest/v1/publications/us1m_20210723/2.0/us1m_20210723.pdf?logDownload=true)
- [SWIFT: MT 102 Message Reference Guide, Field 71A and Details of Charges](https://www2.swift.com/knowledgecentre/rest/v1/publications/us1m_20220722/2.0/us1m_20220722.pdf?logDownload=true)
- [SWIFT: Market Practice Guidelines for International Payment Charges](https://www.swift.com/myswift/services/training/swift-training-catalogue/market-practice-guidelines-settlement-international-payment-charges-mt-103)
- [SWIFT: Universal Confirmations](https://www.swift.com/payments/universal-confirmations)
