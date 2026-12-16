"""weekly-review 数据层单元测试：sparkline 字符条趋势图（零依赖）。"""

import sys
from pathlib import Path

# tasks/weekly-review 是独立脚本目录（无 __init__），sys.path 注入后直接 import。
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tasks" / "weekly-review"))

from review_data import sparkline  # noqa: E402


def test_sparkline_increasing():
    """递增序列 → 8 级块从低到高。"""
    assert sparkline([0, 1, 2, 3, 4, 5, 6, 7]) == "▁▂▃▄▅▆▇█"


def test_sparkline_decreasing():
    """递减序列 → 从高到低。"""
    assert sparkline([7, 6, 5, 4, 3, 2, 1, 0]) == "█▇▆▅▄▃▂▁"


def test_sparkline_all_zero():
    """全零 → 全 ▁（最矮块），不除零。"""
    assert sparkline([0, 0, 0]) == "▁▁▁"


def test_sparkline_flat_nonzero():
    """相同非零值 → 全同高块（归一化后为最高）。"""
    assert sparkline([3, 3, 3]) == "█" * 3


def test_sparkline_single():
    """单值 → 最高块。"""
    assert sparkline([5]) == "█"


def test_sparkline_empty():
    """空序列 → 空串。"""
    assert sparkline([]) == ""


def test_sparkline_two_level():
    """两档：0 与 max 各占一档，无中间值时用 0/7 档。"""
    # 0 → int(0*7/7+0.5)=0 → ▁；7 → int(7*7/7+0.5)=7 → █
    assert sparkline([0, 7]) == "▁█"
