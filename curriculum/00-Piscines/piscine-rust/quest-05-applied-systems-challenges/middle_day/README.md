## middle_day

### Instructions

Use the [`chrono`](https://docs.rs/chrono/0.4.40/chrono) crate to create a **function** named `middle_day`. It accepts a year, and returns the weekday of the middle day of that year, wrapped in an `Option`.

Years with an even number of days do not have an exact single middle day, and thus should return `None`.

### Expected Function

```rs
pub fn middle_day(year: u32) -> Option<chrono::Weekday> {
    todo!()
}
```

### Usage

Here is a program to test your function:

```rs
use middle_day::*;

fn main() {
    println!("{:?}", middle_day(1022));
}
```

And its output:

```sh
$ cargo run
Some(Tue)
$
```

### Notions:

- [chrono-0.4.40](https://docs.rs/chrono/0.4.40/chrono)

---

## Skills, Tech Stack & Concepts

- **Task focus:** Use the [ chrono ](https://docs.rs/chrono/0.4.40/chrono) crate to create a function named middle_day . It accepts a year, and returns the weekday of the middle day of that year, wrapped in an Option . Years with an even 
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

**Navigation:** [↑ Quest 5](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
