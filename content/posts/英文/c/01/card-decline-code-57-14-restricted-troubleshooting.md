---
title: "Card Decline Code 57, Code 14, and Card Restricted: Causes and Fixes"
slug: "card-decline-code-57-14-restricted-troubleshooting"
url: "/posts/英文/card-decline-code-57-14-restricted-troubleshooting/"
date: 2026-12-24
draft: false
categories:
  - "Virtual Cards"
  - "Payments"
tags:
  - "decline-code-57"
  - "decline-code-14"
  - "card-restricted"
  - "iso-8583"
  - "virtual-cards"
  - "payment-troubleshooting"
description: "Troubleshoot ISO 8583 decline code 57, code 14, and Card Restricted errors by mapping MCC blocks, Luhn/BIN mismatches, cross-border flags, and card locks."
---
When a card payment fails with Code 57, Code 14, or "Card Restricted," match the error to the layer that rejected it before retrying. Use Code 14 to investigate the card number itself (digits, Luhn check, BIN routing, or closed virtual card status), Code 57 to check transaction-level permission rules (merchant category, channel, or cross-border flags), and "Card Restricted" (commonly ISO 8583 Code 62) to check card-level state and locks (unactivated, frozen, merchant-locked, or region-bound cards). Retrying an identical request without fixing that underlying layer rarely clears the decline and often triggers fraud velocity controls.

## How ISO 8583 Response Codes Reach Your Checkout

During a standard card authorization, the acquirer or payment processor transmits an ISO 8583 authorization request (`0100`) containing transaction attributes to the card network and onward to the issuing bank or virtual-card processor. The issuer evaluates the message and returns an authorization response (`0110`) with a two-digit response code in Field 39 (in the widely deployed ISO 8583:1987 convention). Payment gateways map those Field 39 values to human-readable decline labels for checkout pages and API logs.

Several other ISO 8583 fields explain why an issuer chose a particular Field 39 code:

- Field 2 carries the Primary Account Number (PAN), which feeds BIN/IIN routing and Luhn validation.
- Field 18 carries the Merchant Category Code (MCC), identifying the merchant's line of business.
- Field 19 carries the acquiring institution country code, which feeds domestic versus cross-border rules.
- Field 22 carries the Point of Service (POS) entry mode, distinguishing manual online entry, stored credentials, chip reads, and contactless taps.

Two complications trip up troubleshooting teams. First, newer ISO 8583 revisions (1993 and 2003) use three-digit action codes internally, and issuers map their own internal decline reasons onto the network's standard two-digit codes. Second, many checkout forms collapse several distinct issuer codes, such as `57`, `62`, and `63`, into a single generic label like "Card Restricted" or "Your card cannot be used for this purchase."

## Code 57, Code 14, and Card Restricted Compared

The table below maps the three errors to their standard ISO 8583:1987 Field 39 meanings, primary triggers, and immediate diagnostic starting points.

| Error / Display Label | Standard ISO 8583 Code | Primary Rejection Layer | Common Root Causes | Relevant Message Fields | First Troubleshooting Check |
| --- | --- | --- | --- | --- | --- |
| Transaction Not Permitted to Cardholder | `57` | Transaction policy and product rules | Blocked MCC, disallowed channel, cross-border flag, recurring charge on restricted card, quasi-cash rule | Field 18 (MCC), Field 19 (country), Field 22 (entry mode) | Confirm merchant category, billing country, and card usage rules |
| Invalid Card Number | `14` | PAN syntax, routing, or lifecycle | Mistyped digit failing Luhn check, wrong BIN or card length, unsupported network, closed single-use virtual PAN, test PAN in live mode | Field 2 (PAN), BIN/IIN routing table | Re-enter PAN cleanly, verify network support, confirm card is still open |
| Card Restricted | `62` (often also surfaces `57` or `63`) | Card status, scope lock, or compliance hold | Unactivated card, temporary freeze, merchant-locked virtual card billed by a new MID, domestic-only scope, risk hold | Field 2 (PAN), Field 19 (country), Field 42 (card acceptor ID) | Check card activation, freeze toggle, merchant lock, and regional controls |

## Breaking Down Code 57: Transaction Not Permitted

Code 57 tells you the card number is syntactically valid and recognized by the issuer, yet the cardholder is not allowed to run that specific type of transaction. Balance is usually unrelated to this decline; an account can hold plenty of funds and still return `57` if a rule blocks the payment context.

The most frequent causes fall into five buckets:

- Merchant Category Code (MCC) blocks occur when the issuer's product rules or user-configured card controls reject the four-digit code in Field 18. Common restricted categories include gambling, adult services, wire transfers, cryptocurrency exchanges, money orders, and cash-like quasi-cash transactions. Corporate and software-focused virtual cards also frequently block travel, retail, or advertising MCCs outside their approved budget policy.
- Cross-border and regional flags fire when Field 19 (or merchant country metadata) indicates a foreign acquirer on a card restricted to domestic transactions, or when the transaction originates in a country flagged by issuer compliance rules. Multi-currency checkouts can also fail if foreign-currency authorization is disabled on the card; reviewing [how currency conversion works with virtual cards](/posts/英文/how-currency-conversion-works-with-virtual-cards/) helps separate a currency-policy block from an actual exchange-rate issue.
- Channel and entry-mode mismatches happen when a card enabled only for card-not-present (online) payments hits a physical terminal, or when a physical card has online/e-commerce transactions toggled off. Field 22 tells the issuer which entry mode the merchant used.
- Recurring and credential-on-file rules block merchants trying to bill a stored card using Merchant-Initiated Transaction (MIT) flags if the issuing program disallows recurring billing or limits the card to single authorizations.
- Prepaid and virtual product restrictions stop certain merchants from accepting non-reloadable prepaid BINs or cards that do not support pre-authorization holds, such as hotels, car rentals, and fuel pumps that send zero-amount or estimated-amount checks.

A closely related code, `58` (Transaction Not Permitted to Terminal), looks nearly identical to buyers because checkout screens often print the same message. Code `58` points to the merchant's own acquiring setup lacking permission for that card type, currency, or transaction method, whereas `57` comes from the cardholder's issuer. When troubleshooting as a developer or merchant, inspect the raw Field 39 value in gateway logs to separate `57` from `58` and from generic `05` (Do Not Honor).

## Breaking Down Code 14: Invalid Card Number

Code 14 means the authorization path could not resolve a valid, active card number from the PAN submitted in Field 2. That failure can happen at the payment gateway, inside the card network's BIN routing layer, or at the issuer host itself.

Before assuming the bank blocked your purchase, check these technical failure modes:

- Luhn (mod 10) check digit errors happen when a digit is mistyped, transposed, or dropped during manual entry. Most modern checkout forms run a local Luhn check before sending a request, but raw API integrations, back-office virtual terminals, and copy-paste actions containing trailing whitespace or hidden formatting characters can slip past client-side validation and trigger `14` upstream.
- BIN/IIN and length mismatches arise when the processor does not recognize the leading digits (typically the first six to eight digits) as an allocated range, or when the total PAN length does not match the selected card scheme. This also surfaces when an integration sends a newly issued virtual BIN to a gateway whose local BIN table is out of date, or when the card network itself is unsupported at that merchant.
- Closed, replaced, or deleted virtual cards return `14` on some issuer hosts. Even though ISO 8583 defines separate codes for expired cards (`54`) and closed accounts (`46`), certain virtual-card processors retire the PAN record immediately once a single-use card completes its charge or gets deleted. Subsequent repeat charges, delayed captures, or verification checks then bounce back as `14`. Comparing [one-time virtual cards versus reusable virtual cards](/posts/英文/one-time-vs-reusable-virtual-cards/) helps prevent this failure on subscriptions, trials, and split shipments.
- Environment mismatches send test or sandbox PANs into a live production endpoint (or live PANs into a sandbox endpoint). The receiving acquirer cannot route the number to a valid live issuer and emits `14`.
- Corrupted or detokenized network tokens occur when a stored card-on-file token fails to resolve cleanly to the underlying PAN during recurring billing or migration between payment processors.

## Breaking Down "Card Restricted" and Code 62

When an issuer returns ISO 8583 Code `62` (Restricted Card), the block applies to the card's current state or scope rather than the general category of one isolated purchase. Payment gateways also reuse the friendly label "Card Restricted" when translating `57`, `63` (Security Violation), or issuer-defined card-control rules, so verifying the exact underlying code in your issuer dashboard or gateway log saves time.

Common triggers behind Code `62` and "Card Restricted" messages include:

- Unactivated or temporarily frozen cards reject authorization attempts until the cardholder completes activation or lifts the pause in the card dashboard.
- Merchant-locked virtual cards store the Card Acceptor ID or Merchant ID (MID) of the first merchant that authorizes them. If that business bills through a subsidiary, uses a separate payment processor for renewals, or runs fulfillment under a different MID, the issuer treats the new identifier as a different merchant and returns `62`.
- Geographic or corridor locks limit where the card may transact. A card issued for domestic use returns `62` when presented to an offshore acquirer, even if the merchant's website displays local pricing and language.
- Account-level compliance or risk holds freeze authorization privileges after unusual login activity, mismatched identity verification, high dispute ratios, or sanction-list screening hits.
- Program-level spend controls sometimes map to `62` or `57` instead of `51` (Insufficient Funds) or `61` (Exceeds Withdrawal Amount Limit). If you set strict caps or single-transaction ceilings, check [virtual card payment limits](/posts/英文/virtual-card-payment-limits-transaction-daily-monthly/) alongside the raw decline log to confirm a configured cap did not return a generic restriction error.

## Step-by-Step Troubleshooting Workflow

Work through the failure systematically from syntax to card state to transaction policy. Use the diagnostic table below to isolate what confirmed the error before deciding on the next action.

| Observed Error | Check First | Confirmation Signal | Safe Next Step |
| --- | --- | --- | --- |
| Code `14` on a new checkout | PAN digits, length, whitespace, and selected card brand | Luhn validation fails or gateway logs show unsupported BIN/length | Re-type digits manually without spaces, verify card scheme, or use another BIN |
| Code `14` on a renewal or split order | Virtual card lifecycle status in issuer portal | Card is single-use, expired, deleted, or previously rotated | Issue a reusable virtual card and update the stored payment method |
| Code `57` on a first-time purchase | Merchant category, online toggle, and international setting | Transaction log shows MCC block, CNP block, or foreign acquirer country | Enable the needed channel/region if permitted, or pay with a card product that allows that MCC |
| Code `57` on a merchant API | Raw Field 39 code (`57` vs `58`) and POS entry mode | Terminal lacks support for card type or MIT/recurring flag | Adjust acquiring configuration or submit the correct transaction indicator |
| "Card Restricted" or Code `62` | Activation, freeze toggle, merchant lock, and compliance alerts | Card is paused, locked to another MID, or flagged for review | Unfreeze or remove the restriction through the issuer, verify merchant identity, or request a new card |

Follow these steps in order so you avoid repeating identical failed authorizations:

1. Read the raw authorization response from your issuer notification or payment-gateway log instead of relying on the checkout banner. Confirm whether the underlying ISO 8583 Field 39 value is `14`, `57`, `58`, `62`, or another code like `05` or `61`.
2. Verify the card string and lifecycle if the response is `14`. Type the PAN manually to strip hidden characters, run a standard Luhn check in your test harness if you manage an integration, confirm the BIN range is supported and active, and check that a live PAN is hitting a live endpoint.
3. Inspect card-level controls if the response is `62` or "Card Restricted." Confirm the card is activated, unfrozen, free of risk holds, and within any active transaction or period caps. For merchant-locked virtual cards, compare the merchant descriptor and MID on the blocked charge with the original merchant that created the lock.
4. Inspect transaction-level context if the response is `57`. Check the merchant's acquiring country, whether the merchant billed as an international entity despite showing local currency, whether the MCC is disallowed by card policy, and whether the transaction used a recurring, card-on-file, or pre-authorization flag that the card program forbids.
5. Make one concrete change before re-attempting payment. That might mean enabling international or online usage, replacing a closed single-use card with a reusable one, fixing a mistyped digit, or switching to a different card product that permits the merchant's category.
6. Contact the issuer with the exact timestamp, attempted amount, currency, merchant name, and raw decline code if every setting looks correct. Card issuers can read the internal rule ID that fired on their authorization host and clarify whether a block can be lifted or is permanent under program rules.

## Frequently Asked Questions

### Can a valid card with enough balance still trigger Code 57 or Card Restricted?

Yes. Both Code `57` and Code `62` (often displayed as "Card Restricted") evaluate permissions, card status, and risk policies rather than available balance. A funded card still declines with `57` if the merchant's MCC, acquiring country, or entry mode violates card rules, and declines with `62` if the card is frozen, unactivated, merchant-locked to a different MID, or under a compliance hold.

### Why does a payment gateway show Code 14 after I copy and paste a virtual card number?

Copy-and-paste errors often introduce leading or trailing spaces, line breaks, or missing digits that shift the PAN length or break the Luhn check digit. Code `14` also appears if the virtual card number has already been deleted or closed after a single-use transaction, or if the merchant's gateway uses an outdated BIN table that does not yet recognize a newly issued virtual-card range.

### Should I retry the charge if I see Code 57, Code 14, or Card Restricted?

No, do not retry an identical request immediately. None of these three codes signals a temporary network hiccup that clears on a second tap. Change the underlying condition first, such as fixing a digit, switching from a closed single-use card to a reusable card, updating a card control, or confirming with the issuer that the merchant category and country are permitted. If those restrictions show up mainly on cross-border checkouts, our [UK, Canada, Australia, and Europe virtual card guide](/posts/英文/virtual-cards-uk-canada-australia-europe-guide/) covers how currency settings, SCA, AVS, and BIN region rules affect authorization.
