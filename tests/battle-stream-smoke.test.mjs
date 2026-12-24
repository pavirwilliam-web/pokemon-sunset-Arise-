import assert from "node:assert/strict";
import test from "node:test";
import { BattleStreams, Teams } from "@pkmn/sim";

test("Gen 9 custom battle accepts two fixed packed teams and executes both moves", async () => {
  // Build packed teams through the simulator API to avoid hand-written format errors.
  const fixedTeam = Teams.pack([
    { species: "Bulbasaur", moves: ["tackle", "growl"], level: 5 }
  ]);
  const opponentTeam = Teams.pack([
    { species: "Charmander", moves: ["scratch", "growl"], level: 5 }
  ]);

  // Validate the packed-team field layout before starting the simulator.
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

  const reader = (async () => {
    for await (const chunk of streams.omniscient) {
      for (const line of chunk.split("\n")) {
        if (!line.startsWith("|")) continue;
        protocol.push(line);
        if (line.startsWith("|error|")) throw new Error(line);

        if (line.startsWith("|request|")) {
          const payload = line.slice("|request|".length);
          const separator = payload.indexOf("|");
          let side;
          let requestJson = payload;
          if (separator > 0 && ["p1", "p2"].includes(payload.slice(0, separator))) {
            side = payload.slice(0, separator);
            requestJson = payload.slice(separator + 1);
          }
          if (!side) {
            try {
              const request = JSON.parse(requestJson);
              if (["p1", "p2"].includes(request.side?.id)) side = request.side.id;
            } catch {}
          }
          if (side && !requested.has(side)) {
            requested.add(side);
            await streams[side].write("move 1");
          }
        }

        if (line.startsWith("|move|")) {
          const actor = line.split("|")[2] ?? "";
          if (actor.startsWith("p1a:")) moved.add("p1");
          if (actor.startsWith("p2a:")) moved.add("p2");
        }
        if (moved.size === 2) return;
      }
    }
  })();

  await streams.omniscient.write([
    `>start ${JSON.stringify({ formatid: "gen9customgame" })}`,
    `>player p1 ${JSON.stringify({ name: "Joueur", team: unpackedPlayer })}`,
    `>player p2 ${JSON.stringify({ name: "Luc", team: unpackedOpponent })}`
  ].join("\n"));

  let timeoutId;
  try {
    await Promise.race([
      reader,
      new Promise((_, reject) => {
        timeoutId = setTimeout(() => reject(new Error("Timeout: les deux attaques n'ont pas été exécutées.")), 12000);
      })
    ]);
  } finally {
    clearTimeout(timeoutId);
  }

  assert.deepEqual([...requested].sort(), ["p1", "p2"]);
  assert.deepEqual([...moved].sort(), ["p1", "p2"]);
  assert.ok(protocol.some((line) => line.startsWith("|turn|1")), "le premier tour doit démarrer");
});
