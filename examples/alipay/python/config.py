"""支付宝服务端配置骨架；真实凭据只从服务器私密环境变量读取。"""
import os
from dataclasses import dataclass

@dataclass(frozen=True)
class AlipayConfig:
    app_id: str
    gateway: str
    app_private_key_path: str
    alipay_public_key_path: str
    notify_url: str
    return_url: str
    environment: str

def load_config() -> AlipayConfig:
    # 【需填写：在服务器私密环境变量中设置 ALIPAY_APP_ID，值来自开放平台应用详情】
    required = ("ALIPAY_APP_ID", "ALIPAY_APP_PRIVATE_KEY_PATH",
                "ALIPAY_PUBLIC_KEY_PATH", "ALIPAY_NOTIFY_URL")
    missing = [key for key in required if not os.getenv(key)]
    if missing:
        raise RuntimeError("Missing environment variables: " + ", ".join(missing))
    # 【需填写：ALIPAY_ENV 设为 sandbox 或 production】
    env = os.getenv("ALIPAY_ENV", "sandbox")
    if env not in {"sandbox", "production"}:
        raise RuntimeError("ALIPAY_ENV must be sandbox or production")
    return AlipayConfig(
        app_id=os.environ["ALIPAY_APP_ID"],
        # 【需填写：按官方当前环境和产品文档配置网关地址】
        gateway=os.getenv("ALIPAY_GATEWAY", "https://openapi.alipay.com/gateway.do"),
        # 【需填写：服务器私密磁盘上的应用私钥文件路径；不要写私钥内容】
        app_private_key_path=os.environ["ALIPAY_APP_PRIVATE_KEY_PATH"],
        # 【需填写：服务器私密磁盘上的支付宝公钥文件路径，或按证书模式改为证书配置】
        alipay_public_key_path=os.environ["ALIPAY_PUBLIC_KEY_PATH"],
        # 【需填写：公网 HTTPS 异步通知接口 URL】
        notify_url=os.environ["ALIPAY_NOTIFY_URL"],
        # 【可选填写：支付完成后的浏览器回跳 URL】
        return_url=os.getenv("ALIPAY_RETURN_URL", ""),
        environment=env,
    )
