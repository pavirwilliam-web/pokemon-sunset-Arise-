import assert from "node:assert/strict";
import test from "node:test";
import { BattleStreams, Teams } from "@pkmn/sim";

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
  const requested = new Set();
  const moved = new Set();
  const protocol = [];

  // Choice requests are private side updates, not part of the omniscient log.
  const answerRequest = async (side) => {
    for await (const chunk of streams[side]) {
      for (const line of chunk.split("\n")) {
        if (line.startsWith("|error|")) throw new Error(line);
        if (line.startsWith("|request|")) {
          requested.add(side);
          await streams[side].write("move 1");
          return;
        }
      }
    }
    throw new Error(`Aucune demande de choix reçue pour ${side}.`);
  };

  const readBattle = async () => {
    for await (const chunk of streams.omniscient) {
      for (const line of chunk.split("\n")) {
        if (!line.startsWith("|")) continue;
        protocol.push(line);
        if (line.startsWith("|error|")) throw new Error(line);
        if (line.startsWith("|move|")) {
          const actor = line.split("|")[2] ?? "";
          if (actor.startsWith("p1a:")) moved.add("p1");
          if (actor.startsWith("p2a:")) moved.add("p2");
        }
        if (moved.size === 2) return;
      }
    }
  };

  const checks = Promise.all([
    answerRequest("p1"),
    answerRequest("p2"),
    readBattle()
  ]);

  await streams.omniscient.write([
    `>start ${JSON.stringify({ formatid: "gen9customgame" })}`,
    `>player p1 ${JSON.stringify({ name: "Joueur", team: unpackedPlayer })}`,
    `>player p2 ${JSON.stringify({ name: "Luc", team: unpackedOpponent })}`
  ].join("\n"));

  let timeoutId;
  try {
    await Promise.race([
      checks,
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

  assert.deepEqual([...requested].sort(), ["p1", "p2"]);
  assert.deepEqual([...moved].sort(), ["p1", "p2"]);
  assert.ok(protocol.some((line) => line.startsWith("|turn|1")), "le premier tour doit démarrer");
});
