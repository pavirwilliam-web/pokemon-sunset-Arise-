import assert from "node:assert/strict";
import test from "node:test";
import { BattleStreams, RandomPlayerAI, Teams } from "@pkmn/sim";

test("Gen 9 custom battle accepts two fixed packed teams and executes both moves", async () => {
  const fixedTeam = Teams.pack([
    { species: "Bulbasaur", moves: ["tackle", "growl"], level: 5 }
  ]);
  const opponentTeam = Teams.pack([
    { species: "Charmander", moves: ["scratch", "growl"], level: 5 }
  ]);

  const unpackedPlayer = Teams.unpack(fixedTeam);
  const unpackedOpponent = Teams.unpack(opponentTeam);
  assert.equal(unpackedPlayer?.[0]?.species, "Bulbasaur");
  assert.deepEqual(unpackedPlayer?.[0]?.moves, ["tackle", "growl"]);
  assert.equal(unpackedOpponent?.[0]?.species, "Charmander");
  assert.deepEqual(unpackedOpponent?.[0]?.moves, ["scratch", "growl"]);

  const streams = BattleStreams.getPlayerStreams(new BattleStreams.BattleStream());
  const p1 = new RandomPlayerAI(streams.p1);
  const p2 = new RandomPlayerAI(streams.p2);
  void p1.start();
  void p2.start();

  const moved = new Set();
  const readBattle = async () => {
    for await (const chunk of streams.omniscient) {
      for (const line of chunk.split("\\n")) {
        if (line.startsWith("|error|")) throw new Error(line);
        if (!line.startsWith("|move|")) continue;
        const actor = line.split("|")[2] ?? "";
        if (actor.startsWith("p1a:")) moved.add("p1");
        if (actor.startsWith("p2a:")) moved.add("p2");
        if (moved.size === 2) return;
      }
    }
    throw new Error("Le flux de combat s'est terminé avant les deux attaques.");
  };

  await streams.omniscient.write([
    `>start ${JSON.stringify({ formatid: "gen9customgame" })}`,
    `>player p1 ${JSON.stringify({ name: "Joueur", team: fixedTeam })}`,
    `>player p2 ${JSON.stringify({ name: "Luc", team: opponentTeam })}`
  ].join("\\n"));

  let timeoutId;
  try {
    await Promise.race([
      readBattle(),
      new Promise((_, reject) => {
        timeoutId = setTimeout(
          () => reject(new Error("Timeout: les deux attaques n'ont pas été exécutées.")),
          12000
        );
      })
    ]);
  } finally {
    clearTimeout(timeoutId);
  }

  assert.deepEqual([...moved].sort(), ["p1", "p2"]);
});
