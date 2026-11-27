// Sample file for checking the theme's syntax highlighting.
import { readFile } from "node:fs/promises";

/** A squad member. */
interface Member<T extends string> {
  name: T;
  active: boolean;
  level: number;
}

const LIMIT = 7;
const pattern = /^[A-Z]\w+\n?$/g;

enum Form {
  Human,
  Naytiba,
}

@register
class Squad {
  private readonly members: Member<string>[] = [];

  constructor(public name: string) {}

  add(member: Member<string>): void {
    if (this.members.length >= LIMIT) {
      throw new Error(`Squad ${this.name} is full: ${LIMIT} members`);
    }
    this.members.push({ ...member, active: true });
  }

  async load(path: string): Promise<number> {
    const text = await readFile(path, "utf-8");
    return text.split("\n").filter((line) => pattern.test(line)).length;
  }
}

function register(target: Function) {
  console.log("registered:", target.name, Form.Naytiba, null, undefined, 0x1f, 3.14);
}
