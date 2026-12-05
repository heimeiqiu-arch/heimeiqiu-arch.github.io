---
title: "ACH 里的 ODFI 和 RDFI 是什么？发起行、接收行角色说明"
date: 2026-12-05T15:46:00+08:00
slug: "ach-odfi-rdfi-originating-receiving-bank-roles-guide"
description: "解释 ACH 付款中的 ODFI、RDFI、Originator、Receiver 和 ACH Operator 分别是谁，梳理工资入账、自动扣款与异常处理时的责任路径。"
tags:
  - "ODFI"
  - "RDFI"
  - "ACH 发起行"
  - "ACH 接收行"
  - "美国 ACH 转账"
draft: false
categories:
  - "跨境支付"
---

美国 ACH 转账资料里常会出现 ODFI、RDFI、Originator、Receiver 和 ACH Operator 等缩写。它们描述的是一笔 ACH 交易中不同参与方的角色，不是不同的付款产品。弄清这些角色，有助于理解工资为何由付款方发起、借记争议该联系哪家银行，以及银行账单上的退回信息从何而来。

可以先记住一条基本流程：发起方（Originator）通过发起存款金融机构（ODFI）提交 ACH 记录；ACH Operator 接收并处理记录，再将其分发给接收存款金融机构（RDFI）；RDFI 最终处理接收方（Receiver）的账户入账或扣款，或按规则退回异常记录。Nacha 对 ACH 发起流程的说明以及美联储的 ACH 词汇表均定义了这些关键参与方。[Nacha：Understanding ACH Origination](https://www.nacha.org/sites/default/files/2025-05/CMS-1159_Nacha%20Consulting%20Value%20Prop%20of%20ACH%20Origination_175_White%20paper%20%281%29.pdf)；[Federal Reserve：Glossary of Acronyms and Definitions](https://www.frbservices.org/resources/resource-centers/business-banking-toolbox/glossary-acronyms-definitions/)

## ODFI 是什么

ODFI 全称 Originating Depository Financial Institution，通常译为发起存款金融机构或 ACH 发起行。它负责把 ACH 条目从发起方或代表发起方的客户提交到 ACH 网络，并与 ACH Operator 交互。ODFI 可以代表自己的业务提交交易，也可以为企业客户、支付平台或其他发起方处理交易。

ODFI 不一定是消费者日常使用的账户银行。比如，一家订阅服务商可能通过收款服务商及其合作银行提交扣款；消费者看到的商户、服务商和实际提交 ACH 文件的 ODFI 可能是不同主体。账单显示名与银行间记录中的机构名称不完全一致时，应通过银行和商户的正式渠道核对，不要只凭一个缩写判断付款来源。

## RDFI 是什么

RDFI 全称 Receiving Depository Financial Institution，通常译为接收存款金融机构或 ACH 接收行。它接收 ACH Operator 分发的交易记录，并根据记录处理 Receiver 的账户。若是工资直接存款，RDFI 通常是员工账户所在银行；若是 ACH 自动扣款，RDFI 通常是被扣款账户所在银行。

RDFI 可能把收到的 ACH credit 记入账户，也可能按 ACH debit 指令从账户扣款。遇到账户不符、余额不足、授权争议或其他异常时，RDFI 也可能按网络规则返回相应的退回代码。美联储的词汇表将 ODFI 描述为把发起方的 ACH 付款送入网络的机构，将 RDFI 描述为代表接收方接收网络付款的机构。

## Originator 和 Receiver 是谁

**Originator（发起方）**是创建 ACH 付款条目的业务或个人，通常负责发起付款或扣款，并应具备适用的授权依据。例如，雇主可作为工资 ACH credit 的 Originator；要求从客户银行账户扣费的企业可作为 ACH debit 的 Originator。

**Receiver（接收方）**是 ACH 条目影响其账户的一方。它可能收到一笔 ACH credit，也可能被一笔 ACH debit 扣款。因此，Receiver 不一定是“收到钱的人”：在自动扣款情形中，消费者是 Receiver，但款项从其账户转出。

| 角色 | 主要职责 | 工资 ACH 入账示例 | 自动扣款示例 |
| --- | --- | --- | --- |
| Originator | 创建 ACH 条目并发起交易 | 雇主 | 订阅商户或服务提供方 |
| ODFI | 代表 Originator 将条目送入 ACH 网络 | 雇主合作银行或其 ODFI | 商户合作银行或服务链路中的 ODFI |
| ACH Operator | 接收、处理并分发条目 | FedACH 或 EPN | FedACH 或 EPN |
| RDFI | 接收条目并处理 Receiver 账户 | 员工的收款银行 | 消费者的账户银行 |
| Receiver | 账户入账或扣款所针对的人或机构 | 员工 | 持有被扣款账户的客户 |

这张表概括常见角色，不代表每笔交易的服务商结构完全一样。企业可能使用第三方服务商或 Third-Party Sender；银行、处理商和商户可能共同参与提交文件、客户服务或对账。具体角色以相关银行或服务商对该笔交易的说明为准。

## ACH Operator 在做什么

ACH Operator 是连接参与机构的网络处理环节。Nacha 的资料列举 Federal Reserve 的 FedACH 与 The Clearing House 的 EPN 作为 ACH Operator。Operator 接收来自 ODFI 的条目、执行网络处理和结算相关步骤，再把记录分发给 RDFI。它不是 Originator，也通常不是消费者可以单独联系的零售银行。

ACH 网络中的记录传输与最终账户展示并不是同一件事。银行账单是否即时显示、交易何时成为已入账状态、发生异常后怎样显示，取决于网络处理、参与银行和账户系统。不要只因某个平台显示“已提交”就认定 Receiver 银行已经入账。


## 第三方服务商与 ODFI 不是同一个角色

企业可能使用 ACH 服务商创建付款文件、传输交易数据或提供对账页面。Nacha 将执行 ACH 相关职能的组织称为 Third-Party Service Provider（TPSP）；Third-Party Sender（TPS）则是其中一种特定中介关系，通常代表与其有业务协议的 Originator，连接至 ODFI。服务商可能参与技术或文件处理，却不一定就是实际的 ODFI、RDFI 或 ACH Operator。

这一角色差异对企业核对账单、追踪退回及确认授权链路很有用。向服务商咨询时，可以分别询问谁创建了条目、由哪家 ODFI 提交、哪个账户银行作为 RDFI，以及发生退回时哪一方提供代码和后续处理。若服务商只提供自有订单编号，应同时向银行索取可以与 ACH 交易对应的日期、金额、账户尾号或追踪参考号，避免把平台内部编号误当成网络追踪号码。

账户持有人则应从可信的银行账单或银行 App 联系渠道开始查询。收到所谓“ACH 部门”来电或邮件，要求发送完整账号、网银密码、短信验证码，或让你把钱转到新账户时，应暂停操作并独立联系银行核实。银行和服务商的参与身份需要由可靠交易记录确认，不能通过对方自称的角色来验证。

## 遇到付款问题应联系谁

### 工资或退款类 ACH credit 没有到账

先向付款方（例如雇主或退款商户）确认付款日期、金额、收款账号和其提交记录，再询问它的 ODFI 或服务商是否已发送、是否收到退回。与此同时，可向收款账户所在银行确认是否有待入账或被退回的记录。付款方的提交凭证和 Receiver 银行的到账状态不是同一个证据。

### 银行账户出现不认识的 ACH debit

账户持有人通常先联系自己的账户银行，也就是该笔借记的 RDFI，报告未经授权或与授权不符的事实，并询问银行的争议程序和时限。也可联系账单中显示的商户核实订单或订阅，但不要因为曾在该商户购物就默认后续所有扣款都正确。ACH 退回代码 R10 与 R11 的含义和差别，可阅读[ACH R10 与 R11 退回原因说明](/posts/中文5/ach-return-codes-r10-r11-unauthorized-vs-error-guide/)。

### 企业提交的 ACH 被退回

企业应先从自己的银行、ODFI 或支付服务商取得完整退回代码和交易记录，再核对收款账号、授权、账户类型、交易日期及 SEC 类型。ODFI 可以协助解释提交和退回路径，但不一定能直接替代 RDFI 调查接收账户。ACH PPD、CCD、WEB、TEL 等 SEC 代码说明见[ACH 入口类别代码指南](/posts/中文5/ach-sec-codes-ppd-ccd-web-tel-entry-types-guide/)。

## 常见问题

**ODFI 就是付款人的开户银行吗？**  
不一定。ODFI 负责把 ACH 条目送入网络；付款人、商户、支付处理商和 ODFI 可能是不同主体。通过商户提交的扣款也可能由合作银行或服务商链路中的机构发起。

**RDFI 一定是收款人所在银行吗？**  
RDFI 是接收并处理相关 ACH 条目的存款机构。对 ACH credit，它通常是资金记入的账户银行；对 ACH debit，它通常是被扣款账户所在银行。

**ACH Operator 等同于 ACH 网络吗？**  
ACH Operator 承担网络中的接收、处理和分发职责。美国 ACH 网络由相关规则和处理设施共同构成；Operator 是其中的关键参与方，但不是交易双方或银行账户本身。

**商户的支付服务商就是 ODFI 吗？**  
不一定。服务商可能提供技术、文件创建或处理服务；实际 ODFI 要看交易安排。若需确认，应向交易银行或服务商索取该笔付款的参与机构说明。

**Receiver 是不是只指收款人？**  
不是。在 ACH debit 中，Receiver 的账户会被扣款；在 ACH credit 中，Receiver 的账户会收到入账。术语描述的是交易记录所针对的账户一方。

## 总结

ACH 参与方可以按“Originator 发起、ODFI 送入网络、ACH Operator 处理分发、RDFI 处理账户、Receiver 对应账户”来理解。ACH credit 的 Receiver 收到入账，ACH debit 的 Receiver 则可能被扣款。

遇到问题时，按付款方向联系正确的付款方、ODFI 或 RDFI，并保存交易日期、金额、参考号和银行说明。本文仅作一般知识分享，不构成银行业务或金融建议；具体参与方和处理时限以相关银行及服务商记录为准。

## 参考资料

- [Nacha：Understanding ACH Origination](https://www.nacha.org/sites/default/files/2025-05/CMS-1159_Nacha%20Consulting%20Value%20Prop%20of%20ACH%20Origination_175_White%20paper%20%281%29.pdf)
- [Federal Reserve：Glossary of Acronyms and Definitions](https://www.frbservices.org/resources/resource-centers/business-banking-toolbox/glossary-acronyms-definitions/)
