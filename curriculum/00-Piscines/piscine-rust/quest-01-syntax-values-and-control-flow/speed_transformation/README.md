## speed_transformation

### Instructions

Create a **function** that converts speed from km/h (kilometers per hour) and returns m/s (meters per second).

### Expected Function

```rust
pub fn km_per_hour_to_meters_per_second(km_h: f64) -> f64 {
}
```

### Usage

```rust
use speed_transformation::*;

fn main() {
    let km_h = 100.0;
    let m_s = km_per_hour_to_meters_per_second(km_h);
    println!("{} km/h is equivalent to {} m/s", km_h, m_s);
}
```

And its output:

```console
$ cargo run
100 km/h is equivalent to 27.77777777777778 m/s
$
```

---

## Skills, Tech Stack & Concepts

- **Source focus:** Create a function that converts speed from km/h (kilometers per hour) and returns m/s (meters per second). 
- **Core skills and concepts:** Rust structs, iteration, modularity and applied problem solving.
- **Tech stack:** Rust, Cargo, standard library and source-allowed crates.
- **Prerequisites:** Rust syntax, ownership, borrowing, structs, functions and collection processing.
- **Expected outcomes:** Decompose the problem into clear functions, implement exactly the stated API, test edge cases and discuss correctness and complexity.
- **Estimated difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Rust Book](https://doc.rust-lang.org/book/)
- [Rust by Example](https://doc.rust-lang.org/rust-by-example/)
- [Rust standard collections](https://doc.rust-lang.org/std/collections/)

---

**Navigation:** [↑ Quest 1](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
