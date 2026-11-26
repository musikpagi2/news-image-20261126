// news-image-20261126 — a one-image newspaper front page for Thursday,
// 26 November 2026. Node 22, standard library only. No network: the program
// copies the image the repository holds to the output path, so both runs
// write exactly the same bytes.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outputDir, { recursive: true });
copyFileSync(new URL("./entry.png", import.meta.url), join(outputDir, "entry.png"));
