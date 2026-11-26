## vehicles

### Instructions

At a border crossing, you want to keep a list of all the vehicles that are waiting to enter the country. You intend to keep a waiting list of the vehicles, but the vehicles can be one of two types: `Car` or `Truck`.

Create a function that receives an array of references to structures that implements the `Vehicle` trait, and returns all the models in an array of same size.

> Once again, ensure that all the function signatures and their respective generics and lifetimes are correct.

### Expected Functions and Structures

```rust
pub struct Car<'a> {
    pub plate_nbr: &'a str,
    pub model: &'a str,
    pub horse_power: u32,
    pub year: u32,
}

pub struct Truck<'a> {
    pub plate_nbr: &'a str,
    pub model: &'a str,
    pub horse_power: u32,
    pub year: u32,
    pub load_tons: u32,
}

pub trait Vehicle {
    fn model(&self) -> &str;
    fn year(&self) -> u32;
}

impl Vehicle for Truck<'_> {

}

impl Vehicle for Car<'_> {

}

pub fn all_models<N>(list: [_; N]) -> [&str; N] {
    todo!()
}
```

### Usage

Here is a program to test your function.

```rust
use border_cross::*;

fn main() {
    println!(
        "{:?}",
        all_models([
            &Car {
                plate_nbr: "A3D5C7",
                model: "Model 3",
                horse_power: 325,
                year: 2010,
            },
            &Truck {
                plate_nbr: "V3D5CT",
                model: "Ranger",
                horse_power: 325,
                year: 2010,
                load_tons: 40,
            },
        ])
    );
}
```

And its output

```console
$ cargo run
["Model 3", "Ranger"]
$
```

---

## Skills, Tech Stack & Concepts

- **Original task focus:**  vehicles Instructions At a border crossing, you want to keep a list of all the vehicles that are waiting to enter the country. You intend to keep a waiting list of the vehicles, but the vehicles can be one of two typ
- **Concepts:** Rust structs, enums, iterators, algorithm design and lifetimes.
- **Tech stack:** Rust, Cargo, compiler and relevant standard traits.
- **Prerequisites:** Rust ownership, types, structs/enums and functions; traits and generic syntax as appropriate.
- **Expected outcomes:** Implement a type-safe API, explain generic constraints and borrowing decisions, handle invalid states and test the original requirements.
- **Estimated difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Rust Book: Generics and Traits](https://doc.rust-lang.org/book/ch10-00-generics.html)
- [Rust Book: Closures](https://doc.rust-lang.org/book/ch13-01-closures.html)
- [Rust By Example](https://doc.rust-lang.org/rust-by-example/)

---

**Navigation:** [↑ Quest 5](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
