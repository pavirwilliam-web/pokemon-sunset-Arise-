import Phaser from "phaser";
import { checkGen9Simulator } from "./core/battle/simulator-check";
import { MobileControls } from "./input/mobile-controls";
import { BattleScene } from "./scenes/battle-scene";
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

    new MobileControls(this);

    const title = this.add.text(this.scale.width / 2, this.scale.height / 2 - 55,
      "Pokémon Sunset Arise", {
        color: "#f8fafc", fontFamily: "Arial, sans-serif", fontSize: "20px"
      }).setOrigin(0.5);

    const engineStatus = this.add.text(this.scale.width / 2, this.scale.height / 2 - 20,
      status, {
        color: "#a7f3d0", fontFamily: "Arial, sans-serif", fontSize: "14px"
      }).setOrigin(0.5);

    const startButton = this.add.text(this.scale.width / 2, this.scale.height / 2 + 28,
      "LANCER UN COMBAT LOCAL", {
        color: "#ffffff", backgroundColor: "#1d4ed8",
        fontFamily: "Arial, sans-serif", fontSize: "13px",
        fontStyle: "bold", padding: { x: 14, y: 11 }
      }).setOrigin(0.5).setInteractive({ useHandCursor: true });

    const help = this.add.text(this.scale.width / 2, this.scale.height / 2 + 78,
      "Combat de démonstration · Bulbasaur contre Charmander", {
        color: "#cbd5e1", fontFamily: "Arial, sans-serif", fontSize: "11px",
        align: "center", wordWrap: { width: Math.min(this.scale.width - 32, 320) }
      }).setOrigin(0.5);

    startButton.on("pointerdown", () => this.scene.start("battle"));

    this.scale.on("resize", (gameSize: Phaser.Structs.Size) => {
      title.setPosition(gameSize.width / 2, gameSize.height / 2 - 55);
      engineStatus.setPosition(gameSize.width / 2, gameSize.height / 2 - 20);
      startButton.setPosition(gameSize.width / 2, gameSize.height / 2 + 28);
      help.setPosition(gameSize.width / 2, gameSize.height / 2 + 78);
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
  scene: [BootstrapScene, BattleScene],
  render: {
    antialias: false,
    pixelArt: true,
    roundPixels: true
  },
  input: {
    activePointers: 3
  }
});
