/**
 * Unit tests for the JSVMP (JS Virtual Machine Protection) interpreter.
 * Tests the mini virtual machine that processes instruction stacks.
 *
 * Run with: node tests/test_jsvmp.js
 */

"use strict";

// Extract the VM logic into a testable function
function executeVM(_stack) {
    var register;
    var variable = {};
    for (let i = 0; i < _stack.length; i++) {
        var instruct = _stack[i][0];
        var left = _stack[i][1];
        var right = _stack[i][2];
        if (instruct === 110) {
            variable[right] = '';
        }
        if (instruct === 66) {
            if (right === '?') {
                variable[left] = register;
            } else {
                variable[left] = right;
            }
        }
        if (instruct === 88) {
            register = variable[left] + variable[right];
        }
    }
    return { variable, register };
}

// Simple test runner
let passed = 0;
let failed = 0;

function assertEqual(actual, expected, testName) {
    const actualStr = JSON.stringify(actual);
    const expectedStr = JSON.stringify(expected);
    if (actualStr === expectedStr) {
        passed++;
        console.log(`  PASS: ${testName}`);
    } else {
        failed++;
        console.log(`  FAIL: ${testName}`);
        console.log(`    Expected: ${expectedStr}`);
        console.log(`    Actual:   ${actualStr}`);
    }
}

function assertIncludes(obj, key, testName) {
    if (key in obj) {
        passed++;
        console.log(`  PASS: ${testName}`);
    } else {
        failed++;
        console.log(`  FAIL: ${testName}`);
        console.log(`    Expected key "${key}" in object`);
    }
}

// --- Test Suite ---

console.log("Test: instruction 110 (variable declaration)");
(function() {
    const result = executeVM([[110, 'var', 'x']]);
    assertEqual(result.variable['x'], '', "declares variable with empty string");
    assertIncludes(result.variable, 'x', "variable exists in scope");
})();

console.log("\nTest: instruction 66 (assignment with literal)");
(function() {
    const result = executeVM([
        [110, 'var', 'a'],
        [66, 'a', 42]
    ]);
    assertEqual(result.variable['a'], 42, "assigns literal value to variable");
})();

console.log("\nTest: instruction 66 with '?' (assignment from register)");
(function() {
    const result = executeVM([
        [110, 'var', 'a'],
        [66, 'a', 100],
        [110, 'var', 'b'],
        [66, 'b', 200],
        [88, 'a', 'b'],       // register = a + b = 300
        [110, 'var', 'c'],
        [66, 'c', '?']        // c = register = 300
    ]);
    assertEqual(result.variable['c'], 300, "assigns register value via '?'");
})();

console.log("\nTest: instruction 88 (addition into register)");
(function() {
    const result = executeVM([
        [110, 'var', 'x'],
        [66, 'x', 10],
        [110, 'var', 'y'],
        [66, 'y', 20],
        [88, 'x', 'y']
    ]);
    assertEqual(result.register, 30, "register holds sum of two variables");
})();

console.log("\nTest: string concatenation via instruction 88");
(function() {
    const result = executeVM([
        [110, 'var', 'a'],
        [66, 'a', "hello"],
        [110, 'var', 'b'],
        [66, 'b', " world"],
        [88, 'a', 'b']
    ]);
    assertEqual(result.register, "hello world", "concatenates strings");
})();

console.log("\nTest: chained operations (original demo case)");
(function() {
    const result = executeVM([
        [110, 'var', 'a'], [66, 'a', 1000],
        [110, 'var', 'b'], [66, 'b', 1000],
        [110, 'var', 'c'], [66, 'c', 1000],
        [110, 'var', 'd'], [88, 'a', 'b'], [66, 'd', '?'],
        [110, 'var', 'e'], [88, 'd', 'c'], [66, 'e', '?']
    ]);
    assertEqual(result.variable['a'], 1000, "a = 1000");
    assertEqual(result.variable['b'], 1000, "b = 1000");
    assertEqual(result.variable['c'], 1000, "c = 1000");
    assertEqual(result.variable['d'], 2000, "d = a + b = 2000");
    assertEqual(result.variable['e'], 3000, "e = d + c = 3000");
})();

console.log("\nTest: empty stack");
(function() {
    const result = executeVM([]);
    assertEqual(result.variable, {}, "empty stack produces empty variables");
    assertEqual(result.register, undefined, "register is undefined");
})();

console.log("\nTest: multiple additions accumulate in register");
(function() {
    const result = executeVM([
        [110, 'var', 'a'], [66, 'a', 5],
        [110, 'var', 'b'], [66, 'b', 3],
        [110, 'var', 'c'], [66, 'c', 7],
        [88, 'a', 'b'],       // register = 8
        [66, 'a', '?'],       // a = 8
        [88, 'a', 'c']        // register = 8 + 7 = 15
    ]);
    assertEqual(result.register, 15, "chained additions work correctly");
    assertEqual(result.variable['a'], 8, "intermediate result stored");
})();

console.log("\nTest: overwriting variables");
(function() {
    const result = executeVM([
        [110, 'var', 'x'],
        [66, 'x', "first"],
        [66, 'x', "second"]
    ]);
    assertEqual(result.variable['x'], "second", "later assignment overwrites");
})();

// --- Summary ---
console.log(`\n${"=".repeat(40)}`);
console.log(`Results: ${passed} passed, ${failed} failed, ${passed + failed} total`);
if (failed > 0) {
    process.exit(1);
} else {
    console.log("All tests passed!");
    process.exit(0);
}
