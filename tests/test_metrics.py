import pandas as pd
import pytest
from metric import summary

def test_up_then_down():
    result = summary(pd.Series([0.10, -0.10]), periods=2)
    assert result["CAGR"] == pytest.approx(-0.01)
    assert result["MaxDrawdown"] == pytest.approx(-0.10)