// Arquivo de exemplo para ver o realce de sintaxe do tema.
import { readFile } from "node:fs/promises";

/** Um integrante do esquadrão. */
interface Membro<T extends string> {
  nome: T;
  ativo: boolean;
  nivel: number;
}

const LIMITE = 7;
const padrao = /^[A-Z]\w+\n?$/g;

enum Forma {
  Humana,
  Naytiba,
}

@registrar
class Esquadrao {
  private readonly membros: Membro<string>[] = [];

  constructor(public nome: string) {}

  adicionar(membro: Membro<string>): void {
    if (this.membros.length >= LIMITE) {
      throw new Error(`Esquadrão ${this.nome} cheio: ${LIMITE} membros`);
    }
    this.membros.push({ ...membro, ativo: true });
  }

  async carregar(caminho: string): Promise<number> {
    const texto = await readFile(caminho, "utf-8");
    return texto.split("\n").filter((linha) => padrao.test(linha)).length;
  }
}

function registrar(alvo: Function) {
  console.log("registrado:", alvo.name, Forma.Naytiba, null, undefined, 0x1f, 3.14);
}
