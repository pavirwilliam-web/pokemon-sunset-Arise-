import Phaser from "phaser";
import { Teams } from "@pkmn/sim";
import { BattleSession, type BattleSide } from "../core/battle/battle-session";
import { MobileControls } from "../input/mobile-controls";

interface BattleMove {
  move: string;
  id: string;
  pp: number;
  maxpp: number;
  disabled?: boolean;
}

interface BattleRequest {
  teamPreview?: boolean;
  wait?: boolean;
  side?: { id?: string };
  active?: Array<{ moves?: BattleMove[] }>;
}

interface BattlerStatus {
  name: string;
  hp: number;
  maxHp: number;
}

const DEMO_TEAMS = {
  p1: Teams.pack([{
    name: "Bulbasaur", species: "Bulbasaur", item: "", ability: "Overgrow",
    moves: ["tackle", "growl"], nature: "Serious", teraType: "Grass", gender: "M",
    evs: { hp: 0, atk: 0, def: 0, spa: 0, spd: 0, spe: 0 },
    ivs: { hp: 31, atk: 31, def: 31, spa: 31, spd: 31, spe: 31 }, level: 5
  }]),
  p2: Teams.pack([{
    name: "Charmander", species: "Charmander", item: "", ability: "Blaze",
    moves: ["scratch", "growl"], nature: "Serious", teraType: "Fire", gender: "M",
    evs: { hp: 0, atk: 0, def: 0, spa: 0, spd: 0, spe: 0 },
    ivs: { hp: 31, atk: 31, def: 31, spa: 31, spd: 31, spe: 31 }, level: 5
  }])
};

export class BattleScene extends Phaser.Scene {
  private session!: BattleSession;
  private controls!: MobileControls;
  private statusText!: Phaser.GameObjects.Text;
  private playerName!: Phaser.GameObjects.Text;
  private opponentName!: Phaser.GameObjects.Text;
  private playerHpText!: Phaser.GameObjects.Text;
  private opponentHpText!: Phaser.GameObjects.Text;
  private playerHpBar!: Phaser.GameObjects.Rectangle;
  private opponentHpBar!: Phaser.GameObjects.Rectangle;
  private messageText!: Phaser.GameObjects.Text;
  private moveButtons: Phaser.GameObjects.Container[] = [];
  private player = { name: "Bulbasaur", hp: 100, maxHp: 100 };
  private opponent = { name: "Charmander", hp: 100, maxHp: 100 };
  private choosing = false;
  private finished = false;

  constructor() {
    super("battle");
  }

  create(): void {
    this.controls = new MobileControls(this);
    this.controls.setExplorationVisible(false);
    this.cameras.main.setBackgroundColor("#101827");

    this.add.rectangle(0, 0, this.scale.width, this.scale.height, 0x101827)
      .setOrigin(0).setDepth(-10);
    this.add.text(this.scale.width / 2, 26, "COMBAT", {
      color: "#f8fafc", fontFamily: "Arial", fontSize: "18px", fontStyle: "bold"
    }).setOrigin(0.5);

    this.add.rectangle(this.scale.width / 2, this.scale.height * 0.42,
      this.scale.width * 0.94, this.scale.height * 0.42, 0x1d293b)
      .setStrokeStyle(2, 0x475569, 1).setOrigin(0.5);

    this.opponentName = this.add.text(20, 74, "Luc · Charmander Nv. 5", {
      color: "#f8fafc", fontFamily: "Arial", fontSize: "15px", fontStyle: "bold"
    });
    this.opponentHpText = this.add.text(20, 99, "PV 100 / 100", {
      color: "#cbd5e1", fontFamily: "Arial", fontSize: "12px"
    });
    this.opponentHpBar = this.add.rectangle(20, 121, 150, 9, 0x22c55e).setOrigin(0, 0.5);

    this.add.circle(this.scale.width * 0.72, this.scale.height * 0.25, 42, 0xf97316, 0.22)
      .setStrokeStyle(2, 0xfdba74, 0.9);
    this.add.text(this.scale.width * 0.72, this.scale.height * 0.25, "C", {
      color: "#fed7aa", fontSize: "34px", fontStyle: "bold"
    }).setOrigin(0.5);

    this.playerName = this.add.text(this.scale.width - 20, this.scale.height * 0.49,
      "Joueur · Bulbasaur Nv. 5", {
        color: "#f8fafc", fontFamily: "Arial", fontSize: "15px", fontStyle: "bold"
      }).setOrigin(1, 0);
    this.playerHpText = this.add.text(this.scale.width - 20, this.scale.height * 0.49 + 25,
      "PV 100 / 100", {
        color: "#cbd5e1", fontFamily: "Arial", fontSize: "12px"
      }).setOrigin(1, 0);
    this.playerHpBar = this.add.rectangle(this.scale.width - 20,
      this.scale.height * 0.49 + 47, 150, 9, 0x22c55e).setOrigin(1, 0.5);

    this.add.circle(this.scale.width * 0.28, this.scale.height * 0.61, 45, 0x16a34a, 0.22)
      .setStrokeStyle(2, 0x86efac, 0.9);
    this.add.text(this.scale.width * 0.28, this.scale.height * 0.61, "B", {
      color: "#bbf7d0", fontSize: "34px", fontStyle: "bold"
    }).setOrigin(0.5);

    this.messageText = this.add.text(this.scale.width / 2, this.scale.height * 0.72,
      "Le combat commence…", {
        color: "#f8fafc", fontFamily: "Arial", fontSize: "14px",
        align: "center", wordWrap: { width: this.scale.width - 36 }
      }).setOrigin(0.5);

    this.statusText = this.add.text(this.scale.width / 2, this.scale.height - 24,
      "Choisis une capacité.", {
        color: "#a7f3d0", fontFamily: "Arial", fontSize: "12px"
      }).setOrigin(0.5);

    this.createMoveButtons();
    this.scale.on("resize", this.layout, this);
    this.input.keyboard?.on("keydown", this.onKeyDown, this);
    this.events.once(Phaser.Scenes.Events.SHUTDOWN, () => {
      this.scale.off("resize", this.layout, this);
      this.input.keyboard?.off("keydown", this.onKeyDown, this);
    });

    void this.startBattle();
  }

  private createMoveButtons(): void {
    const labels = ["CAPACITÉ 1", "CAPACITÉ 2", "CAPACITÉ 3", "CAPACITÉ 4"];
    for (let index = 0; index < 4; index += 1) {
      const background = this.add.rectangle(0, 0, 150, 42, 0x26364d)
        .setStrokeStyle(2, 0x64748b).setInteractive({ useHandCursor: true });
      const label = this.add.text(0, 0, labels[index], {
        color: "#f8fafc", fontFamily: "Arial", fontSize: "12px", fontStyle: "bold"
      }).setOrigin(0.5);
      const container = this.add.container(0, 0, [background, label]);
      background.on("pointerdown", () => void this.chooseMove(index));
      this.moveButtons.push(container);
    }
    this.layout();
    this.setMoveButtonsEnabled(false);
  }

  private layout(): void {
    const width = this.scale.width;
    const height = this.scale.height;
    const positions = [
      [width * 0.27, height - 105], [width * 0.73, height - 105],
      [width * 0.27, height - 55], [width * 0.73, height - 55]
    ];
    this.moveButtons.forEach((button, index) => {
      const [x, y] = positions[index];
      button.setPosition(x, y);
      const shape = button.getAt(0) as Phaser.GameObjects.Rectangle;
      shape.setSize(Math.min(150, width * 0.43), 42);
    });
    this.messageText?.setPosition(width / 2, height * 0.72);
    this.statusText?.setPosition(width / 2, height - 12);
  }

  private async startBattle(): Promise<void> {
    this.session = new BattleSession();
    this.statusText.setText("Connexion au simulateur Gen 9…");
    try {
      await this.session.start({
        formatId: "gen9customgame",
        p1: { name: "Joueur", team: DEMO_TEAMS.p1 },
        p2: { name: "Luc", team: DEMO_TEAMS.p2 }
      });
      this.statusText.setText("Combat local · à toi de jouer");
      for await (const event of this.session.readEvents()) {
        if (event.type === "request") await this.handleRequest(event.raw);
        else if (event.type === "protocol") this.handleProtocol(event.raw);
        else if (event.type === "turn") this.messageText.setText(`Tour ${event.turn}`);
        else if (event.type === "win") {
          this.finished = true;
          this.messageText.setText(`${event.winner} remporte le combat !`);
          this.statusText.setText("Combat terminé");
          this.setMoveButtonsEnabled(false);
          break;
        } else if (event.type === "tie") {
          this.finished = true;
          this.messageText.setText("Égalité !");
          this.statusText.setText("Combat terminé");
          this.setMoveButtonsEnabled(false);
          break;
        } else if (event.type === "error") {
          throw new Error(event.message);
        }
      }
    } catch (error) {
      this.statusText.setColor("#fca5a5");
      this.statusText.setText(error instanceof Error ? error.message : String(error));
    }
  }

  private async handleRequest(raw: string): Promise<void> {
    const match = raw.match(/^\|request\|(p[12])\|(.+)$/);
    if (!match) return;
    const side = match[1] as BattleSide;
    const request = JSON.parse(match[2]) as BattleRequest;
    if (request.teamPreview) {
      await this.session.choose(side, "team 1");
      return;
    }
    if (request.wait) return;
    if (side === "p2") {
      await this.session.choose("p2", "move 1");
      return;
    }
    const moves = request.active?.[0]?.moves ?? [];
    this.showMoves(moves);
  }

  private showMoves(moves: BattleMove[]): void {
    this.choosing = true;
    this.setMoveButtonsEnabled(true);
    this.moveButtons.forEach((button, index) => {
      const label = button.getAt(1) as Phaser.GameObjects.Text;
      const move = moves[index];
      label.setText(move ? `${index + 1}. ${move.move} · ${move.pp}/${move.maxpp}` : "—");
      const shape = button.getAt(0) as Phaser.GameObjects.Rectangle;
      shape.setFillStyle(move && !move.disabled ? 0x1d4ed8 : 0x334155);
      shape.setAlpha(move && !move.disabled ? 1 : 0.55);
      shape.setData("available", Boolean(move && !move.disabled));
    });
    this.statusText.setText("Choisis une capacité (1 à 4).");
  }

  private async chooseMove(index: number): Promise<void> {
    if (!this.choosing || this.finished) return;
    const shape = this.moveButtons[index]?.getAt(0) as Phaser.GameObjects.Rectangle | undefined;
    if (!shape?.getData("available")) return;
    this.choosing = false;
    this.setMoveButtonsEnabled(false);
    this.statusText.setText("Action envoyée…");
    try {
      await this.session.choose("p1", `move ${index + 1}`);
    } catch (error) {
      this.statusText.setColor("#fca5a5");
      this.statusText.setText(error instanceof Error ? error.message : String(error));
    }
  }

  private handleProtocol(raw: string): void {
    const parts = raw.split("|");
    if (parts[1] === "switch" || parts[1] === "-damage" || parts[1] === "-heal") {
      const side = parts[2]?.startsWith("p1") ? "p1" : parts[2]?.startsWith("p2") ? "p2" : undefined;
      if (!side) return;
      const status = side === "p1" ? this.player : this.opponent;
      if (parts[1] === "switch") {
        const details = parts[3] ?? "";
        status.name = details.split(",")[0] || status.name;
      }
      const hpValue = parts.at(-1) ?? "";
      const hp = hpValue.match(/(\d+(?:\.\d+)?)\/(\d+)/);
      if (hp) {
        status.hp = Number(hp[1]);
        status.maxHp = Number(hp[2]);
      } else if (hpValue.includes("fnt")) {
        status.hp = 0;
      }
      this.updateHpDisplay();
      if (parts[1] === "-damage") this.messageText.setText(`${status.name} subit des dégâts !`);
      if (parts[1] === "-heal") this.messageText.setText(`${status.name} récupère des PV !`);
    } else if (parts[1] === "move") {
      this.messageText.setText(`${parts[2] ?? "Pokémon"} utilise ${parts[3] ?? "une capacité"} !`);
    } else if (parts[1] === "faint") {
      this.messageText.setText(`${parts[2] ?? "Un Pokémon"} est K.O. !`);
    }
  }

  private updateHpDisplay(): void {
    this.playerName.setText(`Joueur · ${this.player.name} Nv. 5`);
    this.opponentName.setText(`Luc · ${this.opponent.name} Nv. 5`);
    this.playerHpText.setText(`PV ${this.player.hp} / ${this.player.maxHp}`);
    this.opponentHpText.setText(`PV ${this.opponent.hp} / ${this.opponent.maxHp}`);
    this.playerHpBar.width = 150 * Math.max(0, this.player.hp / this.player.maxHp);
    this.opponentHpBar.width = 150 * Math.max(0, this.opponent.hp / this.opponent.maxHp);
    this.playerHpBar.setFillStyle(this.player.hp / this.player.maxHp > 0.5 ? 0x22c55e : 0xf59e0b);
    this.opponentHpBar.setFillStyle(this.opponent.hp / this.opponent.maxHp > 0.5 ? 0x22c55e : 0xf59e0b);
  }

  private setMoveButtonsEnabled(enabled: boolean): void {
    for (const button of this.moveButtons) {
      const shape = button.getAt(0) as Phaser.GameObjects.Rectangle;
      if (enabled) shape.setInteractive({ useHandCursor: true });
      else shape.disableInteractive();
    }
  }

  private onKeyDown(event: KeyboardEvent): void {
    const index = Number(event.key) - 1;
    if (index >= 0 && index < 4) void this.chooseMove(index);
  }
}
