# Python 服务端接入支付宝

## 推荐结构
```text
server/alipay/
  config.py
  client.py
  orders.py
  notifications.py
  refunds.py
tests/
  test_notifications.py
  test_order_idempotency.py
```

优先从支付宝官方文档对应产品页下载或链接官方 SDK，并核对支持的 Python 版本、安装方式和许可证。不要因为包名相似就认定是官方 SDK；社区包需审查维护状态、依赖、签名实现和许可证。

本仓库提供 examples/alipay/python 的配置和通知校验骨架。签名、验签、接口请求应由经审核 SDK 或严格按当前官方规范实现。骨架不是可直接上线的完整支付实现。

配置文件中的 APPID、密钥文件路径、通知地址等位置已用中文注释标明填写内容。私钥内容不应粘贴到代码或公开仓库。

官方入口：https://open.alipay.com/ 、https://opendocs.alipay.com/home