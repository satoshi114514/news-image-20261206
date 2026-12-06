// Entry point for the news-image-20261206 submission.
//
// Copies the finished entry.png (which sits next to this script)
// into the output directory: $MAKEFUN_OUTPUT_DIR when set,
// otherwise /output. Resolving the source from import.meta.url
// keeps this working from any current working directory, and the
// copy is byte-for-byte deterministic. The output directory is
// created if needed and is never deleted.

import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const sourcePng = fileURLToPath(new URL("./entry.png", import.meta.url));
const outputDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const destinationPng = join(outputDir, "entry.png");

mkdirSync(outputDir, { recursive: true });
copyFileSync(sourcePng, destinationPng);

console.log(`Done: entry.png copied to ${destinationPng}`);
