## lifetimes

### Instructions

Complete the `Person` struct with the fields and associated function described below. `new` should set the `age` to `0`.

### Expected Functions and Data Structures (Both need to be completed)

```rust
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Person {
    pub name: &str,
    pub age: u32,
}

impl Person {
    pub fn new(name: &str) -> Self {
        todo!()
    }
}
```

### Usage

Here is a program to test your function.

```rust
use lifetimes::*;

fn main() {
    let person = Person::new("Leo");

    println!("Person = {:?}", person);
}
```

And its output:

```console
$ cargo run
Person = Person { name: "Leo", age: 0 }
$
```

### Notions

- [lifetimes](https://doc.rust-lang.org/book/ch10-03-lifetime-syntax.html)

---

## Skills, Tech Stack & Concepts

- **Original task focus:** Complete the Person struct with the fields and associated function described below. new should set the age to 0 . 
- **Concepts:** move semantics, ownership and borrowing, references, lifetime safety.
- **Tech stack:** Rust, Cargo and Rust standard library subject to task constraints.
- **Prerequisites:** Values, variables, borrowing basics, ownership and type checking.
- **Learning outcome:** Explain the compiler's ownership and borrow rules, implement the exact function API, handle errors without unnecessary panics and test edge cases.
- **Estimated difficulty:** Beginner–Intermediate (provisional).

## Learning Resources

- [Rust Book: Ownership](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html)
- [Rust Book: Error Handling](https://doc.rust-lang.org/book/ch09-00-error-handling.html)
- [Rust By Example](https://doc.rust-lang.org/rust-by-example/)

---

**Navigation:** [↑ Quest 2](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
