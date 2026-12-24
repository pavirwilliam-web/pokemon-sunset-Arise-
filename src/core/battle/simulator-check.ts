import { Dex } from "@pkmn/sim";

/**
 * Small Gen 9 data probe used by the browser bootstrap.
 * A successful call confirms that the simulator module and its Gen 9 data
 * are available to the application bundle; it does not run a battle.
 */
export function checkGen9Simulator(): {
  generation: number;
  bulbasaurAvailable: boolean;
  tackleAvailable: boolean;
} {
  const gen9 = Dex.forGen(9);

  return {
    generation: gen9.gen,
    bulbasaurAvailable: gen9.species.get("bulbasaur").exists,
    tackleAvailable: gen9.moves.get("tackle").exists
  };
}
