# JavaScript Piscine — Exam bank (checkpoints)

Exams, also called **checkpoints**, are timed individual tests in the 01Edu Piscine. Their exercises are kept here, separate from the numbered quests and from the [raids](../raids/README.md). Each folder holds the exact official statement and any original files from [`01-edu/public@cf255dd8`](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects), with **no editorial guide**, so practice stays close to exam conditions.

**28 exercises.** These are the official `js-*` subjects, written in checkpoint format (one expected function each) and absent from the JS Piscine quests. Other absent JS subjects — Node.js `.mjs` scripts, beginner story lessons and video DOM lessons — are **not** exams and are tracked separately in [`OFFICIAL-CATALOG-RECONCILIATION.md`](../../../OFFICIAL-CATALOG-RECONCILIATION.md).

How to practise: finish the quests first, then pick exercises at random, set a timer, write the solution without notes, and test it against the examples in the statement.

| Exercise | Task (first line of the official statement) |
|---|---|
| [`js-array-chunk-reversal`](./js-array-chunk-reversal/README.md) | Write a function that takes an array `arr` and an integer `chunkSize` (where chunkSize > 0). The function should reverse the elements… |
| [`js-character-maker`](./js-character-maker/README.md) | Write a function `createCurriedCharacterCreator(initialCharacter)` that: |
| [`js-deep-clone`](./js-deep-clone/README.md) | Write a function `deepClone(obj)` that takes an object and returns a **deep clone** of it. The function should recursively copy all… |
| [`js-deep-equal`](./js-deep-equal/README.md) | Write a function `deepEqual(obj1, obj2)` that checks whether two objects are **deeply equal**. Two objects are considered deeply equal if: |
| [`js-deep-find`](./js-deep-find/README.md) | Write a function `deepFind(obj, path)` that retrieves a deeply nested value from an object. The `path` is provided as a string using… |
| [`js-deep-freeze`](./js-deep-freeze/README.md) | Write a function `deepFreeze(obj)` that makes an object **completely immutable**, preventing any modifications at all levels. |
| [`js-divisor-finder`](./js-divisor-finder/README.md) | Write a function that takes an integer `n` and returns an array containing all of its positive divisors excluding itself. A divisor is a… |
| [`js-election-mix`](./js-election-mix/README.md) | Write a function `createCurriedFilterAndMap(criteria, mapper)` that: |
| [`js-even-sum`](./js-even-sum/README.md) | Write a function that takes an integer `n` and returns the sum of all even numbers from 0 to `n` . |
| [`js-exam-grader`](./js-exam-grader/README.md) | Write a function `examGrader(timeout, exercises)` that: |
| [`js-factorial`](./js-factorial/README.md) | Write a function that takes an `integer` as an argument and returns the factorial of that number. The factorial of a non-negative… |
| [`js-fibonacci`](./js-fibonacci/README.md) | Write a function that takes an `integer` `n` as an argument and returns the `n`th number in the Fibonacci sequence. The sequence starts… |
| [`js-final-attempt`](./js-final-attempt/README.md) | Write a function `FinalAttempt(callback, count)` that: |
| [`js-flat-object`](./js-flat-object/README.md) | Write a function `flattenAndMap(obj, mapper)` that: |
| [`js-flatten-object`](./js-flatten-object/README.md) | Write a function `flattenObject(obj)` that flattens a nested object into a single-level object where keys represent the nested path… |
| [`js-grid-word-finder`](./js-grid-word-finder/README.md) | Write a function gridWordsFinder(grid, words) that takes a 2D grid of characters and an array of words. Finds and returns all words from… |
| [`js-grid-word-finder2`](./js-grid-word-finder2/README.md) | Write a function `gridWordFinder2(grid, word)` that: |
| [`js-object-lab`](./js-object-lab/README.md) | Write a function `mergeAndTransform(objects, transforms)` that: |
| [`js-palindromic-chains`](./js-palindromic-chains/README.md) | Write a function `palindromicChain(numbers)` that takes an array of integers, checks if each number is a palindrome, repeatedly adds it… |
| [`js-perfect-num`](./js-perfect-num/README.md) | Write a function that takes an integer `n` and returns `true` if it is a perfect number, and `false` otherwise. A perfect number is a… |
| [`js-pipeline`](./js-pipeline/README.md) | Write a function `pipeline(initialValue, pipeline)` that: |
| [`js-sentence-pyramid`](./js-sentence-pyramid/README.md) | Write a function that takes a string `sentence` and prints a sentence pyramid where each line adds one more word from the sentence. Each… |
| [`js-sleep-breaker`](./js-sleep-breaker/README.md) | Write a function `sleepBreaker(delay, breaker)` that: |
| [`js-snakepath-validator`](./js-snakepath-validator/README.md) | Write a function `isSnakePath(grid)` that: |
| [`js-swappable-object`](./js-swappable-object/README.md) | Write a function `swappableObject(obj)` that takes an object and returns a new object where keys and values are automatically swappable… |
| [`js-transform-keys`](./js-transform-keys/README.md) | Write a function `transformKeys(obj, transformFn)` that recursively applies a transformation function to all keys of an object. |
| [`js-trap-object`](./js-trap-object/README.md) | Write a function `trapObject(obj, fn)` that takes an object and a function. The returned object should behave normally but **run `fn`… |
| [`js-zoo-race`](./js-zoo-race/README.md) | Write two functions, `animal` and `zooRace`, to simulate a race between animals: |

Source hashes: [`RECOVERED-EXAM-BANKS-2026-11-25.json`](../../../RECOVERED-EXAM-BANKS-2026-11-25.json). Recovered 2026-11-25.
