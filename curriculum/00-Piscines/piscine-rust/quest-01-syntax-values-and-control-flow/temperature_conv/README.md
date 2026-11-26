## temperature_conv

### Instructions

Write two functions which convert temperatures from `fahrenheit` to `celsius` and the other way around.

To pass this exercise you must use (9/5) in **both** functions.

### Expected functions

```rust
pub fn fahrenheit_to_celsius(f: f64) -> f64 {
}

pub fn celsius_to_fahrenheit(c: f64) -> f64 {
}
```

### Example

```rust
use temperature_conv::*;

fn main() {
    println!("{} F = {} C", -459.67, fahrenheit_to_celsius(-459.67));
    println!("{} C = {} F", 0.0, celsius_to_fahrenheit(0.0));
}
```

And its output:

```console
$ cargo run
-459.67 F = -273.15 C
0 C = 32 F
$
```

---

## Skills, Tech Stack & Concepts

- **Task focus:** Write two functions which convert temperatures from fahrenheit to celsius and the other way around. To pass this exercise you must use (9/5) in both functions. 
- **Concepts:** Applied Rust programming, error handling, collections, algorithmic reasoning and data modeling as required by the source.
- **Tech stack:** Rust, Cargo and task-specified standard library or crates.
- **Prerequisites:** Ownership, borrowing, structs/enums, collections, iteration and testing.
- **Expected outcomes:** Implement the exact behavior, consider boundary conditions, produce test evidence and explain the ownership and type decisions.
- **Estimated difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Rust Book](https://doc.rust-lang.org/book/)
- [Rust By Example](https://doc.rust-lang.org/rust-by-example/)
- [Rust standard library](https://doc.rust-lang.org/std/)

---

**Navigation:** [↑ Quest 1](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
