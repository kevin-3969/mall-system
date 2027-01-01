"""优惠券计算模块（骨架）。"""

# 折扣券默认折扣率（9 折）
DEFAULT_DISCOUNT_RATE = 0.9


def apply_discount(price, rate=DEFAULT_DISCOUNT_RATE):
    """折扣券：返回折后价，保留两位小数。"""
    return max(round(price * rate, 2), 0.01)
