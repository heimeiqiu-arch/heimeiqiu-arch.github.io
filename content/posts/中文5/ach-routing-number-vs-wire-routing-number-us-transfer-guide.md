---
title: "ACH Routing Number 和 Wire Routing Number 一样吗？美国汇款怎么填"
date: 2026-12-05T15:34:00+08:00
slug: "ach-routing-number-vs-wire-routing-number-us-transfer-guide"
description: "解释美国银行的 ACH routing number 与 wire routing number 是否相同、如何核对收款账户资料，以及国际电汇到美国时要向收款银行确认哪些字段。"
tags:
  - "ACH Routing Number"
  - "Wire Routing Number"
  - "美国银行账号"
  - "美国电汇信息"
  - "ABA Routing Number"
draft: false
categories:
  - "跨境支付"
---

向美国银行账户转账时，付款表单可能要求输入 ABA routing number、account number、wire routing number、SWIFT/BIC 或 intermediary bank information。许多付款人会以为 routing number 就是银行唯一固定号码，其实同一家金融机构可能按付款方式、账户类型或地区提供不同的路由信息。

美国银行的公开说明就展示了这种差异：Bank of America 将电子付款（如 direct deposit、自动扣款和 ACH）与 wire transfer 分别列出 routing number，并建议账户持有人通过网上银行或官方 App 查询自己的号码，而不要自行假设。具体号码以收款银行针对该账户和付款方式提供的指示为准。[Bank of America：Routing Number FAQ](https://www.bankofamerica.com/deposits/routing-number-faqs/)；[Federal Reserve Financial Services：E-Payments Routing Directory](https://www.frbservices.org/resources/e-payments-routing-directory/)

## Routing Number 和 Account Number 分别识别什么

**Routing number** 通常是九位的美国银行路由号码，用来识别处理付款的金融机构或其支付网络入口。ABA（American Bankers Association）号码系统用于识别美国银行的特定支付路径；具体号码应由银行提供。

**Account number** 是收款人在银行的账户号码，用来识别具体账户。Routing number 填错可能导致付款被送往错误的处理机构或被拒绝；账号填错则可能无法匹配收款账户。两项数据都应按照收款银行的正式指示填写。

**SWIFT/BIC** 用于国际支付中识别金融机构或相关机构，不等同于美国本地 routing number。国际电汇到美国时，收款银行可能要求 SWIFT/BIC、wire routing number、account number、收款人姓名和地址等组合；具体取决于汇款来源、币种和接收银行安排。

## ACH routing number 和 wire routing number 为什么可能不同

ACH 和 wire transfer 是不同的资金转移网络与处理流程。银行为不同支付服务配置的参与机构、路由和账户接收路径可能不同，因此同一银行账户用于 ACH、支票或 wire transfer 时，所需 routing number 不一定相同。

Bank of America 的 routing number FAQ 对同一地区分别列出电子付款与 wire transfer 号码，并提醒用户按具体付款类型查找号码。其他银行可能使用相同号码，也可能按州、账户开户地、分行或业务类型提供不同号码；不能把某一家银行的做法推及所有银行。

FedACH 与 Fedwire 也有各自的参与者目录。Federal Reserve 的 E-Payments Routing Directory 分别提供 FedACH 与 Fedwire 等支付服务的路由信息；目录有助于查找参与机构，但账户持有人仍应向收款银行确认适用于自己账户和当前汇款的指示。

## 付款前怎样填写美国账户信息

1. **先确认付款方式。** 表单要求的是 ACH credit、ACH debit、Fedwire domestic wire，还是国际电汇？不同方式可能需要不同 routing number。
2. **直接向收款银行或收款人取得银行官方指示。** 不要只从支票、搜索引擎或旧发票复制号码；旧账号资料可能对应不同账户或付款方式。
3. **核对账号持有人信息。** 收款人姓名、公司名称、账户号码和地址应与银行记录及商户发票一致。不要只按邮件中突然变更的账户资料操作。
4. **国际汇款时确认 SWIFT/BIC 和 wire routing 字段。** 询问收款银行是否同时需要 BIC、美国 wire routing number、代理行资料或其他字段；不要把 BIC 填进 routing number 栏。
5. **再次核对金额、币种、费用承担与收款账户币种。** 费用选项、汇率和到账金额是不同问题；若涉及中间行，提前确认收款指示和费用说明。
6. **大额或难以追回的付款，先用已知渠道回拨确认。** 如果收款方通过邮件要求更改账号，使用此前已知的电话或官方联系人确认，避免只回拨同一封可疑邮件提供的号码。
7. **保存汇款参考号和付款确认。** 若付款延迟，向汇款银行询问追踪信息；国际电汇 UETR 与 MT103 可用于协助定位交易，具体可参阅[国际电汇 UETR 与 MT103 跟踪说明](/posts/中文5/international-wire-transfer-uetr-mt103-bank-reference-tracking-guide/)。

## ACH 与 Wire 的差别不只是号码

ACH 通常由银行批量处理，常用于工资入账、账单扣款或账户间转账；wire transfer 通常由银行按电汇指示处理，可能更快但费用、撤回能力和处理时间各不相同。具体到账时效、可处理币种和费用由银行及所选服务决定，不能只看 routing number 判断交易类型。

若付款表单要求使用 ACH SEC code，表示它还涉及 ACH 记录类别和授权场景，例如 PPD、CCD、WEB 或 TEL；这些代码不是 routing number。可进一步阅读[ACH PPD、CCD、WEB 和 TEL 类别代码说明](/posts/中文5/ach-sec-codes-ppd-ccd-web-tel-entry-types-guide/)；ACH 与 wire 等转账方式的基本区别见[FedNow、RTP、ACH 与 Wire 转账对比](/posts/中文5/fednow-rtp-ach-wire-transfer-differences-guide/)。

## Routing Number 填错后怎么办

如果汇款尚未提交，先撤回当前表单并通过银行官方渠道确认号码，再重新填写。如果付款已经提交，不要马上再发一笔相同金额；立即联系汇款银行或服务商，提供金额、日期、账号、routing number 和交易参考号，询问能否更正、停止、追踪或发起召回。

能否追回取决于转账状态、付款网络、收款银行和参与机构是否已处理。银行可能需要通过正式流程联系对方银行；即使信息错误，也不能保证资金一定能够撤回。针对国际电汇的后续查询与召回流程，可查看[国际电汇召回与 SWIFT 止付说明](/posts/中文5/international-wire-transfer-recall-swift-stop-and-recall-guide/)。

不要通过公开论坛、陌生客服或社交平台发送完整账号、网银密码、验证码或安全问题答案。若收到要求将款项转至“新安全账户”的电话或邮件，应立即暂停并独立联系银行核实。

## 常见问题

**支票上的 routing number 可以用来接收 wire 吗？**  
不一定。支票号码常与 ACH 或纸质支票处理有关；银行可能另有 wire routing number。先查看收款银行对特定付款方式的官方说明。

**ACH 和 wire routing number 可能相同吗？**  
可能相同，也可能不同，取决于银行、账户、地区和付款方式。不能根据另一家银行的号码结构推断自己的账户。

**国际电汇到美国只需要 routing number 吗？**  
不一定。汇款行可能需要 SWIFT/BIC、受益人账户号码、姓名地址及银行或中间行信息。具体字段应由收款银行提供。

**Fedwire 目录能直接验证某个个人银行账户吗？**  
不能仅凭目录确认个人账户。Federal Reserve 的路由目录提供参与服务的银行和 routing 信息，不替代银行对具体账户持有人或账号的核验。

**填错号码后银行会自动退回吗？**  
不能保证。可能被拒、延迟、退回或需要正式追踪；处理结果取决于号码、账户、网络和付款状态。立即联系汇款机构，不要未经确认重复付款。


## 支票上的号码与银行目录应该怎样理解

纸质支票底部通常能看到一组银行路由号码、账户号码和支票号码。它们在版面上相邻，不代表可以在任意付款场景互换：支票号码主要用于区分支票本身；账户号码指向具体账户；routing number 则与处理付款的金融机构路径有关。不同银行的支票版式可能不同，查看时应遵循开户行提供的说明，不要仅凭号码在支票上的位置判断它适用于 ACH 还是 wire。

网上公开的 routing directory 可帮助核对金融机构是否参加相应支付服务及其路由资料，但目录不会显示某个个人或企业账户是否真实、有效、仍可收款，也不能确认收款人身份。遇到供应商首次提供收款资料、账户临时变更或付款金额较大时，目录查询不能替代独立联系收款方及银行确认。

如果表单的字段名称含糊，例如只写“bank routing number”，先询问付款平台该字段适用于哪一种转账方式；再向收款行确认对应号码、账号格式、币种和受益人名称。不同银行对“domestic wire”“electronic payment”“ACH”等标签的解释可能不同，按字段名称猜测会增加退回、延迟或误付风险。对于国际付款，还要确认收款行给出的国家、银行地址、SWIFT/BIC 与美国本地路由资料分别应填在哪一栏。

付款前可把最终收款指示与原始发票或合同逐项比对，并通过已知的官方联系方式回拨。不要仅凭邮件显示名称、搜索结果广告或来电号码识别对方；来电显示和邮件账户可能被伪造。若无法验证收款资料，暂停汇款并联系自己的银行或付款服务商，询问是否有适合该付款类型的验证流程。

## 总结

ACH routing number 与 wire routing number 有时相同、有时不同，应按付款类型从收款银行取得准确指示。Account number 标识具体账户，SWIFT/BIC 用于识别国际付款路径中的金融机构，它们不能互相替代。

付款前明确 ACH、wire 或国际电汇类型，分别核对 routing number、账号、收款人资料和 SWIFT/BIC；付款后保存交易参考号，信息填错时立即联系汇款机构。本文为一般知识分享，不构成金融建议。银行可能按地区、账户及付款方式使用不同的路由资料，请以收款银行和汇款机构的当前指示为准。

## 参考资料

- [Bank of America：Routing Number FAQ](https://www.bankofamerica.com/deposits/routing-number-faqs/)
- [Federal Reserve Financial Services：E-Payments Routing Directory](https://www.frbservices.org/resources/e-payments-routing-directory/)
- [Federal Reserve：Fedwire Funds Service Operating Circular 6](https://www.frbservices.org/wp-content/uploads/010526-operating-circular-6.pdf)
