import Phaser from "phaser";
import "./style.css";

class BootstrapScene extends Phaser.Scene {
  constructor() {
    super("bootstrap");
  }

  create(): void {
    const title = this.add
      .text(this.scale.width / 2, this.scale.height / 2, "Pokémon Sunset Arise", {
        color: "#f8fafc",
        fontFamily: "Arial, sans-serif",
        fontSize: "20px"
      })
      .setOrigin(0.5);

    this.scale.on("resize", (gameSize: Phaser.Structs.Size) => {
      title.setPosition(gameSize.width / 2, gameSize.height / 2);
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
