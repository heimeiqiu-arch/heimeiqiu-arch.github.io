---
title: "SEPA 转账和 SEPA 直接借记有什么区别？SCT、SDD 付款指南"
date: 2026-12-05T13:35:00+08:00
slug: "sepa-credit-transfer-vs-direct-debit-sct-sdd-guide"
description: "说明 SEPA Credit Transfer（SCT）与 SEPA Direct Debit（SDD）的付款发起方、授权方式和适用场景，比较 Core 与 B2B 方案，并提醒核实欧元、账户地区和退款规则。"
tags:
  - "SEPA转账"
  - "SCT"
  - "SEPA直接借记"
  - "SDD Core"
  - "SDD B2B"
  - "跨境支付"
draft: false
categories:
  - "跨境支付"
---

向欧洲商户付款或开通当地线上服务时，付款页面可能同时出现 SEPA bank transfer 和 SEPA Direct Debit。两者都与欧元付款有关，但发起方、授权方式和付款人需要采取的动作不同。把它们简单理解成同一种“欧洲银行转账”，容易造成付款方向弄反、漏掉授权步骤，或误判账单状态。

European Payments Council（EPC）管理多项 SEPA 付款方案规则。SEPA Credit Transfer（SCT）是信用转账，由付款人通过银行或付款服务商发出转账指令；SEPA Direct Debit（SDD）则是直接借记，收款方依据付款人授权提交扣款。具体银行产品可能有不同名称和页面流程，但这两个方案的基本发起逻辑不同。[EPC：SEPA 支付方案介绍](https://www.europeanpaymentscouncil.eu/what-we-do/epc-payment-scheme-management/what-payment-scheme)；[欧盟委员会：SEPA 概览](https://finance.ec.europa.eu/consumer-finance-and-payments/payment-services/single-euro-payments-area-sepa_en)

## SCT：付款人主动发起转账

SCT 的付款流程通常由付款人选择收款人、填写付款信息并提交转账。付款人需要按收款方要求填写 IBAN、收款人名称、金额、币种和附言等信息；具体哪些字段必填以及银行如何验证，以付款银行和收款方提供的指引为准。转账提交后，银行会按其处理流程执行，付款人不需要像直接借记那样先给收款方一个持续扣款的授权。

SCT 常用于一次性向商家、机构或个人转账，也可用于定期付款安排。定期转账仍由付款人一侧按设定执行，与收款方拿着借记授权主动提交每笔扣款不同。如果使用银行App进行转账，提交前应通过可信渠道确认收款账户，尤其是供应商临时通知更改账户时，应使用原有联系人信息独立复核。

EPC 还设有 SEPA Instant Credit Transfer（SCT Inst）方案。EPC 对该方案的介绍为支持全天候、全年转账并以十秒内处理为目标，但能否使用取决于付款服务商、收款机构、账户和具体通道。不能因为付款页面出现“SEPA”就认定交易一定是即时到账；提交前应查看银行显示的方案和预计处理状态。

## SDD：收款方依据授权提交扣款

SDD 的付款方向相反：付款人先向收款方提供并授权一个 SEPA 直接借记 mandate（扣款授权），之后收款方根据该授权发起扣款，付款人银行再处理相应指令。授权通常包含收款方身份、付款人账户和唯一授权参考等信息。订阅、会员费、保险费或其他经常性账单可能提供这种方式，但是否接受 SDD 取决于商户和银行。

在 SDD 中，付款人不是每次像普通转账一样主动输入收款人并按下“付款”。所以，授权前要确认收款方身份、扣款金额或计算方式、扣款频率、授权对应的服务以及取消方式。保存 mandate 或授权确认，之后核对银行账单中的 creditor identifier（收款方标识）和 mandate reference（授权参考）等信息。不同银行的账单字段可能不完全相同。

EPC 的 SDD 方案说明，SDD 扣款以欧元处理，付款账户位于 SEPA 范围内；账户本身可以使用其他 SEPA 货币，但银行账户间扣款仍需符合该方案的欧元处理规则。SEPA 的地理范围大于欧盟，因此“SEPA 账户”与“欧盟账户”不能完全当作同义词。具体服务是否覆盖某个国家、银行和账户类型，要看收款方与付款人银行的实际支持情况。[EPC：SEPA Direct Debit](https://www.europeanpaymentscouncil.eu/what-we-do/sepa-direct-debit)

## SCT 与 SDD 的主要区别

| 对比项目 | SCT 信用转账 | SDD 直接借记 |
| --- | --- | --- |
| 谁发起付款指令 | 通常由付款人发出转账指令 | 收款方依据已取得的授权提交扣款 |
| 付款前要做什么 | 核对收款人和账户信息，按指引转账 | 核对收款方并签署或确认扣款授权 |
| 常见用途 | 一次性账单、转账、供应商付款 | 经常性账单、订阅或其他持续收费 |
| 付款人需要留意 | 收款账户、金额、附言和提交状态 | mandate、收款方标识、扣款频率、取消方式 |
| 状态核对重点 | 转账是否已提交、处理或退回 | 授权是否有效、扣款是否已提交、是否退回 |

表中是方案的基本概念，不代表每个银行App的具体操作都一样。商户也可能通过第三方服务商接入付款方式，交易描述显示的名称不一定与网站品牌完全一致。

## SDD Core 与 SDD B2B 不要混为一谈

EPC 的 SDD 方案包括 Core 和 Business-to-Business（B2B）。Core 主要面向个人付款人，也可用于企业等付款人；SDD B2B 的付款人必须是企业客户，且银行是否提供 B2B 方案取决于服务商。付款类型选择错误，可能导致银行无法按预期处理授权或扣款。

EPC 对方案规则中的退款安排有明确区分：SDD Core 下，付款人通常可在扣款日之后八周内向银行申请退款而无需提供理由；对未授权扣款，EPC 介绍的规则还包含最长十三个月的申请期限。SDD B2B 则不提供对已授权交易相同的无理由退款权，付款银行在处理 B2B 扣款前会检查有效授权。上述是 EPC 方案层面的规则摘要，不等于所有地区合同或消费者权利的完整说明；实际办理期限、例外和所需材料须由账户银行核实。不要把 Core 的退款规则套用到 B2B，也不要把“可申请”理解为银行App会自动撤销每一笔扣款。

## 付款前和扣款后如何检查

### 选择 SCT 前

- 从商户或供应商的官方页面取得收款资料，不要仅依赖陌生邮件、聊天截图或搜索广告中的账户信息。
- 逐项核对 IBAN、收款方名称、金额和付款附言；若对方更改账户，通过已知联系方式二次确认。
- 保存付款回执、提交时间及银行状态。页面显示已提交不一定等于收款人已经确认入账。

### 授权 SDD 前

- 确认收款方与服务关系，阅读扣款频率、金额计算方式和服务条款。
- 检查授权属于 Core 还是 B2B，并确认付款人账户和身份适用于该方案。
- 保存授权确认、唯一授权参考以及取消服务或撤销授权的操作记录。
- 询问商户如何终止未来扣款。取消订阅与撤销银行侧 mandate 可能是不同步骤，要同时确认相应服务和付款授权是否都已处理。

### 账单上出现未知扣款时

先记下扣款日期、金额、币种和账单中的收款方标识，联系银行核实交易是否属于 SEPA 直接借记、对应何种授权，并按银行给出的路径查询或提出异议。再联系商户核实合同、订单和 mandate。不要仅凭账单显示名称猜测服务，也不要向未经验证的来电或邮件提供网银密码、验证码、完整账户号码。

如果付款通过银行电汇而非 SCT/SDD，跟踪信息和费用机制可能不同。跨境电汇通常需要核对其自身的汇款参考号和银行中转信息，可参阅[国际电汇 UETR、MT103 与银行参考号追踪指南](/posts/中文5/international-wire-transfer-uetr-mt103-bank-reference-tracking-guide/)；SEPA 付款不能简单套用 SWIFT 电汇的跟踪方法。

## 常见问题

**SEPA 转账和 SEPA 直接借记是同一回事吗？**  
不是。SCT 通常由付款人发起转账；SDD 则由收款方根据付款人授权发起扣款。确认付款页面到底要求你转账，还是让你授权商户扣款。

**SEPA 一定代表即时到账吗？**  
不一定。普通 SCT 与 SCT Inst 是不同方案，具体服务支持和预计处理状态要看付款人及收款方的支付服务商。查看银行确认页面，不要只凭“SEPA”字样判断到账时限。

**SEPA 是否只在欧盟国家使用？**  
不是。SEPA 方案的地理范围比欧盟大，但每家银行和商户实际支持的国家和账户可能不同。应核对付款页面和银行提供的国家清单。

**SDD Core 可以退款，SDD B2B 也一样吗？**  
不能直接这样假设。EPC 对 Core 与 B2B 的规则存在差别，尤其是已授权交易的退款安排。先确认交易属于哪种方案，再向账户银行查询适用权利和时限。

**撤销订阅是否会自动取消 SDD mandate？**  
不一定。商户停止服务续费与银行账户中的授权状态可能需要分别处理。向商户和银行分别确认后续扣款是否终止，并保留双方的确认记录。

## 总结

SCT 是付款人主动发起的欧元信用转账，SDD 是收款方根据授权提交的直接借记。选择前先看清付款方向、账户资格、是否为即时转账、以及付款人要承担的后续核对责任。SDD 还要区别 Core 和 B2B；退款和授权规则不能脱离方案、账户银行与适用地区来概括。

本文为一般知识分享，不构成金融、法律或会计建议，也不替代银行对某笔付款的核实。SEPA 方案规则、成员机构覆盖范围及账户合同可能更新或存在差异，请以 EPC 当前规则、付款服务商和账户银行正式说明为准。

## 参考资料

- [European Payments Council：What is a payment scheme?](https://www.europeanpaymentscouncil.eu/what-we-do/epc-payment-scheme-management/what-payment-scheme)
- [European Payments Council：SEPA Direct Debit](https://www.europeanpaymentscouncil.eu/what-we-do/sepa-direct-debit)
- [European Commission：Single euro payments area (SEPA)](https://finance.ec.europa.eu/consumer-finance-and-payments/payment-services/single-euro-payments-area-sepa_en)
