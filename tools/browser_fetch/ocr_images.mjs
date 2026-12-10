// OCR local images only; the npm runtime and Swedish language data are local.
// node ocr_images.mjs runtime-dir image-jobs.json result.json
import { createRequire } from 'node:module';
import { readFileSync, writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
const [runtime, jobsFile, output] = process.argv.slice(2);
const require = createRequire(join(resolve(runtime), 'package.json'));
const { createWorker } = require('tesseract.js');
const langPath = join(resolve(runtime), 'node_modules', '@tesseract.js-data', 'swe', '4.0.0_best_int');
const worker = await createWorker('swe', 1, { langPath, cachePath: resolve(runtime), cacheMethod: 'write', gzip: true });
const results = [];
try {
  for (const job of JSON.parse(readFileSync(jobsFile, 'utf8'))) {
    try {
      const { data } = await worker.recognize(job.image);
      results.push({ ...job, text: data.text, confidence: data.confidence });
    } catch (error) {
      results.push({ ...job, error: error.message });
    }
    writeFileSync(output, JSON.stringify(results, null, 2));
    console.error(`${job.reg} page ${job.page}: ${results.at(-1).confidence ?? results.at(-1).error}`);
  }
} finally {
  await worker.terminate();
}
