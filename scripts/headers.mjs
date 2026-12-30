import { createHash } from "node:crypto";
import { globSync, readFileSync, writeFileSync } from "node:fs";

const hashes = new Set();
for (const path of globSync("dist/**/*.html")) {
  const html = readFileSync(path, "utf8");
  for (const [, code] of html.matchAll(
    /<script\b[^>]*>([\s\S]*?)<\/script>/gi,
  )) {
    if (code)
      hashes.add(
        "'sha256-" + createHash("sha256").update(code).digest("base64") + "'",
      );
  }
}
const policy =
  "default-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'; script-src 'self' " +
  [...hashes].join(" ");
writeFileSync(
  "dist/_headers",
  "/*\n  Content-Security-Policy: " + policy + "\n",
);
