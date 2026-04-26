#!/usr/bin/env node
import { getStagedDiff } from "../utils/gitDiff.js";
import { analyzeCode } from "../services/pythonClient.js";

(async () => {
  const diff = await getStagedDiff();

  if (!diff) {
    process.exit(0);
  }

  const result = await analyzeCode(diff);

  if (result?.block) {
    console.log("❌ Commit blocked by AI Review:");
    console.log(result.message);
    process.exit(1);
  }

  console.log("✅ Code passed AI review");
  process.exit(0);
})();