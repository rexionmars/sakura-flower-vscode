"""Sample file for checking the theme's syntax highlighting."""
from dataclasses import dataclass, field
import re

LIMIT = 7
PATTERN = re.compile(r"^[A-Z]\w+$")


@dataclass
class Member:
    name: str
    level: int = 1
    active: bool = True
    tags: list[str] = field(default_factory=list)

    def promote(self, steps: int = 1) -> None:
        # Raise the level without going past the limit.
        self.level = min(self.level + steps, LIMIT)

    def __repr__(self) -> str:
        return f"Member({self.name!r}, level {self.level})"


def keep_active(members: list[Member]) -> list[Member]:
    return [m for m in members if m.active and PATTERN.match(m.name) is not None]


if __name__ == "__main__":
    squad = [Member("Raven", 7), Member("tachy", 3, active=False)]
    print(keep_active(squad), len(squad), 0.5, None)
