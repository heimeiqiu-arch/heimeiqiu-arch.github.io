---
title: "Fedwire 和 CHIPS 有什么区别？美国美元电汇清算系统说明"
date: 2026-12-05T15:45:00+08:00
slug: "fedwire-vs-chips-us-dollar-wire-payment-systems-guide"
description: "比较 Fedwire 与 CHIPS 两种美国高价值美元支付系统的运营方、结算模式和跨境汇款角色，说明个人与企业付款人需要核对什么。"
tags:
  - "Fedwire"
  - "CHIPS"
  - "美国美元电汇"
  - "美元清算系统"
  - "跨境美元付款"
draft: false
categories:
  - "跨境支付"
---

查询一笔美国美元电汇的路径时，可能会看到 Fedwire 或 CHIPS。这两个名称都与美国大额美元支付有关，但它们不是银行账户，也不是面向个人用户的汇款 App。它们是金融机构使用的支付和结算系统；客户通常通过自己的银行或支付服务商发起转账，由参与机构决定实际处理路径。

Fedwire Funds Service 由美国联邦储备银行提供，属于实时全额结算系统（RTGS）：每笔符合条件的支付指令会逐笔处理，结算完成后具有最终性。CHIPS 则由 The Clearing House 运营，是私营部门的高价值美元清算与结算系统，使用持续结算和流动性节约机制处理参与机构间的付款。两者都服务于金融机构及其客户的高价值美元付款，但运营方与结算机制不同。[Federal Reserve：Fedwire Funds Services](https://www.federalreserve.gov/paymentsystems/fedfunds_about.htm)；[The Clearing House：CHIPS](https://www.theclearinghouse.org/payment-systems/CHIPS)

## Fedwire 是什么

Fedwire Funds Service 是美联储银行运营的支付服务。参与机构可以通过 Fedwire 代表自己或客户发送、接收资金转账。美联储将其描述为实时全额结算：在支付指令被接受后，相关参与机构之间逐笔完成结算，而不是等待一批指令汇总后再作净额处理。

联储账户中的机构间资金转移具有重要的结算最终性。美联储说明，Fedwire 处理完成的付款具有即时、最终且不可撤销的特征。这里的“最终”描述的是系统结算结果，不代表付款人填错资料后绝对无法发起银行调查或退回请求；若发现错误，应尽快联系汇出银行，是否能追回取决于交易状态和参与机构的处理。

Fedwire 适用于金融机构之间的高价值、时间敏感付款，也可处理银行客户的商业付款。个人或企业通常不会直接登录 Fedwire，而是从本行网银、企业财资系统或银行柜台提交指令，由银行作为参与机构或通过对应关系处理。

## CHIPS 是什么

CHIPS（Clearing House Interbank Payments System）是 The Clearing House 运营的高价值美元支付系统。它用于金融机构之间的美元清算与结算，也支持国内和跨境美元付款链路。银行使用 CHIPS 向其他参与机构转移美元资金，并可以代表商业、机构或企业客户处理付款。

CHIPS 的特点之一是流动性节约机制。系统持续评估参与机构之间的付款指令，并在规则和可用资金条件允许时匹配或抵销相互付款，以减少完成大额付款所需的流动性。它不是简单地把付款全部推迟到日终再结算；付款何时被释放和结算，要看系统规则、参与方资金状况及其付款处理安排。The Clearing House 说明，CHIPS 支持持续日内结算，并在结算完成后提供最终性。

CHIPS 主要供金融机构参与，不意味着任何消费者可以在银行表单中手动选择“走 CHIPS”。收款行可能是参与机构，也可能通过对应银行接收美元付款。客户可向自己的银行询问付款经过的网络或代理行，但银行未必会在普通收据上列出完整的银行间路径。

## Fedwire 与 CHIPS 的主要区别

| 比较项 | Fedwire Funds Service | CHIPS |
| --- | --- | --- |
| 运营方 | 美国联邦储备银行 | The Clearing House（私营支付系统运营方） |
| 货币与用途 | 美国美元支付，面向金融机构及其客户 | 高价值美元支付，支持国内和跨境付款链路 |
| 典型结算方式 | RTGS，支付指令逐笔、实时全额结算 | 持续结算，并通过流动性节约机制提高资金使用效率 |
| 结算完成后的最终性 | 联储说明，处理完成的 Fedwire 付款具有最终性且不可撤销 | CHIPS 说明，释放并结算后的付款具有最终性 |
| 普通客户怎样接触 | 通过银行或支付服务商发起付款 | 通过银行或支付服务商发起付款 |

这张表比较系统的总体设计，并不表示每笔客户汇款一定由其中一个系统直接处理，也不构成到账速度、费用或成功率保证。付款链路还可能包含汇出行、代理行、收款行、其他清算安排和合规检查。

## 跨境美元汇款一定会走 CHIPS 吗

不一定。跨境美元汇款可能通过不同代理行关系和结算安排处理。某些银行可能使用 CHIPS，某些付款可能经过 Fedwire 或其他银行间路径，也可能存在更复杂的多段处理。客户选择美元作为币种，并不能单独推断底层网络。

如果汇款表单或银行客服提到“wire”，该词可能泛指电汇服务，不一定告诉你具体的清算系统。Fedwire 与 ACH 也不是同一个概念：ACH 是美国的电子转账网络，常用于工资、账单和账户转账等场景；Fedwire 与 CHIPS 则服务于金融机构间的大额美元支付。汇款资料字段中的 routing number 用途也需按付款类型确认，可参阅[ACH Routing Number 与 Wire Routing Number 填写指南](/posts/中文5/ach-routing-number-vs-wire-routing-number-us-transfer-guide/)。

## 汇款延迟或信息填错时怎么处理

### 先确认汇出行的交易状态

查看银行显示的是已提交、已受理、处理中、已发送还是退回。不要把“已发起”当成收款账户已经入账。银行可能使用自己的状态名称，可联系汇出行询问该状态对应的具体处理步骤。

### 核对受益人资料与美元付款指示

对照收款银行提供的正式指示，检查受益人名称、账号或 IBAN、银行识别信息、付款币种和金额。如果付款链路涉及代理行，确认指示中哪些字段属于收款行、哪些字段属于中间行；不要仅依据搜索结果或旧发票自行补填。

### 保存参考号并请银行追踪

准备汇款日期、金额、币种、收款资料和银行参考号。若银行提供 UETR，可询问能否用于跨境付款追踪。付款追踪可以帮助银行查明链路状态，但不等于收款人已入账；需要更完整的查询顺序，可参考[国际电汇 UETR、MT103 与银行参考号指南](/posts/中文5/international-wire-transfer-uetr-mt103-bank-reference-tracking-guide/)。

### 发现误付后立即联系银行

Fedwire 和 CHIPS 的结算最终性意味着已完成的机构间结算不能简单当作尚未发生的付款撤销。发现账号或金额错误时，应立即联系汇出银行询问调查、止付或退回请求的可行性。银行可以尝试联系相关机构，但收款方或银行未必能够退回资金，不要在未确认原交易状态时重复付款。

## 常见问题

**Fedwire 与 CHIPS 哪个更快？**  
不能仅凭系统名称给所有付款排序。Fedwire 的系统设计是实时逐笔结算；CHIPS 采用持续结算与流动性节约机制。客户看到的到账时间还取决于银行截止时间、审核、收款行处理和具体付款状态。

**个人可以直接使用 Fedwire 或 CHIPS 吗？**  
通常由银行等参与机构接入系统，再为客户处理付款。个人或企业一般通过自己的银行提交电汇指令，不直接作为系统参与机构操作。

**美元国际汇款会显示 Fedwire 或 CHIPS 吗？**  
有些银行可以说明实际路径或对应代理行，有些客户回单只展示自有参考号。可联系汇出行询问付款网络、银行间处理状态和可提供的追踪资料。

**Fedwire 结算后还能追回吗？**  
结算的最终性不等于银行完全不能接受调查或转达退回请求，但追回不是保证。发生错误应尽快联系汇出行，由其按交易状态和相关银行流程处理。

**Fedwire、CHIPS 与 SWIFT 是一回事吗？**  
不是。SWIFT 主要提供金融机构间的消息网络与标准；Fedwire 和 CHIPS 是支付清算与结算系统。某笔付款可能涉及消息传递和资金结算的不同基础设施。关于客户付款消息与银行间资金覆盖关系，另见[SWIFT Serial 与 Cover Payment 指南](/posts/中文5/swift-serial-vs-cover-payment-mt103-mt202-cov-guide/)。

## 总结

Fedwire 和 CHIPS 都参与美国高价值美元支付，但 Fedwire 由联储运营，采用实时全额结算；CHIPS 由 The Clearing House 运营，通过持续结算与流动性节约机制处理金融机构间付款。客户通常通过银行发起转账，不能仅凭美元币种、wire 字段或汇款回单推断具体网络。

汇款前使用收款银行的正式资料，汇款后保存参考号；若延迟或资料错误，及时让汇出银行核实状态与处理路径。本文仅作一般知识分享，不构成银行业务或金融建议。各银行的服务、路径和费用可能不同，请以相关银行当前说明为准。

## 参考资料

- [Federal Reserve：Fedwire Funds Services](https://www.federalreserve.gov/paymentsystems/fedfunds_about.htm)
- [The Clearing House：CHIPS](https://www.theclearinghouse.org/payment-systems/CHIPS)
- [Federal Reserve Financial Services：Fedwire Funds Service Product Sheet](https://www.frbservices.org/binaries/content/assets/crsocms/financial-services/wires/funds.pdf)
