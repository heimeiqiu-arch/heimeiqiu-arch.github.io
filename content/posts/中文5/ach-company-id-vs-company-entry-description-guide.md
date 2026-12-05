---
title: "ACH Company ID 和 Entry Description 有什么区别？扣款字段指南"
date: 2026-12-05T16:00:00+08:00
slug: "ach-company-id-vs-company-entry-description-guide"
description: "解释 ACH 批次记录中的 Company Identification 与 Company Entry Description 字段，说明它们如何标识发起方、描述付款用途及核对银行账单。"
tags:
  - "ACH Company ID"
  - "Company Entry Description"
  - "ACH 批次记录"
  - "ACH 扣款识别"
  - "ACH PAYROLL PURCHASE"
draft: false
categories:
  - "跨境支付"
---

在美国银行账户的 ACH 记录或企业付款文件中，可能会出现 Company ID、Company Identification、Company Entry Description、PAYROLL 或 PURCHASE 等名称。它们看起来都与“识别付款方”有关，但承担的作用不同：Company Identification 用于识别 ACH 发起方；Company Entry Description 则描述这批交易的用途。

Nacha 的 ACH 文件布局将这两个字段放在 Company/Batch Header（公司/批次头记录）的不同位置：Company Identification 位于记录第 41–50 位，由 ODFI 分配，用于标识 Originator；Company Entry Description 位于第 54–63 位，最多 10 个字符，由 Originator 提供交易用途说明。消费者在银行 App 看到的账单描述可能经过银行展示处理，不一定原样显示整个文件字段。[Nacha ACH Guide for Developers：ACH File Details](https://achdevguide.nacha.org/index.php/ach-file-details)；[Nacha：Company Entry Descriptions 规则说明](https://www.nacha.org/rules/risk-management-topics-company-entry-descriptions)

## Company Identification（Company ID）是什么

Company Identification 是 ACH 批次记录中的发起方识别字段。Nacha 的文件布局说明其长度为 10 个字符，由 ODFI（发起存款金融机构）分配，用于识别 Originator。这个字段属于网络记录数据，不等同于消费者在商户网站上看到的品牌名称、发票上的企业税号、账户号码或商户类别代码。

同一家商户的账单显示名、银行账户主体名称、支付服务商名称和 ACH Company ID 可能不完全相同，因为它们用于不同系统和处理环节。若扣款看起来陌生，不能仅凭 Company ID 不认识就断定交易未授权；应结合账单描述、交易日期、订阅、订单和商户提供的付款说明核对。

Company ID 主要服务于 ACH 文件和参与机构的处理，并不保证所有银行 App 都会把它完整显示给账户持有人。如果消费者需要查明扣款来源，可联系账户银行索取可提供的 ACH 详情，并询问如何联系相关发起方。

## Company Entry Description 是什么

Company Entry Description 是批次头记录中的用途描述字段，最多 10 个字符。一般由 Originator 设定，例如工资、保险费或其他付款用途；特定类别的 ACH 付款则可能要求使用规则规定的标准描述。它描述交易目的，不是发起方的唯一识别号码。

同一批次里的交易共享批次层面的字段，因此 ACH 系统会依据 SEC Code、有效入账日期、Company ID、批次描述等信息对交易进行分批。不同交易用途、日期或发起方信息可能需要建立不同批次。企业不能把 Entry Description 当作每笔交易都可任意改变的长文本备注；发起方应按照 ODFI 的文件格式和 Nacha 适用规则提交。

如果收款银行的账单只显示缩写或被截断的内容，消费者看到的文本也不一定与 ACH 文件中的 Description 完全一致。银行可能用自身的账单展示规则处理字段，具体显示样式应询问开户银行。

## 2026 年生效的 PAYROLL 与 PURCHASE 标准描述

Nacha 说明，PAYROLL 和 PURCHASE 两项标准 Company Entry Description 要求已于 **2026 年 3 月 20 日生效**。截至本文日期，这些规则已进入生效阶段；适用范围取决于交易类型和授权场景，不是所有 ACH 付款都必须使用其中一个描述。

- **PAYROLL**：适用于向消费者账户支付工资、薪金及类似就业报酬的 PPD credit。Nacha 将小费、奖金、佣金等列为例子。标准化描述旨在帮助接收行识别账户收到的工资类 ACH credit，可用于其监测和反欺诈流程。
- **PURCHASE**：适用于消费者在线购买有形商品的特定 ACH debit 场景，通常使用 WEB debit SEC Code；规则也涵盖首次在线授权的重复购买，并规定在特定 standing authorization 场景下可使用 TEL SEC Code。
- **服务订阅或数字服务**：不能只因为客户在网站上付款就自动归为 PURCHASE。Nacha 对该类描述限定了在线购买商品的定义；服务、软件订阅与商品购买应根据实际交易和规则判断。

Nacha 也说明，RDFI（接收存款金融机构）可自行决定是否利用这些描述做交易监测，并无义务仅凭字段内容采取行动；ODFI 也没有义务核验 Originator 是否正确使用 PURCHASE 描述。Company Entry Description 可以辅助识别用途，但不能单独证明授权真实、商品已交付或交易合规。

## 两个字段有什么区别

| 字段 | ACH 文件位置 | 主要作用 | 字符限制 | 示例或特点 |
| --- | --- | --- | --- | --- |
| Company Identification | Company/Batch Header 第 41–50 位 | 标识 Originator，由 ODFI 分配 | 10 字符 | 发起方的 ACH 识别值 |
| Company Entry Description | Company/Batch Header 第 54–63 位 | 向 Receiver 描述交易用途 | 最多 10 字符 | 例如 PAYROLL、PURCHASE 或其他适用描述 |

两者都不等于银行路由号码（routing number）。Company ID 标识 ACH Originator；routing number 用于识别网络中的金融机构和付款路径。RDFI 与 ODFI 的角色区别可参考[ACH 发起行 ODFI 与接收行 RDFI 说明](/posts/中文5/ach-odfi-rdfi-originating-receiving-bank-roles-guide/)。

## 消费者遇到陌生 ACH 扣款怎么办

1. **查看交易日期、金额和完整账单信息。** 对照最近的订单、工资、保险、订阅或授权记录；关注商户法定名称、支付服务商和银行账单显示名可能不同。
2. **询问银行能否提供 ACH 记录详情。** 可以询问账单中的 Company ID、Company Entry Description、SEC Code、ACH 追踪号或 Originator 信息是否可查询。银行可提供哪些字段会因服务和隐私规则而不同。
3. **联系商户核实付款用途。** 使用以前已知的官网或合同中的联系方式确认订单、授权或订阅，避免只回拨可疑邮件里新提供的电话号码。
4. **若仍认为交易未经授权，尽快联系账户银行。** 说明事实并询问争议流程、所需声明和时限。不要仅根据 Description 判断 R10/R11 代码；有关两类退回原因区别，可参阅[ACH 退回代码 R10 与 R11 说明](/posts/中文5/ach-return-codes-r10-r11-unauthorized-vs-error-guide/)。

## 企业发起方的核对清单

- 确认 Company ID 由合作 ODFI 分配，并在交易批次中正确使用。
- 根据实际付款用途设置 Company Entry Description，限制在标准允许的字符数和字符集内。
- 对适用 PAYROLL 或 PURCHASE 的交易，确认系统已采用生效规则要求的标准描述。
- 让不同用途、SEC 类型或有效日期的批次按服务商规则正确分组。
- 以银行文件回执和接收方实际展示为准测试账单标识，不要假设内部商户名会逐字符显示。
- 保留授权、交易用途、批次与订单之间的对应关系，以便处理退回、客户查询和银行核查。

ACH 的 PPD、CCD、WEB、TEL 等 SEC Code 会描述交易类别，不是 Company ID 或 Entry Description。关于 SEC 类型及其场景，可继续阅读[ACH PPD、CCD、WEB 与 TEL 代码指南](/posts/中文5/ach-sec-codes-ppd-ccd-web-tel-entry-types-guide/)。

## 常见问题

**Company ID 是银行账号吗？**  
不是。它是 ACH 批次头记录中识别 Originator 的字段，由 ODFI 分配；银行账号和 routing number 用于其他不同用途。

**Company Entry Description 是银行账单显示的商户名吗？**  
不一定。它是批次头记录中的用途描述；银行账单可能截取、重排或按自己的格式显示。需要确认时，可向银行询问可用 ACH 记录详情。

**PAYROLL 表示款项一定来自我的雇主吗？**  
它是交易用途描述要求，不是关于收款人就业身份的保证。Nacha 指出该描述用于识别补偿类付款的风险监测，不构成对 Receiver 雇佣状态的陈述或保证。

**PURCHASE 是否适用于所有网上付款？**  
不适用所有线上付款。Nacha 对该描述的规则限定为消费者在线购买有形商品的特定 ACH 借记场景；服务或数字订阅不能只因在线完成就自动归入该类别。

**如果 Description 不认识，就说明扣款未经授权吗？**  
不能单独这样判断。描述可能是简写或由支付服务商生成。应先核对订单与授权记录；仍有疑问时，向银行如实说明并询问争议流程。


由于 Company Entry Description 最多只有 10 个字符，它适合承载简短的用途标签，不适合放入客户姓名、完整账号、卡号、验证码或订单敏感信息。若企业需要发送较长的发票编号或订单说明，应使用银行和 ACH 文件规范支持的其他字段，并确认收款银行能够展示该信息。不要把自由文本用途描述误当成安全的私密备注渠道。

## 总结

ACH Company Identification 与 Company Entry Description 都位于批次头记录，但作用不同：Company ID 标识 Originator，Entry Description 描述付款用途。2026 年 3 月 20 日起，适用的工资和消费者电商商品购买交易需使用 PAYROLL 或 PURCHASE 标准描述。

账单描述可以帮助识别交易，却不是授权或商品交付证明。消费者应结合银行记录和商户资料核对；企业发起方则应按 ODFI 文件规格和 Nacha 规则提交字段。本文仅作一般知识分享，不构成法律、会计或银行业务建议；具体适用范围以当前 Nacha 规则和合作银行说明为准。

## 参考资料

- [Nacha ACH Guide for Developers：ACH File Details](https://achdevguide.nacha.org/index.php/ach-file-details)
- [Nacha：Company Entry Descriptions 规则与常见问题](https://www.nacha.org/rules/risk-management-topics-company-entry-descriptions)
- [Federal Reserve：ACH 缩写和术语表](https://www.frbservices.org/resources/resource-centers/business-banking-toolbox/glossary-acronyms-definitions/)
