# free signals: https://194-242-56-10.sslip.io/m/gh
"""业绩预告接口族。"""

from em.channels.eastmoney.ashare_earnings.earnings_forecast.earnings_forecast_em import (
    EARNINGS_FORECAST,
    earnings_forecast_request,
)

__all__ = ["EARNINGS_FORECAST", "earnings_forecast_request"]
