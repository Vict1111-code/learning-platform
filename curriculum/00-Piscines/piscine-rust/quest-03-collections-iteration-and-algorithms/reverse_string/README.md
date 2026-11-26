## reverse_string

### Instructions

Create a **function** named `rev_str` that takes a `&str` as a parameter, and returns a `String` with its letters reversed.

```rust
pub fn rev_str(input: &str) -> String {
}
```

### Usage

Here is a possible program to test your function :

```rust
use reverse_string::*;

fn main() {
    println!("{}", rev_str("Hello, world!"));
    println!("{}", rev_str("Hello, my name is Roman"));
    println!("{}", rev_str("I have a nice car!"));
    println!("{}", rev_str("How old are You"));
    println!("{}", rev_str("ex: this is an example água"));
}
```

And its output:

```console
$ cargo run
!dlrow ,olleH
namoR si eman ym ,olleH
!rac ecin a evah I
uoY era dlo woH
augá elpmaxe na si siht :xe
$
```

### Notions

- [Strings](https://doc.rust-lang.org/rust-by-example/std/str.html)
- [Primitive Type str](https://doc.rust-lang.org/std/primitive.str.html)
- [Primtive Type char](https://doc.rust-lang.org/std/primitive.char.html)
- [Module std::string](https://doc.rust-lang.org/std/string/index.html)

---

## Skills, Tech Stack & Concepts

- **Source focus:** Create a function named rev_str that takes a &str as a parameter, and returns a String with its letters reversed. 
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

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
