## macro_map

### Instructions

Create a macro rule called `hash_map!` to initialize and optionally populate `std::collections::HashMap`, similarly to what `vec!` does for `Vec`.

> Your macro should work with or without a leading comma as do the language's list standard macros work.

> Your macro should also be able to work without the need to explicitly import `std::collections::HashMap` outside of its definition.

### Expected Macro

```rust
macro_rules! hash_map {
}
```

### Usage

Here is a possible program to test your function,

```rust
use macro_map::hash_map;
use std::collections::HashMap;

fn main() {
    let empty: HashMap<u32, u32> = hash_map![];
    println!("{:?}", empty);
    println!("{:?}", hash_map!['a' => 22, 'b' => 1, 'c' => 10]);
    println!(
        "{:?}",
        hash_map![
            "first" => hash_map![
                "Rob" => 32.2,
                "Gen" => 44.1,
                "Chris" => 10.,
            ],
            "second" => hash_map![]
        ]
    );
}
```

And its output:

```console
$ cargo run
{}
{'b': 1, 'a': 22, 'c': 10}
{"first": {"Rob": 32.2, "Gen": 44.1, "Chris": 10.0}, "second": {}}
$
```


---

## Reconstruction learning guide (editorial; original source above unchanged)

### Prerequisites

Complete Rust fundamentals covering functions, borrowing, arrays/collections and source-level type signatures. For `matrix_display`, complete introductory traits; for `macro_map`, review macro_rules syntax and crate/module paths.

## Skills, Tech Stack & Concepts

Rust APIs, ownership, compilation, standard library abstractions, edge-case testing and algorithm reasoning. **Focus:** Implement hash_map! macro_rules and validate nested forms and paths.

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

[Official original statement](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/macro_map/README.md); original Git blob `42fa581f6ee0eb93efbac3fca10513ecd8592d9d`. Original statement before this divider is unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
