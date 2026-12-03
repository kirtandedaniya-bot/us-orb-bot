"""shortable() must not depend on the deprecated Asset.easy_to_borrow field."""
import os
import sys
from types import SimpleNamespace as NS

os.environ.setdefault("ALPACA_API_KEY", "x")
os.environ.setdefault("ALPACA_SECRET_KEY", "x")
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import bot  # noqa: E402
from alpaca.trading.enums import AssetBorrowStatus  # noqa: E402


def _b(asset):
    return NS(trading=NS(get_asset=lambda sym: asset))


def test_borrow_status_easy():
    assert bot.shortable(_b(NS(shortable=True, borrow_status=AssetBorrowStatus.EASY_TO_BORROW)), "X")


def test_borrow_status_hard():
    assert not bot.shortable(_b(NS(shortable=True, borrow_status=AssetBorrowStatus.HARD_TO_BORROW)), "X")


def test_not_shortable():
    assert not bot.shortable(_b(NS(shortable=False, borrow_status=AssetBorrowStatus.EASY_TO_BORROW)), "X")


def test_fallback_old_field():
    assert bot.shortable(_b(NS(shortable=True, easy_to_borrow=True)), "X")
    assert not bot.shortable(_b(NS(shortable=True)), "X")


def test_trade_window_covers_late_and_early_crons():
    from datetime import time
    assert bot.in_window(time(5, 0), bot.TRADE_WINDOW) and bot.in_window(time(10, 40), bot.TRADE_WINDOW)
    assert not bot.in_window(time(4, 59), bot.TRADE_WINDOW)
