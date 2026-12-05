---
title: "Stripe PaymentIntent 状态怎么看？requires_action、processing 与 succeeded 区别"
date: 2026-12-05T14:29:00+08:00
slug: "stripe-paymentintent-status-requires-action-processing-succeeded-guide"
description: "说明 Stripe PaymentIntent 的 requires_payment_method、requires_action、processing、requires_capture、succeeded 和 canceled 状态，帮助核对付款是否需要用户操作或尚未完成。"
tags:
  - "Stripe PaymentIntent"
  - "requires_action"
  - "processing"
  - "支付状态"
  - "3DS验证"
draft: false
categories:
  - "跨境支付"
---

在使用 Stripe 的网站或应用付款后，商户客服可能会说交易处于 requires_action、processing 或 succeeded。对接支付系统的开发者也可能从 API 或 webhook 收到这些状态。它们描述 PaymentIntent（付款意图）流程的不同阶段，不能都简单理解成“扣款成功”或“扣款失败”。

Stripe 将 PaymentIntent 用作跟踪一笔支付从创建到完成的对象；根据付款方式和风险验证流程，状态可能变化。Stripe 当前文档还提醒，多数新集成可以优先评估 Checkout Sessions API；本指南主要用于理解已有 PaymentIntent 流程中的状态。[Stripe：Payment Intents 与生命周期](https://docs.stripe.com/payments/paymentintents/lifecycle)

## 常见 PaymentIntent 状态

**requires_payment_method**：尚未提供付款方式，或上一次付款尝试失败后，PaymentIntent 返回需要新的付款方式。可检查是否已选择卡片或其他方式、卡片是否被拒绝，以及返回的失败原因。状态回到这里不等于原订单自动创建了新的扣款。

**requires_confirmation**：付款资料已提供，PaymentIntent 等待确认或继续处理。不同集成可能在前端提交付款时直接跳过此状态；若它持续停留，检查商户的结账流程是否真正执行确认。

**requires_action**：付款需要用户继续操作，例如完成 3D Secure 身份验证。用户应在银行或支付页面的正规流程中完成操作，然后回到商户页面查看后续状态。3DS 验证完成也不等于付款最终成功；认证和授权是不同环节。关于 3DS，可参阅[海外银行卡 3D Secure 验证流程与失败排查](/posts/中文5/3d-secure-authentication-overseas-card-payment-guide/)。

**processing**：付款已进入处理阶段，但还未完成。Stripe 文档以异步支付方式为例说明，银行扣款等方式可能需要更长时间确认结果；此状态不能当作资金已最终成功，也不应立刻重复发起相同付款。

**requires_capture**：付款已完成授权，等待商户捕获（capture）资金。它常见于先授权、后请款的流程；只有在满足商户的捕获条件并完成后续步骤后，才会进入其他状态。授权与正式请款的区别可参阅[银行卡待处理授权与额度占用说明](/posts/中文5/card-pending-authorization-hold-overseas-payment-guide/)。

**succeeded**：Stripe 生命周期文档将其描述为相应付款流程已完成。商户可以根据自己的业务规则继续履约，但对用户而言，订单后台、银行入账和退款状态仍可能分别更新。

**canceled**：PaymentIntent 已取消，不能继续按原意图尝试付款。Stripe 文档说明，通常可在 processing 或 succeeded 之前取消；某些特定银行扣款方式在 processing 阶段也支持取消。具体允许的状态取决于付款方式和 API 规则。

## 为什么相同付款方式可能经历不同状态

银行卡可能需要额外认证，ACH、SEPA 等银行扣款可能经历异步处理，先授权后捕获的商户流程也可能等待下一步操作。因此，同一商户的不同付款可以出现不同状态，不能仅凭某个状态名推断所有付款的资金可用时间。

此外，PaymentIntent 状态与订单状态可能由不同系统管理。网页显示订单创建、支付服务返回一个响应、发卡行账单显示待处理项目，是不同来源的信息。开发者应将支付对象的最新状态与其订单记录关联；消费者则应让商户按订单号核实付款，再向发卡机构确认账户侧记录。

## 收到状态后怎么排查

1. **确认状态来自哪里。** 区分商户订单页、Stripe Dashboard、API 响应、webhook 和银行账单中的状态。
2. **读取完整 PaymentIntent 信息。** 对开发者而言，核对对象 ID、status、payment method、last payment error 及关联事件，避免只看接口返回 HTTP 200 就认为付款完成。
3. **requires_action 时提示用户完成认证。** 检查返回前端的流程是否已完成 3DS 或其他必要操作，再查询最新 PaymentIntent，而不是直接创建另一笔付款。
4. **processing 时避免重复付款。** 查看付款方式是否异步、是否有 payment_intent.processing 或后续成功/失败事件，按当前集成流程等待状态更新。
5. **requires_capture 时检查捕获设置。** 确认商户流程是否需要人工或系统捕获、授权金额是否仍有效，以及是否已经提交捕获请求。
6. **failed 或回到 requires_payment_method 时看错误详情。** 核对 payment method、失败码、用户输入和商户订单状态；只有确认原付款没有完成后，再依商户流程重试。
7. **保留事件与请求关联信息。** 记录 PaymentIntent ID、事件 ID、订单号和发生时间，联系商户或支付服务商支持时使用官方渠道。

Stripe 官方文档说明，PaymentIntent 的生命周期和状态可用于跟踪支付及失败尝试。商户的重试实现也应避免把同一个订单误建成多笔独立付款；用户遇到两条相同银行记录时，可参阅[银行卡重复授权与重复入账核对指南](/posts/中文5/duplicate-card-charges-pending-authorizations-posted-transactions-guide/)。



## 网络超时后先查询原付款对象

结账页面超时、浏览器关闭或客户重复点击，可能让商户不知道原请求最后结果。Stripe 的 PaymentIntent 指南建议在结账中断后检索并复用与同一购物车或会话关联的 PaymentIntent，并使用幂等键避免同一购买被重复创建。商户应让订单号、购物车会话和 PaymentIntent ID 建立可追踪关联，再决定是否重试；用户一侧则先检查是否已有待处理授权或订单记录。

## Dashboard 状态与银行账单显示不同怎么办

Stripe Dashboard 或 API 显示 succeeded，说明支付流程在 Stripe 侧完成；发卡机构的银行流水仍可能需要刷新或显示为另一种文本。相反，银行 App 出现待处理金额也不必然代表商户 PaymentIntent 已成功。若商户称付款已完成但订单未更新，提供订单号或 PaymentIntent 参考给商户核查；如果你是持卡人，银行只能核实其账户侧状态。

退款也会产生独立记录，不会把原 PaymentIntent 的 succeeded 简单改成“未付款”。向商户申请退款后，查看退款对象和处理状态，并向发卡机构确认账户记录；退款与争议流程差异见[海外银行卡退款与交易争议说明](/posts/中文5/overseas-card-refund-vs-dispute-chargeback-guide/)。



## 不要只用付款页面跳转来判断订单完成

用户离开结账页或没有返回商户网站，不能单独说明 PaymentIntent 失败；反过来，用户回到“付款成功”页面也不一定代表异步付款已最终完成。Stripe 建议商户在服务端接收支付事件，再按实际支付结果更新订单；可阅读[Stripe：处理支付后的订单履约](https://docs.stripe.com/payments/existing-customers?platform=web&ui=stripe-hosted)。使用 Checkout Sessions 时，Stripe 文档列有付款完成、延迟付款成功和延迟付款失败等不同 webhook 事件，具体事件名称取决于所用集成。

如果采用 PaymentIntent 集成，应查询对应 PaymentIntent 的最新状态，并根据付款方式处理后续事件。不要在 processing 时直接履约，也不要因浏览器网络超时就创建新的付款对象；先检索原对象和订单关联，确认付款结果再采取操作。Checkout Session 与 PaymentIntent 的状态字段并非完全同一对象，集成文档应对应实际 API。

## 常见问题

**requires_action 是不是付款失败？**  
不一定。它表示需要额外操作，例如身份验证。完成操作后仍需查询 PaymentIntent 的最新状态。

**processing 可以当作成功订单吗？**  
不能仅凭 processing 判断。它代表仍在处理；商户应按其支付集成等待最终状态，付款人不应在未核实前再次提交相同付款。

**requires_capture 会不会已经扣款？**  
通常表示授权后等待捕获，银行可能显示待处理授权或占用额度，但实际显示因发卡机构和交易流程而异。确认是否已 capture 或取消该授权。

**收到 HTTP 200 就代表 succeeded 吗？**  
不一定。HTTP 请求是否成功响应与 PaymentIntent 的业务状态不是同一字段。开发者需要检查返回对象的 status，并根据后续事件继续处理。

**所有 Stripe 结账都要自己管理 PaymentIntent 吗？**  
不是。Stripe 官方建议多数集成先评估 Checkout Sessions；具体方案应根据产品支持和集成需求选择。已有 PaymentIntent 集成则可按其官方生命周期理解状态。

## 总结

PaymentIntent 的 requires_payment_method、requires_action、processing、requires_capture、succeeded 和 canceled 表示不同付款阶段。判断支付是否完成，应核对对象最新状态、付款方式、认证结果、捕获步骤和后续事件，不能只看网页提示、HTTP 状态或银行待处理记录。

本文为一般知识分享，不构成金融、法律或软件集成建议，也不保证某个状态在所有支付方式下对应相同到账时间。Stripe API、结账建议和支持的支付流程可能变化，请以 Stripe 当前文档、实际 PaymentIntent 对象与商户支付记录为准。

## 参考资料

- [Stripe：How Payment Intents and Setup Intents work](https://docs.stripe.com/payments/paymentintents/lifecycle)
- [Stripe：The Payment Intents API](https://docs.stripe.com/payments/payment-intents)\n- [Stripe：Payments for existing customers and post-payment events](https://docs.stripe.com/payments/existing-customers?platform=web&ui=stripe-hosted)
