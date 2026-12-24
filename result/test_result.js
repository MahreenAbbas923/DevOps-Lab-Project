const test = require('node:test');
const assert = require('node:assert/strict');
const collectVotesFromResult = require('./votes');

// TC-04: Verify zero votes
test('No votes available', () => {
    const result = { rows: [] };

    assert.deepEqual(
        collectVotesFromResult(result),
        { a: 0, b: 0 }
    );
});

// TC-05: Verify both voting options
test('Correct votes for both options', () => {
    const result = {
        rows: [
            { vote: 'a', count: '12' },
            { vote: 'b', count: '5' }
        ]
    };

    assert.deepEqual(
        collectVotesFromResult(result),
        { a: 12, b: 5 }
    );
});

// TC-06: Verify single voting option
test('Only one option receives votes', () => {
    const result = {
        rows: [
            { vote: 'b', count: '7' }
        ]
    };

    assert.deepEqual(
        collectVotesFromResult(result),
        { a: 0, b: 7 }
    );
});
