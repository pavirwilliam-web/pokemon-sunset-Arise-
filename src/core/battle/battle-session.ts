import { BattleStreams, Teams } from "@pkmn/sim";
import { TeamGenerators } from "@pkmn/randoms";

// @pkmn/sim deliberately ships without random-team generation. Register the
// separate factory once so the simulator can resolve any format-level team
// generator requests. Story battles still pass their own fixed packed teams.
Teams.setGeneratorFactory(TeamGenerators);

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
 * This class owns the simulator streams and exposes only explicit start,
 * player-choice and typed protocol-reading operations to game scenes.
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

    await this.streams[side].write(choice.startsWith(">") ? choice : `>${choice}`);
  }

  async *readEvents(): AsyncGenerator<BattleEvent> {
    if (!this.started) {
      throw new Error("Le combat doit être démarré avant de lire ses événements.");
    }
    if (this.reading) {
      throw new Error("Un seul lecteur d'événements est autorisé par session.");
    }

    this.reading = true;
    try {
      for await (const chunk of this.streams.omniscient) {
        for (const line of chunk.split("\n")) {
          const event = parseBattleLine(line);
          if (event) yield event;
        }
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
