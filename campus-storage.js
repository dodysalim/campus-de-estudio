/* A single, failure-safe boundary around browser storage for the static app. */
(function exposeCampusStorage(window) {
  "use strict";

  function createJsonStorage(storage) {
    return Object.freeze({
      getJson(key, fallback) {
        try {
          const raw = storage.getItem(key);
          return raw === null ? fallback : JSON.parse(raw);
        } catch {
          return fallback;
        }
      },

      setJson(key, value) {
        try {
          const serialized = JSON.stringify(value);
          if (typeof serialized !== "string") return false;
          storage.setItem(key, serialized);
          return true;
        } catch {
          return false;
        }
      },

      remove(key) {
        try {
          storage.removeItem(key);
          return true;
        } catch {
          return false;
        }
      },
    });
  }

  window.CampusStorage = createJsonStorage({
    getItem: (key) => window.localStorage.getItem(key),
    setItem: (key, value) => window.localStorage.setItem(key, value),
    removeItem: (key) => window.localStorage.removeItem(key),
  });
})(window);
