def calculate_shipping(cart_total: float, is_vip: bool = False) -> float:
    if cart_total < 0:
        raise ValueError("Cart total cannot be negative")
    if is_vip or cart_total >= 100.0:
        return 0.0
    return 7.99
