## hashing

### Instructions

Given a list of integers write three **functions**.

- `mean`: that calculates the mean (the average value) of all the values in the list.

- `median`: that calculates the median (for a sorted list, it is the value in the middle). If there is an even amount of numbers in the list, the middle pair must be determined, added together, and divided by two to find the median value.

- `mode` that calculates the mode (the value that appears more often).

### Expected Functions

```rust
pub fn mean(list: &[i32]) -> f64 {
}

pub fn median(list: &[i32]) -> i32 {
}

pub fn mode(list: &[i32]) -> i32 {
}
```

### Usage

Here is a program to test your function.

```rust
use hashing::*;

fn main() {
    let v = [4, 7, 5, 2, 5, 1, 3];

    println!("mean {}", mean(&v));
    println!("median {}", median(&v));
    println!("mode {}", mode(&v));
}

```

And its output;

```console
$ cargo run
mean 3.857142857142857
median 4
mode 5
$
```

### Notions

- [hash maps](https://doc.rust-lang.org/book/ch08-03-hash-maps.html)

---

## Skills, Tech Stack & Concepts

- **Original task focus:** Given a list of integers write three functions . - mean : that calculates the mean (the average value) of all the values in the list. - median : that calculates the median (for a sorted list, it is the value in the middle). If the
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
