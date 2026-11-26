## searching

### Instructions

Complete the function `search`. It should return the index of the **last** element which matches `key` in the array.

### Expected functions

```rust
pub fn search(array: &[i32], key: i32) -> Option<usize> {
    todo!()
}
```

### Usage

Here is a program to test your function.

```rust
use searching::*;

fn main() {
    let ar = [1, 3, 4, 6, 8, 9, 11, 8];
    let f = search(&ar, 8);
    println!(
        "the element 8 is last in the position {:?} in the array {:?}",
        f, ar
    );
}
```

And its output:

```console
$ cargo run
the element 8 is last in the position Some(7) in the array [1, 3, 4, 6, 8, 9, 11, 8]
$
```

### Notions

- [patterns](https://doc.rust-lang.org/book/ch18-00-patterns.html)

---

## Skills, Tech Stack & Concepts

- **Task focus:** Complete the function search . It should return the index of the last element which matches key in the array. 
- **Concepts:** algorithmic reasoning, search, strings and complexity.
- **Tech stack:** Rust, Cargo and standard collections / approved crates.
- **Prerequisites:** Ownership, borrowing, loops, arrays, vectors and functions.
- **Expected learning:** Demonstrate type-safe data manipulation, understand ownership across iteration, test normal and pathological cases and justify algorithmic complexity.
- **Difficulty:** Intermediate (provisional).

## Learning Resources

- [Rust Book: Collections](https://doc.rust-lang.org/book/ch08-00-common-collections.html)
- [Rust By Example: Iterators](https://doc.rust-lang.org/rust-by-example/trait/iter.html)
- [Rust standard library](https://doc.rust-lang.org/std/)

---

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
