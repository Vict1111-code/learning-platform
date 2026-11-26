## matrix_display

### Instructions

Complete the `Matrix` struct below.

You will need to create the `new` associated function which initializes the struct.

You will also need to implement the `std::fmt::Display` trait, so that it prints like the example in the usage.

### Expected Functions and Struct

```rust
use std::fmt;

#[derive(Debug, Clone)]
pub struct Matrix(pub Vec<Vec<i32>>);

impl Matrix {
    pub fn new(slice: &[&[i32]]) -> Self {
        todo!()
    }
}

impl fmt::Display for Matrix {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        todo!()
    }
}
```

### Usage

Here is a possible program to test your function:

```rust
use matrix_display::*;

fn main() {
    let matrix = Matrix::new(&[&[1, 2, 3], &[4, 5, 6], &[7, 8, 9]]);
    println!("{}", matrix);
}
```

And its output:

```console
$ cargo run
(1 2 3)
(4 5 6)
(7 8 9)
$
```


---

## Reconstruction learning guide (editorial; original source above unchanged)

### Prerequisites

Complete Rust fundamentals covering functions, borrowing, arrays/collections and source-level type signatures. For `matrix_display`, complete introductory traits; for `macro_map`, review macro_rules syntax and crate/module paths.

## Skills, Tech Stack & Concepts

Rust APIs, ownership, compilation, standard library abstractions, edge-case testing and algorithm reasoning. **Focus:** Use Display trait and fmt::Formatter to render a nested vector matrix.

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

[Official original statement](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/matrix_display/README.md); original Git blob `73944e52ad5567af8377d2eec9d4a25238981551`. Original statement before this divider is unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
