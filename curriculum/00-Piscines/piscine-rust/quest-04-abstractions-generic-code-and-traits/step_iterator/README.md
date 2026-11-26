## step_iterator

### Instructions

- Create an `Iterator` (by implementing the `std::iter::Iterator` trait) that iterates through the values from `beg` to `end` (including end) in the indicated `steps`.

  - The name of your iterator will be `StepIterator` and it must be generic so you can use any integer value: i8,..,i64, u8,..,u64 or floating point number f32,..,f64

  - If the steps do not allow to attain the end of the sequence, only the last value inferior to the end of the series will be returned (See Usage)

- Define the associated function: `new` which creates a new Step iterator:

### Expected Functions and Structures

```rust
pub struct StepIterator<T> {
...
}

use std::ops::Add;
impl StepIterator<T> {
	pub fn new(beg: T, end: T, step: T) -> Self {
	}
}

impl std::iter::Iterator for StepIterator<T> {
}
```

### Usage

Here is a program to test your function.

```rust
use step_iterator::*;

fn main() {
	for v in StepIterator::new(0, 100, 10) {
		print!("{},", v);
	}
	println!();

	for v in StepIterator::new(0, 100, 12) {
		print!("{},", v)
	}
	println!();
}
```

And its output:

```console
$ cargo run
0,10,20,30,40,50,60,70,80,90,100,
0,12,24,36,48,60,72,84,96,
$
```


---

## Reconstruction learning guide (editorial; original statement above preserved)

### Prerequisites

Review Rust borrowing, arrays, collections, structs, generics and interfaces as applicable. For `roman_numbers_iter`, **complete `roman_numbers` first**: the official instructions explicitly require its code. For `matrix_determinant`, review determinants of 2×2 matrices before 3×3. For `step_iterator`, review `Iterator` and numeric operator bounds.

## Skills, Tech Stack & Concepts

Rust standard-library types, original function and trait signatures, iteration, error boundaries, code reuse, algorithmic complexity, source-preservation. **Focus:** Generic numeric iterators, inclusive bounds and step semantics.

### Learning milestones and independent checks

1. Review the unchanged original expected type/signature and all source examples.
2. Identify input domains, boundary cases, empty or unequal input sizes where relevant.
3. Implement against the original contract without changing the supplied task or runner.
4. Explain ownership, generic type bounds and algorithm correctness for your implementation.

### Audit and source limitations

The pinned first-party directory has no public `audit/` folder. These checks are editorial learning suggestions, not claimed hidden assessor requirements. Some original source examples may omit trait bounds or public type details; preserve them and research compile-compatible implementations independently.

## Learning Resources

- [Rust Book — collections](https://doc.rust-lang.org/book/ch08-00-common-collections.html)
- [Rust Book — traits](https://doc.rust-lang.org/book/ch10-02-traits.html)
- [Iterator trait](https://doc.rust-lang.org/std/iter/trait.Iterator.html)
- [Rust testing](https://doc.rust-lang.org/book/ch11-00-testing.html)

### Official source provenance

[First-party original README](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/step_iterator/README.md); original Git blob SHA `8da1adae485a1cf9fa2b57064aa6aa33a578c0a7`. Text above the divider remains the original instruction.

---

**Navigation:** [↑ Quest 4](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
