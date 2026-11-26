## reverse_it

### Instructions

Create a function named `reverse_it`, that takes a number. It should return a string with the number reversed, followed by the original number. If the number is negative, a `-` should be added to the beginning of the string.

### Expected Functions

```rust
pub fn reverse_it(v: i32) -> String {
    todo!()
}
```

### Usage

Here is a program to test your function:

```rust
use reverse_it::*;

fn main() {
    println!("{}", reverse_it(123));
    println!("{}", reverse_it(-123));
}
```

And its output:

```console
$ cargo run
321123
-321123
$
```


---

## Reconstruction learning guide (editorial; original source above unchanged)

### Prerequisites

Complete Rust fundamentals covering functions, borrowing, arrays/collections and source-level type signatures. For `matrix_display`, complete introductory traits; for `macro_map`, review macro_rules syntax and crate/module paths.

## Skills, Tech Stack & Concepts

Rust APIs, ownership, compilation, standard library abstractions, edge-case testing and algorithm reasoning. **Focus:** Reverse signed integer digits into a string and append original digits; preserve sign behavior.

### Implementation checkpoints

1. Read the full original contract and preserve every required public API/type.
2. Identify and independently test valid, boundary and invalid input cases.
3. Implement without changing provided original examples.
4. Explain complexity, ownership implications and any original ambiguity.

### Assessment caveat

The pinned official subject directory contains no original public `audit/`; do not invent grading checks, solutions or unsupported dependencies.

## Learning Resources

- [The Rust Programming Language](https://doc.rust-lang.org/book/)
- [The Rust standard library](https://doc.rust-lang.org/std/)
- [Rust tests](https://doc.rust-lang.org/book/ch11-00-testing.html)

### Source provenance

[Official original statement](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/reverse_it/README.md); original Git blob `4f4e203a29f4e33001b0daadec67b08b1f149a46`. Original statement before this divider is unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
