# CBPayments 跨境支付知识分享 (`heimeiqiu-arch.github.io`)

整理跨境支付公开费率与实操流程的中文知识站，仅发布 8 篇精选文章。本站不提供金融咨询、开卡、充值或代收款服务。

- 站点：https://heimeiqiu-arch.github.io/
- Sitemap：https://heimeiqiu-arch.github.io/sitemap.xml
- llms.txt：https://heimeiqiu-arch.github.io/llms.txt

## 精选文章

- [Airwallex 商业卡交易被拒怎么办？检查币种余额、3DS 与卡片限制](https://heimeiqiu-arch.github.io/posts/%E4%B8%AD%E6%96%872/airwallex-card-transaction-declined-guide/): Airwallex 商业卡线上或线下付款失败时，先在控制台读取交易状态与拒绝代码，再依次核对交易币种可用余额、预授权占用、卡片与商户类别限制、3D Secure 验证及账实差异，避免重复提交扣款。
- [PayPal 付款被拒怎么办？银行卡、账户限制与 Pending 状态排查](https://heimeiqiu-arch.github.io/posts/%E4%B8%AD%E6%96%873/paypal-payment-declined-buyer-account-card-fix-guide/): PayPal 结账出现付款被拒、无法使用当前付款方式或交易状态异常时，先核对 Activity 与商家订单状态，再按发卡行授权、Wallet 卡片验证、账户限制与收款人异常逐项排查，避免重复扣款。
- [TikTok Ads 充值或扣款失败怎么办？2026 付款排查步骤](https://heimeiqiu-arch.github.io/posts/%E4%B8%AD%E6%96%87/tiktok-ads-payment-failure-troubleshooting/): TikTok Ads Manager 添加付款方式、手动充值或自动扣款失败时，先判定失败环节，再按账单地区与币种、资金状态、卡片资料、浏览器 3D Secure 验证及银行授权顺序核对，避免重复扣款。
- [Google Ads 已付款但余额没更新？到账查询、延迟排查与对账指南](https://heimeiqiu-arch.github.io/posts/%E4%B8%AD%E6%96%87/google-ads-payment-not-reflected-in-account/): 银行显示扣款但 Google Ads 余额或发票状态未更新时，需分开核对银行入账状态、付款方式处理周期与目标客户编号。说明 Billing Summary 查询顺序、各类延迟处置步骤、支持凭证与防重复付款做法。
- [海外网站退款为什么没有原路到账？退款链路与排查指南](https://heimeiqiu-arch.github.io/posts/%E4%B8%AD%E6%96%87/overseas-website-refund-not-received/): 海外商家显示退款成功但银行卡未入账时，需先核对退款是否提交清算、原交易处于 Pending 还是已入账状态，以及外币汇率与原卡失效的影响。提供分步排查流程、双方沟通分工与凭证清单。
- [英、加、澳、欧虚拟卡支付规则对比：币种结算、SCA 认证、邮编 AVS 与 BIN 选型](https://heimeiqiu-arch.github.io/posts/%E4%B8%AD%E6%96%87/uk-canada-australia-europe-virtual-card-payment-rules/): 对比英国、加拿大、澳大利亚与欧洲 EEA 地区虚拟信用卡和借记卡的受理规则，聚焦 GBP/CAD/AUD/EUR 计价结算、PSD2/SCA 与 3DS 验证机制、邮编 AVS 校验字段、BIN 属性门槛及多币种卡选型顺
- [新加坡与香港 Zero FX 多币种卡跨境省费实务：汇率点差、DCC 与账单核对](https://heimeiqiu-arch.github.io/posts/%E4%B8%AD%E6%96%87/singapore-hong-kong-zero-fx-multi-currency-card-guide/): 拆解新加坡和香港零外币交易费（Zero FX）及多币种虚拟卡/借记卡的真实扣款链路，核对银行 FX Fee、卡组织基准汇率、跨境本币费、周末加价与 DCC 转换，提供可执行的账单排查表与账户选型核对清单。
- [免费即时虚拟借记卡与电子借记卡全解：支票直连与预充值流程、费用排查及 ATM 边界](https://heimeiqiu-arch.github.io/posts/%E4%B8%AD%E6%96%87/instant-free-virtual-debit-card-electronic-debit-guide/): 拆解免费即时虚拟借记卡与电子借记卡的底层账本差异，对比支票账户直连型与预充值型的开通流程、真实收费核对项（开卡费、充值费、月费、闲置费、FX 费），以及线上扣款、移动钱包与 ATM 取现的使用边界。

> 其余文章源文件保留在 `content/posts/`，已设为 `draft: true`，不会生成页面。
