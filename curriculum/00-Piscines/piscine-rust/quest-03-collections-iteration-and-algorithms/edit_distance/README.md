## edit_distance

### Instructions

Create a **function** named `edit_distance`, which calculates the minimum number of changes (insertions, deletions and/or substitutions) which are needed to transform the `source` string to the `target` string.

### Expected Function

```rust
pub fn edit_distance(source: &str, target: &str) -> usize {
}
```

### Usage

Here is a program to test your function.

```rust
use edit_distance::*;

fn main() {
    let source = "alignment";
    let target = "assignment";

    println!(
        "It's necessary to make {} change(s) to {:?} to get {:?}",
        edit_distance(source, target),
        source,
        target
    );
}
```

And its output:

```console
$ cargo run
It's necessary to make 2 change(s) to "alignment" to get "assignment"
$
```

### Notions

[Edit Distance (Wikipedia)](https://en.wikipedia.org/wiki/Edit_distance)

---

## Skills, Tech Stack & Concepts

- **Original task focus:** Create a function named edit_distance , which calculates the minimum number of changes (insertions, deletions and/or substitutions) which are needed to transform the source string to the target string. 
- **Concepts:** functions, recursion, collections, types and Rust borrowing rules.
- **Tech stack:** Rust, Cargo and Rust standard library subject to task constraints.
- **Prerequisites:** Values, variables, borrowing basics, ownership and type checking.
- **Learning outcome:** Explain the compiler's ownership and borrow rules, implement the exact function API, handle errors without unnecessary panics and test edge cases.
- **Estimated difficulty:** Beginner–Intermediate (provisional).

## Learning Resources

- [Rust Book: Ownership](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html)
- [Rust Book: Error Handling](https://doc.rust-lang.org/book/ch09-00-error-handling.html)
- [Rust By Example](https://doc.rust-lang.org/rust-by-example/)

---

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
