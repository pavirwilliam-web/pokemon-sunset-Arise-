import { File as MegaFile } from "megajs";
import { createWriteStream } from "node:fs";
import { mkdir, stat, writeFile } from "node:fs/promises";
import path from "node:path";
import { pipeline } from "node:stream/promises";

const url = process.env.MEGA_FOLDER_URL;
if (!url || !/^https:\/\/mega\.nz\/folder\/[A-Za-z0-9_-]+#[A-Za-z0-9_-]+$/.test(url)) {
  throw new Error("MEGA_FOLDER_URL must be a complete https://mega.nz/folder/<id>#<key> link.");
}
const maxBytes = Number(process.env.MAX_DOWNLOAD_GB ?? "8") * 1024 ** 3;
if (!Number.isFinite(maxBytes) || maxBytes <= 0) throw new Error("Invalid MAX_DOWNLOAD_GB.");

const rootDir = path.resolve("work/reunion-dx/download");
const manifestPath = path.resolve("work/reunion-dx/reports/MEGA_DOWNLOAD_MANIFEST.json");
const manifest = {
  source: "MEGA shared folder",
  downloaded_at: new Date().toISOString(),
  files: [],
  directories: [],
  total_bytes: 0,
};

function safeSegment(value) {
  const cleaned = String(value ?? "unnamed")
    .replace(/[\\/<>:"|?*\x00-\x1F]/g, "_")
    .replace(/^\.+$/, "_")
    .trim();
  return cleaned || "unnamed";
}

async function walk(folder, relative = "", depth = 0) {
  if (depth > 20) throw new Error("Folder nesting exceeds the safety limit (20).");
  for (const child of folder.children ?? []) {
    const name = safeSegment(child.name);
    const childRelative = path.join(relative, name);
    if (child.directory) {
      await mkdir(path.join(rootDir, childRelative), { recursive: true });
      manifest.directories.push(childRelative);
      await child.loadAttributes();
      await walk(child, childRelative, depth + 1);
      continue;
    }

    const expectedSize = Number(child.size ?? 0);
    if (expectedSize > 0 && manifest.total_bytes + expectedSize > maxBytes) {
      throw new Error("Download safety limit reached before " + childRelative +
        ". Increase max_download_gb and rerun if appropriate.");
    }
    const destination = path.resolve(rootDir, childRelative);
    if (!destination.startsWith(rootDir + path.sep)) throw new Error("Unsafe path rejected.");
    await mkdir(path.dirname(destination), { recursive: true });
    console.log("Downloading " + childRelative + " (" + expectedSize + " bytes)");
    await pipeline(child.download(), createWriteStream(destination));
    const actualSize = (await stat(destination)).size;
    manifest.total_bytes += actualSize;
    if (manifest.total_bytes > maxBytes) throw new Error("Actual download size exceeded configured safety limit.");
    manifest.files.push({
      path: childRelative.split(path.sep).join("/"),
      size_bytes: actualSize,
      mega_reported_size_bytes: expectedSize || null,
    });
  }
}

await mkdir(rootDir, { recursive: true });
await mkdir(path.dirname(manifestPath), { recursive: true });
const sharedFolder = MegaFile.fromURL(url);
const loadedFolder = await sharedFolder.loadAttributes();
if (!loadedFolder.children) throw new Error("The supplied MEGA link did not resolve to a folder.");
await walk(loadedFolder);
manifest.files.sort((a, b) => a.path.localeCompare(b.path));
manifest.directories.sort();
await writeFile(manifestPath, JSON.stringify(manifest, null, 2) + "\n", "utf8");
console.log("MEGA download complete: " + manifest.files.length + " files, " + manifest.total_bytes + " bytes.");
