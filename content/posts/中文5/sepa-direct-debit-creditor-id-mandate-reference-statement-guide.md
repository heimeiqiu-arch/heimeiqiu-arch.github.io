---
title: "SEPA 扣款账单里的 Creditor ID 和 Mandate Reference 是什么？"
date: 2026-12-05T15:28:00+08:00
slug: "sepa-direct-debit-creditor-id-mandate-reference-statement-guide"
description: "解释 SEPA 直接借记账单中的 Creditor Identifier 和 Unique Mandate Reference 如何识别收款方与扣款授权，并说明遇到陌生扣款时的核对步骤。"
tags:
  - "SEPA Creditor Identifier"
  - "Unique Mandate Reference"
  - "SEPA 直接借记账单"
  - "SEPA mandate"
  - "陌生银行扣款"
draft: false
categories:
  - "跨境支付"
---

银行流水中出现一笔 SEPA 直接借记时，账单可能列出 Creditor Identifier（收款方标识）、Unique Mandate Reference（唯一授权编号）或 SEPA Mandate ID。消费者可能想知道：这串号码代表什么？它和发票编号、客户号或 IBAN 是不是一回事？

欧洲支付委员会（EPC）说明，SEPA 直接借记的授权可以通过 Creditor Identifier 与 Unique Mandate Reference 的组合追溯到收款方及其授权记录。它们帮助识别谁发起扣款、关联哪一份 mandate，但不是银行账号、付款金额或退款状态。[EPC：SEPA Direct Debit 方案说明](https://www.europeanpaymentscouncil.eu/what-we-do/sepa-direct-debit)；[EPC：SEPA Direct Debit Core Customer-to-PSP 实施指南](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2023-11/EPC130-08%20SDD%20Core%20C2PSP%20IG%202023%20V1.1.pdf)

## Creditor Identifier 是什么

Creditor Identifier（Creditor ID，收款方标识）是 SEPA 方案用于识别发起直接借记的收款方的标识。EPC 的实施指南说明，该标识用于识别方案中的收款方，且应保持稳定，以便付款方及其银行在退款、投诉或检查授权时找到相应收款方。

收款方可以是公司、协会或承担收款方角色的个人。某个收款方可能根据业务安排使用多个标识；号码的结构和发行方式会涉及国家及相关金融机构规则。用户应以自己的银行账单和商户授权文件为准，不要依照网上的格式示例推断某个号码真实属于哪家企业。

## Unique Mandate Reference 是什么

Unique Mandate Reference（UMR，唯一授权参考编号）用于在某个收款方之下识别付款人签署的具体 mandate。EPC Rulebook 说明，某个 Creditor 下每份 mandate 都需有唯一参考编号，并与 Creditor Identifier 一起用于识别授权记录。

UMR 可以由收款方按照其业务系统生成；它不一定等于订单号、发票编号、账户号或消费者在商户网站看到的客户 ID。若用户更换套餐、更新银行卡或重新签署授权，商户可能按自己的流程使用新的参考编号；如何变更或沿用，应以商户和银行处理记录为准。

## 两个标识如何一起帮助识别 SEPA 扣款

可以将它们理解为一组核对信息：

- **Creditor Identifier**：说明哪一收款方在 SEPA 方案中发起扣款。
- **Unique Mandate Reference**：帮助该收款方与付款方识别对应的扣款授权记录。
- **交易金额、日期和账单描述**：帮助把本次扣款与发票、订单、周期或合同关联。

EPC 表示，Creditor Identifier 与 Unique Mandate Reference 的组合可帮助追溯某一收款方的 mandate 和扣款记录。但实际银行 App 或对账单不一定显示全部字段；有些机构可能只展示商户名称、参考信息或缩短后的描述。若只看到一串标识，向银行询问该交易可提供哪些 SEPA 付款信息，再联系商户核对。

## 标识与 SEPA 付款币种、账户号码的关系

EPC 说明，SEPA 直接借记交易以欧元进行；符合 SEPA 区域条件的银行账户可以持有其他 SEPA 货币，但实际扣款与账户币种转换需按银行产品处理。Creditor Identifier 和 Mandate Reference 仍是收款方与授权识别信息，不会告诉用户交易汇率、费用或银行账号。

若银行流水显示的金额与商户发票不同，先核对扣款币种、账户记账币种、交易状态和银行费用，再询问银行是否进行了货币转换。可参阅[SEPA 直接借记方案说明](https://www.europeanpaymentscouncil.eu/what-we-do/sepa-direct-debit)及自己的账户价目表，不要只凭授权编号判断金额差异原因。

## 这两个标识不代表什么

**不是 IBAN 或 BIC。** IBAN 用于识别符合该标准的账户，BIC 用于识别金融机构或相关组织；Creditor ID 与 UMR 用于识别 SEPA 直接借记的收款方和授权记录。

**不是扣款授权书本身。** 账单上的编号有助于识别 mandate，但不能替代商户应持有的授权记录或付款人同意。用户需要查看自己是否曾经同意该商户按约定扣款。

**不是发票或客户号码。** 商户可能把这些编号用于内部关联，但 SEPA 规则中的字段目的与商户自定义订单号不一定相同。联系商户时可同时提供账单日期、金额、Creditor ID 和 UMR，帮助其查找记录。

**不能单独证明扣款正确或错误。** 一个格式正确的标识不证明付款人认识该商户、授权仍有效或收费金额符合合同。还需要核对交易、发票、mandate、周期及服务状态。

## 遇到陌生的 SEPA 直接借记时如何核对

1. **确认交易类型和状态。** 查看银行流水是否明确标记为 SEPA Direct Debit，区分待处理、已入账、退款或退回记录。
2. **记下可见的付款信息。** 记录收款方名称、Creditor Identifier、Mandate Reference、金额、币种和日期。不要在公开论坛发布完整银行账号。
3. **检索自己的订单和授权邮件。** 对照服务名称、注册邮箱、订阅周期、发票和合同，注意账单展示名可能与产品品牌不同。
4. **通过商户官方渠道查询。** 提供扣款日期、金额及可分享的授权参考信息，请商户说明对应的服务、账期和 mandate 状态。
5. **若仍无法识别，联系付款银行。** 询问该项 SEPA 扣款的更多原始字段、可用的退回或申诉流程，以及是否有后续扣款管理选项。
6. **需要停止未来扣款时，向商户撤销授权并向银行确认。** 仅删除商户 App 或取消银行卡付款方式，可能不会自动删除银行侧的 mandate。保留取消确认和与商户的沟通记录。
7. **若认为扣款未经授权，尽快按银行流程处理。** EPC 对 Core 方案说明，已授权扣款可在扣款后八周内按方案申请退款；未经授权扣款可能涉及不同的申诉时限和资料要求。具体适用规则及法律权利应向付款银行核实。[EPC：SEPA Direct Debit Core 与退款说明](https://www.europeanpaymentscouncil.eu/what-we-do/sepa-direct-debit)

Core 与 B2B 方案的付款人资格和已授权扣款退款规则不同，企业使用前应确认自己的银行支持哪种方案；可参阅[SEPA Core 与 B2B 直接借记差异说明](/posts/中文5/sepa-core-vs-b2b-direct-debit-refund-payer-eligibility-guide/)。如果要先了解直接借记与由付款人发起的 SEPA 转账区别，可阅读[SEPA SCT 与 SDD 付款方式说明](/posts/中文5/sepa-credit-transfer-vs-direct-debit-sct-sdd-guide/)。

## 企业和收款方如何管理这些编号

收款方应确保 mandate 记录能通过 Creditor Identifier 与 Unique Mandate Reference 找回，并把 mandate 与付款人、账户、收费授权和交易记录正确关联。发起扣款时应传递相应标识，维护账单描述和客户服务流程，以便付款人和银行能够核对扣款。

如果同一客户在不同产品或业务线使用不同 mandate，企业应确保编号管理方式符合适用 EPC 规则和银行接入规范，避免重复使用导致授权记录无法区分。授权撤销、修改、重新签署和退款也应保留记录。

银行和支付服务商可能会以不同界面字段展示 SEPA 付款信息。企业应向自己的 PSP 核实哪些字段会传递给付款行、哪些可在账单或退款流程中查询。不要承诺每个付款人都能在移动银行页面看到完整 Creditor ID 或 UMR。

## 常见问题

**Creditor Identifier 是银行的 BIC 吗？**  
不是。BIC 主要识别银行或相关机构；Creditor Identifier 用于 SEPA 直接借记方案中识别收款方。

**Mandate Reference 是发票编号吗？**  
不一定。它是识别收款方下某份 mandate 的参考编号。商户可能另有订单号、发票号和客户号。

**银行流水没有显示 UMR，是否表示没有授权？**  
不能据此判断。银行界面展示哪些字段会因机构而异。可以向银行询问该笔 SEPA 记录的可用信息，并让商户核实对应授权。

**取消订阅后还需要取消 SEPA mandate 吗？**  
应同时确认商户账户的服务状态和付款授权状态。不同商户的取消流程不同；若不确定，向商户及银行确认是否还会有未来扣款。

**Core 和 B2B 的 mandate 编号是不同概念吗？**  
两种方案都涉及 mandate 与收款方标识，但适用资格、银行核验和退款规则不同。应依据具体方案的 Rulebook 和银行要求管理授权。

## 总结

Creditor Identifier 识别 SEPA 直接借记的收款方，Unique Mandate Reference 在该收款方下识别一份具体的扣款授权。两者组合有助于追踪收款方和授权，但不等于 IBAN、发票编号、付款授权书或扣款正确性的证明。

持卡或银行账户持有人遇到陌生扣款时，应记录可见字段，核对订单和 mandate，再向商户与银行查询；收款方则应维护能追溯的授权记录和编号。本文为一般知识分享，不构成金融、法律或 SEPA 合规意见。字段展示、付款流程和退款权利会因银行、方案、地区与适用法律而异，请以 EPC 当前 Rulebook、银行和商户的正式说明为准。

## 参考资料

- [EPC：SEPA Direct Debit 方案说明](https://www.europeanpaymentscouncil.eu/what-we-do/sepa-direct-debit)
- [EPC：SEPA Direct Debit Core Customer-to-PSP 实施指南](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2023-11/EPC130-08%20SDD%20Core%20C2PSP%20IG%202023%20V1.1.pdf)
- [EPC：2021 SEPA Direct Debit Core Rulebook](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2022-05/EPC016-06%202021%20SDD%20Core%20Rulebook%20version%201.2_0.pdf)
