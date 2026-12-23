const CounterModule = (() => {
  let count = 0;
  return {
    inc: () => ++count,
    get: () => count
  };
})();
