import numpy as np
import pandas as pd

from finance_calculator import get_ratio_calculator


def test_reusing_calculator_with_different_beta_windows():
    def nav(returns):
        dates = pd.date_range("2020-01-01", periods=len(returns) + 1)
        return list(zip(dates, 100 * np.cumprod(np.r_[1, 1 + returns])))

    market = np.tile([-0.01, 0.02], 30)
    portfolio = market * np.repeat([2.0, -0.5], [40, 20])
    calc = get_ratio_calculator(nav(portfolio), nav(market), risk_free_rate=0.0)
    for window, expected in [(20, -0.5), (60, 7 / 6), (20, -0.5)]:
        assert np.isclose(calc.get_beta(window).iloc[-1, 0], expected)
