"""业务字段校验示例；调用此函数前必须先用 SDK 完成支付宝通知验签。"""
from decimal import Decimal

def validate_paid_notification(params: dict, expected_order: dict) -> bool:
    # 注意：此函数不做签名验签，不能替代 SDK 的验签步骤。
    if params.get("app_id") != expected_order["app_id"]:
        return False
    if params.get("out_trade_no") != expected_order["out_trade_no"]:
        return False
    try:
        actual = Decimal(str(params.get("total_amount")))
        expected = Decimal(str(expected_order["total_amount"]))
    except Exception:
        return False
    if actual != expected:
        return False
    return params.get("trade_status") in {"TRADE_SUCCESS", "TRADE_FINISHED"}
