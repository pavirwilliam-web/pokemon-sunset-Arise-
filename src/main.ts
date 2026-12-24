import Phaser from "phaser";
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

    // The scene owns the shared touch/keyboard input layer.
    const controls = new MobileControls(this);

    const title = this.add
      .text(this.scale.width / 2, this.scale.height / 2 - 18, "Pokémon Sunset Arise", {
        color: "#f8fafc",
        fontFamily: "Arial, sans-serif",
        fontSize: "20px"
      })
      .setOrigin(0.5);

    const engineStatus = this.add
      .text(this.scale.width / 2, this.scale.height / 2 + 18, status, {
        color: "#a7f3d0",
        fontFamily: "Arial, sans-serif",
        fontSize: "14px"
      })
      .setOrigin(0.5);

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
      title.setPosition(gameSize.width / 2, gameSize.height / 2 - 18);
      engineStatus.setPosition(gameSize.width / 2, gameSize.height / 2 + 18);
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
