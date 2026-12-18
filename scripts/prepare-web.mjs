import { mkdir, copyFile, cp } from "node:fs/promises";

await mkdir("www", { recursive: true });

for (const file of [
  "index.html",
  "cast.html",
  "manifest.json",
  "icon-192.png",
  "icon-512.png",
  "vr-anshu-icon.svg"
]) {
  await copyFile(file, `www/${file}`);
}

await cp("assets", "www/assets", { recursive: true });
console.log("SK Vision web files copied into www/.");
