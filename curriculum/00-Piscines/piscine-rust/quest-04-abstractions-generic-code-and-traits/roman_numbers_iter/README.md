## roman_numbers_iter

### Instructions

Implement the `Iterator` trait for the `RomanNumber` type. You should use the code from the previous exercise roman_numbers.

### Notions

- [Trait Iterator](https://doc.rust-lang.org/std/iter/trait.Iterator.html)

### Expected Functions

```rust
//...

impl Iterator for RomanNumber {}
```

### Usage

Here is a program to test your function.

```rust
use roman_numbers_iterator::RomanNumber;

fn main() {
	let mut number = RomanNumber::from(15);

	println!("{:?}", number);
	println!("{:?}", number.next());
}
```

And its output

```console
$ cargo run
RomanNumber([X, V])
Some(RomanNumber([X, V, I]))
$
```


---

## Reconstruction learning guide (editorial; original statement above preserved)

### Prerequisites

Review Rust borrowing, arrays, collections, structs, generics and interfaces as applicable. For `roman_numbers_iter`, **complete `roman_numbers` first**: the official instructions explicitly require its code. For `matrix_determinant`, review determinants of 2×2 matrices before 3×3. For `step_iterator`, review `Iterator` and numeric operator bounds.

## Skills, Tech Stack & Concepts

Rust standard-library types, original function and trait signatures, iteration, error boundaries, code reuse, algorithmic complexity, source-preservation. **Focus:** Implement Iterator over RomanNumber from the previous roman_numbers assignment.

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

[First-party original README](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/roman_numbers_iter/README.md); original Git blob SHA `4c9de39d328bc1ea991ef3e4c7df10ed68d15cf4`. Text above the divider remains the original instruction.

---

**Navigation:** [↑ Quest 4](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
