"""优惠券计算模块：满减券、折扣券与叠加校验。"""

import os
from dataclasses import dataclass

# 优惠券服务接口密钥从环境变量读取，禁止硬编码提交到仓库
API_KEY = os.environ.get("COUPON_API_KEY", "")


@dataclass
class Coupon:
    """优惠券。

    kind: "full_reduction" 满减券 / "discount" 折扣券
    """
    name: str
    kind: str
    threshold: float = 0.0   # 满减门槛（元）
    reduction: float = 0.0   # 满减金额（元）
    rate: float = 1.0        # 折扣率，0.8 表示 8 折


def check_api_key(key: str) -> bool:
    """校验调用方传入的优惠券服务密钥。"""
    return bool(API_KEY) and key == API_KEY


def apply_full_reduction(price: float, coupon: Coupon) -> float:
    """满减券：订单金额达到门槛时减去固定金额。"""
    if price >= coupon.threshold:
        return round(price - coupon.reduction, 2)
    return round(price, 2)


def apply_discount(price: float, coupon: Coupon) -> float:
    """折扣券：按折扣率计算折后价，保留两位小数，且不低于 0.01 元。"""
    return max(round(price * coupon.rate, 2), 0.01)


def apply_coupons(price: float, coupons: list[Coupon]) -> float:
    """叠加校验并结算：同类优惠券最多使用一张，满减券与折扣券可叠加。

    结算顺序：先满减、后折扣。
    """
    kinds = [c.kind for c in coupons]
    if len(kinds) != len(set(kinds)):
        raise ValueError("同类优惠券不能叠加使用")
    if any(k not in ("full_reduction", "discount") for k in kinds):
        raise ValueError("未知的优惠券类型")

    total = price
    for coupon in coupons:
        if coupon.kind == "full_reduction":
            total = apply_full_reduction(total, coupon)
        elif coupon.kind == "discount":
            total = apply_discount(total, coupon)
    return round(total, 2)
