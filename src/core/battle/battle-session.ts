import { BattleStreams } from "@pkmn/sim";

export type BattleSide = "p1" | "p2";

export interface BattlePokemonSet {
  species: string;
  name?: string;
  level?: number;
  moves: string[];
  [key: string]: unknown;
}

export interface BattlePlayerSetup {
  name: string;
  team: BattlePokemonSet[];
}

export interface BattleSetup {
  formatid?: string;
  p1: BattlePlayerSetup;
  p2: BattlePlayerSetup;
}

/**
 * Thin browser-side adapter around Pokémon Showdown's Gen 9 simulator.
 * Raw protocol chunks are forwarded to the presentation layer; game UI and
 * interpretation of requests belong to later battle milestones.
 */
export class BattleSession {
  private readonly stream = new BattleStreams.BattleStream();
  private started = false;
  private ended = false;

  constructor(
    private readonly onChunk: (chunk: string) => void,
    private readonly onError: (error: unknown) => void = () => undefined
  ) {}

  start(setup: BattleSetup): void {
    if (this.started) {
      throw new Error("BattleSession has already been started.");
    }

    this.started = true;
    void this.readOutput();

    const formatid = setup.formatid ?? "gen9customgame";
    const commands = [
      `>start ${JSON.stringify({ formatid })}`,
      `>player p1 ${JSON.stringify(setup.p1)}`,
      `>player p2 ${JSON.stringify(setup.p2)}`
    ].join("\n");

    void this.stream.write(commands);
  }

  choose(side: BattleSide, choice: string): void {
    if (!this.started || this.ended) {
      throw new Error("Cannot submit a choice outside an active battle.");
    }
    if (!choice.trim()) {
      throw new Error("A battle choice cannot be empty.");
    }

    void this.stream.write(`>${side} ${choice.trim()}`);
  }

  async close(): Promise<void> {
    if (!this.ended) {
      this.ended = true;
      await this.stream.writeEnd();
    }
  }

  private async readOutput(): Promise<void> {
    try {
      for await (const chunk of this.stream) {
        this.onChunk(chunk);
        if (chunk.startsWith("end\n")) {
          this.ended = true;
        }
      }
    } catch (error) {
      this.ended = true;
      this.onError(error);
    }
  }
}
