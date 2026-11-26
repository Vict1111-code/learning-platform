## adding

### Instructions

Create the function `add_curry`, which returns a closure.
The purpose is to 'curry' the add method to create more variations.

### Usage

Here is a program to test your function.

```rust
use adding::add_curry;

fn main() {
    let add10 = add_curry(-10);
    let add20 = add_curry(2066);
    let add30 = add_curry(300000);

    println!("{}", add10(5));
    println!("{}", add20(195));
    println!("{}", add30(5696));
}
```

And its output:

```console
$ cargo run
-5
2261
305696
$
```

---

## Skills, Tech Stack & Concepts

- **Task objective:** Create the function add_curry , which returns a closure. The purpose is to 'curry' the add method to create more variations. 
- **Concepts:** Rust primitive types, expressions, loops, arrays, tuples and function signatures as required by the task.
- **Tech stack:** Rust compiler, Cargo, terminal and source-permitted crates.
- **Prerequisites:** Programming fundamentals, Rust syntax and earlier quest exercises.
- **Expected learning:** Write type-correct Rust code, respect ownership rules, test boundary cases and explain control flow.
- **Difficulty:** Beginner–Intermediate (provisional).

## Learning Resources

- [Rust Book](https://doc.rust-lang.org/book/)
- [Rust By Example](https://doc.rust-lang.org/rust-by-example/)
- [Cargo Book](https://doc.rust-lang.org/cargo/)

---

**Navigation:** [↑ Quest 1](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
