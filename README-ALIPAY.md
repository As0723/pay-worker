# 支付宝开发资料库

本仓库集中保存支付宝开放平台接入笔记、官方入口、流程清单、代码模板和排错记录。不是支付宝官网的完整镜像：官方页面、SDK、图片和示例可能有不同版权与再分发条件，因此采用官方链接 + 自行整理摘要 + 自编代码模板。仅复制明确允许再分发的材料，并保留许可。

## 官方入口
- 开放平台：https://open.alipay.com/
- 文档中心：https://opendocs.alipay.com/home
- API 文档：https://opendocs.alipay.com/apis
- 支持中心：https://open.alipay.com/support/supportCenter.htm

## 专题
- [总索引](docs/alipay/00-index.md)
- [平台与接入流程](docs/alipay/01-platform-overview.md)
- [密钥、签名与验签](docs/alipay/02-keys-signature.md)
- [支付产品流程](docs/alipay/03-payment-flows.md)
- [小程序支付](docs/alipay/04-mini-program.md)
- [通知、查单与退款](docs/alipay/05-notifications-refunds.md)
- [沙箱与上线](docs/alipay/06-sandbox-release.md)
- [安全规范](docs/alipay/07-security.md)
- [Python 接入](docs/alipay/08-python-integration.md)
- [故障排查](docs/alipay/09-troubleshooting.md)
- [来源与许可](docs/alipay/10-source-register.md)

## 私密信息填写原则
凡是需要填写 APPID、应用私钥、支付宝公钥/证书路径、商户信息、通知地址或令牌的位置，均用中文注释标明用途、获取位置和填写方式。公开仓库只保留空值和说明，不放真实密钥。