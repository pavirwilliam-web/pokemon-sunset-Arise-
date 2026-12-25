import assert from "node:assert/strict";
import test from "node:test";
import { Teams } from "@pkmn/sim";
import { BattleSession } from "../src/core/battle/battle-session.ts";

test("BattleSession reads both player request streams and executes both choices", async () => {
  const team = (species, moves) => Teams.pack([{ species, moves, level: 5 }]);
  const session = new BattleSession();
  const requested = new Set();
  const moved = new Set();

  await session.start({
    formatId: "gen9customgame",
    p1: { name: "Joueur", team: team("Bulbasaur", ["tackle", "growl"]) },
    p2: { name: "Luc", team: team("Charmander", ["scratch", "growl"]) }
  });

  const run = async () => {
    for await (const event of session.readEvents()) {
      if (event.type === "request") {
        const match = event.raw.match(/^\\|request\\|(p[12])\\|(.+)$/);
        assert.ok(match, `La demande joueur doit identifier son côté : ${event.raw}`);
        const side = match[1];
        const request = JSON.parse(match[2]);
        const choice = request.teamPreview ? "team 1" : "move 1";
        await session.choose(side, choice);
        if (!request.teamPreview) requested.add(side);
      }

      if (event.type === "protocol" && event.raw.startsWith("|move|")) {
        const actor = event.raw.split("|")[2] ?? "";
        if (actor.startsWith("p1a:")) moved.add("p1");
        if (actor.startsWith("p2a:")) moved.add("p2");
      }

      if (moved.size === 2) return;
      if (event.type === "error") throw new Error(event.message);
    }
    throw new Error("Les flux se sont terminés avant les deux attaques.");
  };

  let timeout;
  try {
    await Promise.race([
      run(),
      new Promise((_, reject) => {
        timeout = setTimeout(
          () => reject(new Error("Timeout : BattleSession n'a pas reçu/exécuté les deux choix.")),
          12000
        );
      })
    ]);
  } finally {
    clearTimeout(timeout);
  }

  assert.deepEqual([...requested].sort(), ["p1", "p2"]);
  assert.deepEqual([...moved].sort(), ["p1", "p2"]);
});
