const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const adapterSource = fs.readFileSync(
  path.join(__dirname, '..', 'web', 'assets', 'js', 'campus-storage.js'),
  'utf8',
);

function makeStorage(overrides = {}) {
  const values = new Map();
  const backing = {
    getItem(key) {
      return values.has(key) ? values.get(key) : null;
    },
    setItem(key, value) {
      values.set(key, String(value));
    },
    removeItem(key) {
      values.delete(key);
    },
  };
  return Object.assign(backing, overrides);
}

function loadAdapter(storage = makeStorage()) {
  const window = { localStorage: storage };
  vm.runInNewContext(adapterSource, { window });
  return window.CampusStorage;
}

test('returns the caller fallback when a key is missing', () => {
  const store = loadAdapter();
  const fallback = { xp: 0 };

  assert.strictEqual(store.getJson('progress', fallback), fallback);
});

test('round-trips JSON values and removes a key', () => {
  const store = loadAdapter();
  const value = { xp: 12, answers: ['a', 'b'] };

  assert.equal(store.setJson('progress', value), true);
  assert.deepEqual(JSON.parse(JSON.stringify(store.getJson('progress'))), value);
  assert.equal(store.remove('progress'), true);
  assert.equal(store.getJson('progress', null), null);
});

test('falls back safely when stored JSON is malformed', () => {
  const storage = makeStorage({ getItem: () => '{invalid json' });
  const store = loadAdapter(storage);
  const fallback = {};

  assert.strictEqual(store.getJson('progress', fallback), fallback);
});

test('keeps the app usable when browser storage is blocked', () => {
  const blocked = () => { throw new Error('storage unavailable'); };
  const store = loadAdapter(makeStorage({
    getItem: blocked,
    setItem: blocked,
    removeItem: blocked,
  }));

  assert.deepEqual(JSON.parse(JSON.stringify(store.getJson('progress', {}))), {});
  assert.equal(store.setJson('progress', { xp: 1 }), false);
  assert.equal(store.remove('progress'), false);
});

test('rejects values that cannot be serialized without throwing', () => {
  const store = loadAdapter();
  const circular = {};
  circular.self = circular;

  assert.equal(store.setJson('progress', circular), false);
  assert.equal(store.setJson('progress', undefined), false);
});
