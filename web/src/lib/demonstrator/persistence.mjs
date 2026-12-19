const databaseName = 'tgcv-integrated-demonstrator';
const objectStore = 'case-revisions';

function openDatabase(indexedDB) {
  return new Promise((resolve, reject) => {
    const request = indexedDB.open(databaseName, 1);
    request.onupgradeneeded = () => request.result.createObjectStore(objectStore);
    request.onblocked = () => reject(new Error('DATABASE_UPGRADE_BLOCKED'));
    request.onerror = () => reject(request.error);
    request.onsuccess = () => resolve(request.result);
  });
}

export function indexedPersistence(indexedDB, key = 'active') {
  async function transact(mode, run) {
    const database = await openDatabase(indexedDB);
    try {
      return await new Promise((resolve, reject) => {
        const transaction = database.transaction(objectStore, mode);
        let value;
        let failure;
        transaction.oncomplete = () => resolve(value);
        transaction.onabort = () =>
          reject(failure ?? transaction.error ?? new Error('TRANSACTION_ABORTED'));
        transaction.onerror = () => reject(transaction.error);
        const store = transaction.objectStore(objectStore);
        const request = store.get(key);
        request.onsuccess = () => {
          try {
            value = run(request.result ?? null, store);
          } catch (error) {
            failure = error;
            transaction.abort();
          }
        };
      });
    } finally {
      database.close();
    }
  }

  return {
    load: () => transact('readonly', (value) => value),
    save: (snapshot, expected) =>
      transact('readwrite', (current, store) => {
        if ((current?.token ?? null) !== expected) throw new Error('REVISION_CONFLICT');
        store.put(snapshot, key);
        return snapshot.token;
      }),
  };
}
