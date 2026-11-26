"""Arquivo de exemplo para ver o realce de sintaxe do tema."""
from dataclasses import dataclass, field
import re

LIMITE = 7
PADRAO = re.compile(r"^[A-Z]\w+$")


@dataclass
class Membro:
    nome: str
    nivel: int = 1
    ativo: bool = True
    tags: list[str] = field(default_factory=list)

    def promover(self, passos: int = 1) -> None:
        # Sobe o nível, sem passar do limite.
        self.nivel = min(self.nivel + passos, LIMITE)

    def __repr__(self) -> str:
        return f"Membro({self.nome!r}, nível {self.nivel})"


def filtrar(membros: list[Membro]) -> list[Membro]:
    return [m for m in membros if m.ativo and PADRAO.match(m.nome) is not None]


if __name__ == "__main__":
    equipe = [Membro("Raven", 7), Membro("tachy", 3, ativo=False)]
    print(filtrar(equipe), len(equipe), 0.5, None)
