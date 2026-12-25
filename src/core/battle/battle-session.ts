import { BattleStreams, Teams } from "@pkmn/sim";

export type BattleSide = "p1" | "p2";

export interface BattlePlayerSetup {
  name: string;
  /** Pokémon Showdown packed team string, validated before being passed here. */
  team: string;
}

export interface BattleSetup {
  formatId: string;
  p1: BattlePlayerSetup;
  p2: BattlePlayerSetup;
}

export type BattleEvent =
  | { type: "turn"; turn: number; raw: string }
  | { type: "request"; raw: string }
  | { type: "win"; winner: string; raw: string }
  | { type: "tie"; raw: string }
  | { type: "error"; message: string; raw: string }
  | { type: "protocol"; raw: string };

/**
 * Browser-safe boundary around the local Showdown simulator.
 *
 * Battle protocol output is split across the omniscient stream and the two
 * player streams. In particular, actionable |request| payloads are delivered
 * to the relevant player stream, so reading only omniscient can leave the
 * caller waiting forever for a choice request.
 */
export class BattleSession {
  private readonly streams = BattleStreams.getPlayerStreams(
    new BattleStreams.BattleStream()
  );
  private started = false;
  private reading = false;

  async start(setup: BattleSetup): Promise<void> {
    if (this.started) {
      throw new Error("Cette session de combat a déjà démarré.");
    }

    if (!setup.formatId.trim() || !setup.p1.team.trim() || !setup.p2.team.trim()) {
      throw new Error("Le format et les deux équipes sont obligatoires.");
    }

    this.started = true;
    const p1Team = Teams.unpack(setup.p1.team);
    const p2Team = Teams.unpack(setup.p2.team);
    if (!p1Team?.length || !p2Team?.length) {
      this.started = false;
      throw new Error("Les équipes fournies ne contiennent aucun Pokémon valide.");
    }

    const commands = [
      `>start ${JSON.stringify({ formatid: setup.formatId })}`,
      `>player p1 ${JSON.stringify({ name: setup.p1.name, team: setup.p1.team })}`,
      `>player p2 ${JSON.stringify({ name: setup.p2.name, team: setup.p2.team })}`
    ];

    await this.streams.omniscient.write(commands.join("\n"));
  }

  async choose(side: BattleSide, choice: string): Promise<void> {
    if (!this.started) {
      throw new Error("Le combat doit être démarré avant de choisir une action.");
    }
    if (!choice.trim()) {
      throw new Error("Le choix de combat ne peut pas être vide.");
    }

    await this.streams[side].write(choice);
  }

  async *readEvents(): AsyncGenerator<BattleEvent> {
    if (!this.started) {
      throw new Error("Le combat doit être démarré avant de lire ses événements.");
    }
    if (this.reading) {
      throw new Error("Un seul lecteur d'événements est autorisé par session.");
    }

    this.reading = true;
    const sources = [
      { side: undefined, iterator: this.streams.omniscient[Symbol.asyncIterator]() },
      { side: "p1" as const, iterator: this.streams.p1[Symbol.asyncIterator]() },
      { side: "p2" as const, iterator: this.streams.p2[Symbol.asyncIterator]() }
    ];

    try {
      const pending = new Map<number, Promise<{
        index: number;
        result: IteratorResult<string>;
      }>>();

      const scheduleRead = (index: number): void => {
        pending.set(index, sources[index].iterator.next().then(result => ({ index, result })));
      };

      sources.forEach((_, index) => scheduleRead(index));

      while (pending.size > 0) {
        const { index, result } = await Promise.race(pending.values());
        pending.delete(index);
        if (result.done) continue;

        const side = sources[index].side;
        for (const line of result.value.split("\n")) {
          // Player streams carry their own request JSON. Add the side envelope
          // expected by the existing protocol consumer without changing payload.
          const normalizedLine = side && line.startsWith("|request|")
            ? `|request|${side}|${line.slice("|request|".length)}`
            : line;
          const event = parseBattleLine(normalizedLine);
          if (event) yield event;
        }

        scheduleRead(index);
      }
    } finally {
      this.reading = false;
    }
  }
}

function parseBattleLine(raw: string): BattleEvent | undefined {
  if (!raw.startsWith("|")) return undefined;

  const parts = raw.split("|");
  switch (parts[1]) {
    case "turn": {
      const turn = Number(parts[2]);
      return Number.isFinite(turn) ? { type: "turn", turn, raw } : { type: "protocol", raw };
    }
    case "request":
      return { type: "request", raw };
    case "win":
      return { type: "win", winner: parts[2] ?? "", raw };
    case "tie":
      return { type: "tie", raw };
    case "error":
      return { type: "error", message: parts.slice(2).join("|"), raw };
    default:
      return { type: "protocol", raw };
  }
}
