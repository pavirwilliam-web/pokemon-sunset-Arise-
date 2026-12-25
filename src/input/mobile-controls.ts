import Phaser from "phaser";

export type MoveDirection = "up" | "down" | "left" | "right";
export type ActionButton = "A" | "B";

/**
 * On-screen D-pad and A/B/Menu buttons, with matching keyboard events.
 * Scenes subscribe to these events to decide what an input means.
 */
export class MobileControls extends Phaser.Events.EventEmitter {
  private readonly root: Phaser.GameObjects.Container;
  private readonly scene: Phaser.Scene;
  private readonly keyDownHandler: (event: KeyboardEvent) => void;
  private readonly keyUpHandler: (event: KeyboardEvent) => void;
  private readonly heldKeys = new Set<string>();
  private explorationVisible = true;

  constructor(scene: Phaser.Scene) {
    super();
    this.scene = scene;
    this.root = scene.add.container(0, 0).setDepth(1000).setScrollFactor(0);

    this.addDirectionButton("up", "▲");
    this.addDirectionButton("down", "▼");
    this.addDirectionButton("left", "◀");
    this.addDirectionButton("right", "▶");
    this.addActionButton("A");
    this.addActionButton("B");
    this.addMenuButton();

    this.keyDownHandler = (event) => this.handleKeyDown(event);
    this.keyUpHandler = (event) => this.handleKeyUp(event);

    scene.input.keyboard?.on("keydown", this.keyDownHandler);
    scene.input.keyboard?.on("keyup", this.keyUpHandler);
    scene.scale.on(Phaser.Scale.Events.RESIZE, this.layout, this);
    scene.events.once(Phaser.Scenes.Events.SHUTDOWN, this.destroy, this);

    this.layout();
  }

  /** Hide exploration controls while a battle interface owns player input. */
  setExplorationVisible(visible: boolean): void {
    this.explorationVisible = visible;
    this.root.setVisible(visible);
    if (!visible) this.heldKeys.clear();
  }

  isExplorationVisible(): boolean {
    return this.explorationVisible;
  }

  private addDirectionButton(direction: MoveDirection, label: string): void {
    const button = this.scene.add.circle(0, 0, 25, 0x172033, 0.88)
      .setStrokeStyle(2, 0xdbeafe, 0.9)
      .setInteractive({ useHandCursor: true });
    const text = this.scene.add.text(0, 0, label, {
      color: "#f8fafc",
      fontFamily: "Arial, sans-serif",
      fontSize: "20px",
      fontStyle: "bold"
    }).setOrigin(0.5);

    button.on("pointerdown", () => {
      if (this.explorationVisible) this.emit("direction-down", direction);
    });
    button.on("pointerup", () => {
      if (this.explorationVisible) this.emit("direction-up", direction);
    });
    button.on("pointerout", () => {
      if (this.explorationVisible) this.emit("direction-up", direction);
    });
    this.root.add([button, text]);
    button.setData("control", direction);
    button.setData("label", text);
  }

  private addActionButton(action: ActionButton): void {
    const button = this.scene.add.circle(0, 0, 29, action === "A" ? 0x166534 : 0x334155, 0.92)
      .setStrokeStyle(2, 0xf8fafc, 0.95)
      .setInteractive({ useHandCursor: true });
    const text = this.scene.add.text(0, 0, action, {
      color: "#ffffff",
      fontFamily: "Arial, sans-serif",
      fontSize: "19px",
      fontStyle: "bold"
    }).setOrigin(0.5);

    button.on("pointerdown", () => {
      if (this.explorationVisible) this.emit("action", action);
    });
    this.root.add([button, text]);
    button.setData("control", action);
    button.setData("label", text);
  }

  private addMenuButton(): void {
    const button = this.scene.add.circle(0, 0, 29, 0x1e40af, 0.94)
      .setStrokeStyle(2, 0xf8fafc, 0.95)
      .setInteractive({ useHandCursor: true });
    const text = this.scene.add.text(0, 0, "MENU", {
      color: "#ffffff",
      fontFamily: "Arial, sans-serif",
      fontSize: "10px",
      fontStyle: "bold"
    }).setOrigin(0.5);

    button.on("pointerdown", () => {
      if (this.explorationVisible) this.emit("menu");
    });
    this.root.add([button, text]);
    button.setData("control", "MENU");
    button.setData("label", text);
  }

  private layout(): void {
    const width = this.scene.scale.width;
    const height = this.scene.scale.height;
    const left = 78;
    const bottom = height - 104;
    const right = width - 82;

    for (const item of this.root.list) {
      if (!(item instanceof Phaser.GameObjects.Arc)) continue;
      const control = item.getData("control") as MoveDirection | ActionButton | "MENU";
      const label = item.getData("label") as Phaser.GameObjects.Text;
      let x = 0;
      let y = 0;

      if (control === "up") { x = left; y = bottom - 51; }
      else if (control === "down") { x = left; y = bottom + 51; }
      else if (control === "left") { x = left - 51; y = bottom; }
      else if (control === "right") { x = left + 51; y = bottom; }
      else if (control === "A") { x = right; y = bottom; }
      else if (control === "B") { x = right - 64; y = bottom - 55; }
      else { x = right - 64; y = bottom + 55; }

      item.setPosition(x, y);
      label.setPosition(x, y);
    }
  }

  private handleKeyDown(event: KeyboardEvent): void {
    if (!this.explorationVisible) return;
    const key = event.key.toLowerCase();
    if (this.heldKeys.has(key)) return;
    this.heldKeys.add(key);

    const direction = keyboardDirection(key);
    if (direction) {
      this.emit("direction-down", direction);
      return;
    }
    if (key === "enter" || key === " ") this.emit("action", "A");
    if (key === "escape" || key === "backspace") this.emit("action", "B");
    if (key === "m") this.emit("menu");
  }

  private handleKeyUp(event: KeyboardEvent): void {
    if (!this.explorationVisible) return;
    const key = event.key.toLowerCase();
    this.heldKeys.delete(key);
    const direction = keyboardDirection(key);
    if (direction) this.emit("direction-up", direction);
  }

  override destroy(): void {
    this.scene.input.keyboard?.off("keydown", this.keyDownHandler);
    this.scene.input.keyboard?.off("keyup", this.keyUpHandler);
    this.scene.scale.off(Phaser.Scale.Events.RESIZE, this.layout, this);
    this.root.destroy(true);
    this.heldKeys.clear();
    super.destroy();
  }
}

function keyboardDirection(key: string): MoveDirection | undefined {
  switch (key) {
    case "arrowup":
    case "w":
    case "z": return "up";
    case "arrowdown":
    case "s": return "down";
    case "arrowleft":
    case "a":
    case "q": return "left";
    case "arrowright":
    case "d": return "right";
    default: return undefined;
  }
}
