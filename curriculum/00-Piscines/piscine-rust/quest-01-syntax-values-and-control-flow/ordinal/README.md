## ordinal

### Instructions

Complete the function `num_to_ordinal`. It returns the ordinal number for a given cardinal number.

### Expected functions

```rust
pub fn num_to_ordinal(x: u32) -> String {

}
```

### Usage

Here is a program to test your function.

```rust
use ordinal::*;

fn main() {
    println!("{}", num_to_ordinal(1));
    println!("{}", num_to_ordinal(22));
    println!("{}", num_to_ordinal(43));
    println!("{}", num_to_ordinal(47));
}
```

And its output

```console
$ cargo run
1st
22nd
43rd
47th
$
```

---

## Skills, Tech Stack & Concepts

- **Source focus:** Complete the function num_to_ordinal . It returns the ordinal number for a given cardinal number. 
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
