## groceries

### Instructions

Create a **function** named `insert`, that inserts a new element at the end of the `Vec`.

Create another **function** named `at_index` that returns the value found at the index passed as an argument.

```rust
pub fn insert(vec: &mut Vec<String>, val: String) {
}

pub fn at_index(slice: &[String], index: usize) -> &str {
}
```

### Usage

Here is a possible program to test your function:

```rust
use groceries::*;

fn main() {
    let mut groceries = vec![
        "yogurt".to_string(),
        "panettone".to_string(),
        "bread".to_string(),
        "cheese".to_string(),
    ];
    insert(&mut groceries, String::from("nuts"));
    println!("groceries = {:?}", &groceries);
    println!("groceries[1] = {:?}", at_index(&groceries, 1));
}
```

And its output:

```console
$ cargo run
groceries = ["yogurt", "panettone", "bread", "cheese", "nuts"]
groceries[1] = "panettone"
$
```

### Notions

- [Common Collections](https://doc.rust-lang.org/stable/book/ch08-00-common-collections.html)
- [Vectors](https://doc.rust-lang.org/stable/book/ch08-01-vectors.html)

---

## Skills, Tech Stack & Concepts

- **Task focus:** Create a function named insert , that inserts a new element at the end of the Vec . Create another function named at_index that returns the value found at the index passed as an argument. 
- **Skills and concepts:** Rust application design, errors and program behavior.
- **Tech stack:** Rust, Cargo, standard collection APIs and source-permitted crates.
- **Prerequisites:** Rust borrowing, structs, enums, loops, collections and functions.
- **Expected learning:** Fulfill the given function contract, reason about ownership, test edge cases and explain complexity when appropriate.
- **Difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Rust Book](https://doc.rust-lang.org/book/)
- [Rust By Example](https://doc.rust-lang.org/rust-by-example/)
- [Rust standard library](https://doc.rust-lang.org/std/)

---

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
