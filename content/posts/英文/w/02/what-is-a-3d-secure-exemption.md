---
title: "What Is a 3-D Secure Exemption?"
slug: "what-is-a-3d-secure-exemption"
url: "/posts/英文/what-is-a-3d-secure-exemption/"
date: 2026-11-03
draft: false
categories:
  - "Payment Regulations"
tags:
  - "3-D Secure exemption"
  - "SCA exemption"
  - "PSD2"
  - "online payment authentication"
  - "card payments"
description: "Learn how 3-D Secure (SCA) exemptions work under PSD2, key exemption types, exclusions, and why issuers still trigger authentication."
---

A 3-D Secure exemption allows an eligible online card payment to proceed without the usual Strong Customer Authentication (SCA) challenge, provided regulatory conditions and issuer checks are satisfied. In payment engineering, treat every exemption as a request that the card issuer may decline, and keep your checkout ready to step up to full authentication. Under the European PSD2 framework and its related technical standards, these rules apply to remote card payments across both standard and virtual cards, and they never let merchants switch off authentication unilaterally.

## How the Five Common SCA Exemption Types Work

Exemptions give merchants and payment service providers (PSPs) a controlled way to reduce checkout friction on qualifying remote card payments. Five categories account for most online card flows:

| Exemption category | Qualification basis | Key constraint |
| --- | --- | --- |
| Low-value transactions | Remote electronic payment below the applicable regulatory threshold | Subject to cumulative value limits and consecutive-payment counts since the last SCA |
| Transaction Risk Analysis (TRA) | Qualifying PSP meets fraud-rate and security requirements | Depends on provider-level risk controls |
| Trusted beneficiaries | Cardholder adds the payee to a trusted list via the relevant PSP | Setup and support depend on the issuer and payment arrangement |
| Secure corporate payment processes | Payment runs through a qualifying secure corporate workflow | Narrower scope; does not cover every business card |
| Recurring transactions | Later payment in a series with the same amount and payee | Initial setup commonly requires SCA |

Low-value exemptions are easy to misread during integration. Some teams treat the regulatory threshold as blanket permission to skip verification on every small cart. In practice, eligibility tracks cumulative transaction values and the number of consecutive payments since the last successful SCA.

Under Transaction Risk Analysis, a qualifying payment service provider must satisfy regulatory fraud-rate and security conditions. The provider evaluates risk indicators and decides whether a transaction qualifies under the rules, so eligibility rests on provider-level controls rather than a merchant's impression of a buyer.

Trusted-beneficiary and recurring exemptions depend on coordinated setup. Customers can add a payee to a trusted-beneficiary list maintained through the relevant PSP, making later eligible payments candidates for exemption if the issuer supports that arrangement. For subscriptions and memberships, the first charge often requires SCA, while subsequent charges for the same amount and payee may qualify. Secure corporate payment processes follow narrower rules, so teams should confirm eligibility before assuming any corporate or virtual card qualifies.

## What Happens During Checkout When an Exemption Is Requested

Checkout follows a structured exchange between the merchant stack and the card issuer:

1. The customer enters card details at checkout.
2. The merchant or payment provider checks whether an exemption category applies.
3. The provider submits the exemption request inside the payment or [3-D Secure authentication](/posts/英文/what-is-3d-secure-authentication/) flow.
4. The card issuer evaluates the request against regulatory rules and risk checks.
5. The issuer either accepts the exemption or requires authentication.
6. Payment authorization proceeds based on that outcome.

The issuer's response determines what happens next. Including an exemption flag in the initial payment message gives no guarantee of acceptance, so checkout code must handle both frictionless approval and a step-up challenge without losing the order state.

## Exemptions Versus Exclusions Under PSD2

Payment teams occasionally treat exemption and exclusion as synonyms, yet European rules give them different legal treatment.

| Classification | Relationship to SCA scope | Operational action |
| --- | --- | --- |
| Exemption | Inside the SCA framework; eligible to skip the usual challenge when conditions hold | Request only when supported and handle issuer rejections |
| Exclusion | Outside the scope of the relevant SCA requirement | Apply per provider classification and compliance guidance |

An excluded transaction falls outside the relevant SCA requirement altogether. An exempted transaction sits inside the framework and satisfies specific conditions that allow processing without the usual challenge. Rely on your payment provider's classification and compliance guidance when categorizing flows so reporting and regulatory documentation stay accurate.

## Why Issuers Still Trigger a 3-D Secure Challenge

Customers and support staff often mistake an authentication prompt on a small or repeat order for a checkout bug. Issuers retain discretion to step up any payment.

| Cause | What happened | Practical response |
| --- | --- | --- |
| Issuer declines request | The bank refused the exemption under its policy | Complete the challenge and track acceptance by issuer |
| Conditions missed | Low-value cumulative, consecutive, or recurring rules were not met | Review transaction flags and counter cycles |
| Risk check flagged payment | The issuer's risk engine required extra verification | Let the challenge finish cleanly |
| Provider configuration gap | The PSP lacks support for the requested exemption type | Confirm supported exemption flags with the provider |
| Network or regulatory override | Card-network or regulatory rules require a different flow | Follow the mandatory authentication path |

Repeatedly requesting exemptions solely to avoid authentication creates extra declines, hurts payment reliability, and invites compliance problems. Monitoring authentication responses alongside authorization outcomes lets teams see where frictionless requests convert and where step-ups prevent fraud and later [card transaction disputes](/posts/英文/why-do-customers-dispute-card-transactions/).

## Practical Guidance for Payment Teams and Cardholders

Payment teams should confirm which exemption types their PSP supports, inspect API parameters carefully, and evaluate approval and authentication outcomes together before tuning routing rules. Never hard-code logic assuming a business card or virtual card bypasses SCA automatically.

Cardholders do not select exemptions manually at checkout. When an issuer asks for extra verification, complete it through the official banking app or authentication channel. If you receive an [unexpected card verification code](/posts/英文/unexpected-card-verification-code/) without starting a purchase, pause and review your account activity before responding. If a legitimate payment fails repeatedly, contact the card issuer or merchant instead of assuming an exemption broke checkout.

## Frequently Asked Questions

### Does a 3-D Secure exemption remove all authentication checks?

No. A qualifying exemption can allow a payment to proceed without the usual SCA challenge, yet the card issuer can still require authentication.

### Can a merchant force a card issuer to accept an exemption?

No. A merchant or provider can request an eligible exemption, while the issuer and applicable payment rules decide the final outcome.

### Do all small online purchases qualify for a low-value exemption?

No. Low-value exemptions depend on conditions beyond a single purchase amount, including cumulative transaction values and consecutive-payment limits since the last successful SCA.

### Does paying with a virtual card change exemption eligibility?

No. The card type alone does not decide eligibility. The transaction, merchant setup, and payment arrangement must meet the relevant conditions.
