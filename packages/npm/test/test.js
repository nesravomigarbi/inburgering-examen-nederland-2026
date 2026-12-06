import assert from "node:assert";
import { naturalisations, table, TABLES } from "../src/index.js";
assert.strictEqual(naturalisations({ jaar: 2025, regeling: "Totaal" }), 55987);
assert.strictEqual(naturalisations({ regeling: "Optie" }).length, 41);
for (const t of TABLES) assert.ok(table(t).length > 0, t);
console.log("ok");
