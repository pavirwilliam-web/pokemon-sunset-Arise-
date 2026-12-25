import Phaser from "phaser";
import { Teams } from "@pkmn/sim";
import { BattleSession, type BattleSide } from "./core/battle/battle-session";
import { checkGen9Simulator } from "./core/battle/simulator-check";
import { MobileControls } from "./input/mobile-controls";
import "./style.css";

class BootstrapScene extends Phaser.Scene {
  constructor() {
    super("bootstrap");
  }

  create(): void {
    const simulator = checkGen9Simulator();
    const status = simulator.bulbasaurAvailable && simulator.tackleAvailable
      ? `Moteur Gen ${simulator.generation} chargé`
      : "Moteur de combat indisponible";

    const controls = new MobileControls(this);

    const title = this.add
      .text(this.scale.width / 2, this.scale.height / 2 - 55, "Pokémon Sunset Arise", {
        color: "#f8fafc",
        fontFamily: "Arial, sans-serif",
        fontSize: "20px"
      })
      .setOrigin(0.5);

    const engineStatus = this.add
      .text(this.scale.width / 2, this.scale.height / 2 - 20, status, {
        color: "#a7f3d0",
        fontFamily: "Arial, sans-serif",
        fontSize: "14px"
      })
      .setOrigin(0.5);

    // Temporary J3 diagnostic: a real local Gen 9 battle, started only on tap.
    const testButton = this.add
      .text(this.scale.width / 2, this.scale.height / 2 + 28, "LANCER TEST BATTLESESSION", {
        color: "#ffffff",
        backgroundColor: "#1d4ed8",
        fontFamily: "Arial, sans-serif",
        fontSize: "13px",
        fontStyle: "bold",
        padding: { x: 12, y: 10 }
      })
      .setOrigin(0.5)
      .setInteractive({ useHandCursor: true });

    const battleFeedback = this.add
      .text(this.scale.width / 2, this.scale.height / 2 + 78, "BattleSession : en attente", {
        color: "#fde68a",
        fontFamily: "Arial, sans-serif",
        fontSize: "12px",
        align: "center",
        wordWrap: { width: Math.min(this.scale.width - 32, 320) }
      })
      .setOrigin(0.5);

    let testRunning = false;
    testButton.on("pointerdown", async () => {
      if (testRunning) return;
      testRunning = true;
      controls.setExplorationVisible(false);
      testButton.disableInteractive();
      battleFeedback.setColor("#fde68a");
      battleFeedback.setText("Démarrage du combat local…");

      try {
        const session = new BattleSession();
        await session.start({
          formatId: "gen9customgame",
          p1: {
            name: "Joueur",
            team: Teams.pack([
              {
                name: "Bulbasaur",
                species: "Bulbasaur",
                item: "",
                ability: "Overgrow",
                moves: ["tackle", "growl"],
                nature: "Serious",
                teraType: "Grass",
                gender: "M",
                evs: { hp: 0, atk: 0, def: 0, spa: 0, spd: 0, spe: 0 },
                ivs: { hp: 31, atk: 31, def: 31, spa: 31, spd: 31, spe: 31 },
                level: 5
              }
            ])
          },
          p2: {
            name: "Luc",
            team: Teams.pack([
              {
                name: "Charmander",
                species: "Charmander",
                item: "",
                ability: "Blaze",
                moves: ["scratch", "growl"],
                nature: "Serious",
                teraType: "Fire",
                gender: "M",
                evs: { hp: 0, atk: 0, def: 0, spa: 0, spd: 0, spe: 0 },
                ivs: { hp: 31, atk: 31, def: 31, spa: 31, spd: 31, spe: 31 },
                level: 5
              }
            ])
          }
        });

        const requestedSides = new Set<BattleSide>();
        const executedMoves = new Set<BattleSide>();

        for await (const event of session.readEvents()) {
          if (event.type === "request") {
            const requestParts = event.raw.slice("|request|".length);
            const separator = requestParts.indexOf("|");
            const prefix = separator >= 0 ? requestParts.slice(0, separator) : "";
            const payload = separator >= 0 ? requestParts.slice(separator + 1) : requestParts;

            let side: BattleSide | undefined =
              prefix === "p1" || prefix === "p2" ? prefix : undefined;

            if (!side) {
              try {
                const request = JSON.parse(payload) as { side?: { id?: string } };
                if (request.side?.id === "p1" || request.side?.id === "p2") {
                  side = request.side.id;
                }
              } catch {
                // Some simulator protocol variants may omit the side envelope.
              }
            }

            if (side) {
              let request: { teamPreview?: boolean } | undefined;
              try {
                request = JSON.parse(payload) as { teamPreview?: boolean };
              } catch {
                throw new Error(`Demande de combat illisible pour ${side} : JSON invalide.`);
              }

              if (request.teamPreview) {
                await session.choose(side, "team 1");
                battleFeedback.setText(`Équipe confirmée : ${side.toUpperCase()}`);
              } else if (!requestedSides.has(side)) {
                requestedSides.add(side);
                await session.choose(side, "move 1");
                battleFeedback.setText(`Premier choix de combat envoyé : ${requestedSides.size}/2`);
              }
            }
          }

          if (event.type === "protocol" && event.raw.startsWith("|move|")) {
            const fields = event.raw.split("|");
            const actor = fields[2] ?? "";
            if (actor.startsWith("p1a:")) executedMoves.add("p1");
            if (actor.startsWith("p2a:")) executedMoves.add("p2");
          }

          if (event.type === "error") {
            throw new Error(event.message);
          }

          if (executedMoves.size === 2) {
            battleFeedback.setColor("#a7f3d0");
            battleFeedback.setText("SUCCÈS : les deux attaques ont été exécutées par le simulateur Gen 9.");
            break;
          }
        }

        if (executedMoves.size !== 2) {
          throw new Error("Le combat n'a pas confirmé les deux attaques attendues.");
        }
      } catch (error) {
        battleFeedback.setColor("#fca5a5");
        battleFeedback.setText(`ÉCHEC BattleSession : ${error instanceof Error ? error.message : String(error)}`);
        testRunning = false;
        testButton.setInteractive({ useHandCursor: true });
      } finally {
        controls.setExplorationVisible(true);
      }
    });

    // Temporary diagnostic feedback makes touch/keyboard input observable.
    let inputCount = 0;
    const inputFeedback = this.add
      .text(this.scale.width / 2, 72, "Entrée détectée : aucune\\nAppuis reçus : 0", {
        color: "#fde68a",
        backgroundColor: "#1e293b",
        fontFamily: "Arial, sans-serif",
        fontSize: "13px",
        align: "center",
        padding: { x: 10, y: 7 }
      })
      .setOrigin(0.5)
      .setDepth(1100);

    const reportInput = (label: string): void => {
      inputCount += 1;
      inputFeedback.setText(`Entrée détectée : ${label}\\nAppuis reçus : ${inputCount}`);
    };

    controls.on("direction-down", (direction: string) => reportInput(direction.toUpperCase()));
    controls.on("action", (action: string) => reportInput(`bouton ${action}`));
    controls.on("menu", () => reportInput("MENU"));

    this.scale.on("resize", (gameSize: Phaser.Structs.Size) => {
      title.setPosition(gameSize.width / 2, gameSize.height / 2 - 55);
      engineStatus.setPosition(gameSize.width / 2, gameSize.height / 2 - 20);
      testButton.setPosition(gameSize.width / 2, gameSize.height / 2 + 28);
      battleFeedback.setPosition(gameSize.width / 2, gameSize.height / 2 + 78);
      inputFeedback.setPosition(gameSize.width / 2, 72);
    });
  }
}

new Phaser.Game({
  type: Phaser.AUTO,
  parent: "game",
  backgroundColor: "#111827",
  scale: {
    mode: Phaser.Scale.RESIZE,
    autoCenter: Phaser.Scale.CENTER_BOTH,
    width: 360,
    height: 640
  },
  scene: [BootstrapScene],
  render: {
    antialias: false,
    pixelArt: true,
    roundPixels: true
  },
  input: {
    activePointers: 3
  }
});
