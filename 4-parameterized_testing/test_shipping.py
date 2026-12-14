import pytest
from shipping import calculate_shipping


@pytest.mark.parametrize(
    "cart_total, is_vip, expected_fee",
    [
        pytest.param(45.0, False, 7.99, id="standard_cart_pays_fee"),
        pytest.param(100.0, False, 0.0, id="free_shipping_at_threshold"),
        pytest.param(150.0, False, 0.0, id="free_shipping_above_threshold"),
        pytest.param(20.0, True, 0.0, id="vip_gets_free_shipping_small_cart"),
    ],
)
def test_calculate_shipping(cart_total, is_vip, expected_fee):
    assert calculate_shipping(cart_total, is_vip) == expected_fee


def test_negative_cart_total_raises_error():
    with pytest.raises(ValueError, match="Cart total cannot be negative"):
        calculate_shipping(-10.0)
