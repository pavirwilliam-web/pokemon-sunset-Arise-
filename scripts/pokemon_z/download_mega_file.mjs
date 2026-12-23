import { File as MegaFile } from "megajs";
import { createWriteStream } from "node:fs";
import { mkdir, stat, writeFile } from "node:fs/promises";
import { pipeline } from "node:stream/promises";
import path from "node:path";

const url = process.env.MEGA_FILE_URL || ("https://mega.nz/file/ujohEbRa#" + "MNoI6dItfRTcbP71sEaL4DI13dqSXKg8nPK6UpbTyEo");
if (!url || !/^https:\/\/mega\.nz\/(file|folder)\/[A-Za-z0-9_-]+#[A-Za-z0-9_-]+$/.test(url)) {
  throw new Error("MEGA_FILE_URL must be a complete https://mega.nz/file/<id>#<key> link.");
}
const maxBytes = Number(process.env.MAX_DOWNLOAD_GB || "2") * 1024 ** 3;
const destination = path.resolve("work/pokemon-z/source.zip");
await mkdir(path.dirname(destination), { recursive: true });

const source = MegaFile.fromURL(url);
const file = await source.loadAttributes();
if (file.directory) throw new Error("Expected a single ZIP file, not a shared folder.");
const expected = Number(file.size ?? 0);
if (!expected) throw new Error("MEGA did not provide a valid file size.");
if (expected > maxBytes) throw new Error("Archive exceeds configured MAX_DOWNLOAD_GB limit.");
console.log("Downloading " + (file.name ?? "Pokémon Z archive") + " (" + expected + " bytes)");
await pipeline(file.download(), createWriteStream(destination));
const actual = (await stat(destination)).size;
if (actual !== expected) throw new Error("Downloaded size mismatch: expected " + expected + ", received " + actual);
await writeFile("work/pokemon-z/SOURCE_DOWNLOAD.json", JSON.stringify({
  source: "Official Pokémon Z MEGA download supplied to workflow",
  filename: file.name ?? null,
  expected_size_bytes: expected,
  downloaded_size_bytes: actual,
  downloaded_at: new Date().toISOString()
}, null, 2) + "\n");
console.log("Download complete: " + actual + " bytes.");
