# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""个股五档盘口接口族。"""

from em.channels.eastmoney.ashare_stocks.stock_bid_ask.stock_bid_ask_em import (
    secid_of,
    stock_bid_ask_request,
)

__all__ = ["secid_of", "stock_bid_ask_request"]
