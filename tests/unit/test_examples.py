from pathlib import Path

import pytest

from mm_agent.__main__ import load
from mm_agent.types import SourceKind

EXAMPLES = Path(__file__).parents[2] / "examples"


@pytest.mark.parametrize(
    ("name", "orders", "fills"),
    [
        ("agent.postgres.yaml", SourceKind.POSTGRES, SourceKind.POSTGRES),
        ("agent.files.yaml", SourceKind.FILES, SourceKind.FILES),
        ("agent.hummingbot.yaml", SourceKind.SQLITE, SourceKind.SQLITE),
        ("agent.split.yaml", SourceKind.POSTGRES, SourceKind.FILES),
    ],
)
def test_example_parses(name: str, orders: SourceKind, fills: SourceKind) -> None:
    cfg, _ = load(EXAMPLES / name)
    assert cfg.orders.source.kind is orders
    assert cfg.fills.source.kind is fills
    assert cfg.aliases.assets and cfg.aliases.pairs and cfg.aliases.venues


def test_every_example_is_covered() -> None:
    assert sorted(p.name for p in EXAMPLES.glob("*.yaml")) == [
        "agent.files.yaml",
        "agent.hummingbot.yaml",
        "agent.postgres.yaml",
        "agent.split.yaml",
    ]
