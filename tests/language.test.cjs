const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const { runInNewContext } = require('node:vm');
const { test } = require('node:test');
const assert = require('node:assert/strict');

const source = readFileSync(join(__dirname, '../static/app.js'), 'utf8');
const detect = runInNewContext(source + '\ndetectLanguage', {
    document: { getElementById: () => null, addEventListener: () => {} },
});

for (const [label, code, language] of [
    ['console call', "console.log('Fixture output')", 'javascript'],
    ['Python words inside a JS string', 'console.log("print(1); def fake():")', 'javascript'],
    ['JS class syntax', 'class Counter { increment() { return 1; } }', 'javascript'],
    ['module import', 'import { item } from "./fixture.js";', 'javascript'],
    ['Python class and method', 'class Counter:\n    def inc(self):\n        print(1)', 'python'],
    ['JavaScript words inside a Python string', 'print("console.log(x); const x = 1;")', 'python'],
    ['Python module import', 'import math', 'python'],
    ['no language signal', 'Review fixture', 'plaintext'],
]) {
    test(label, () => assert.equal(detect(code), language));
}
