## capitalizing

### Instructions

Complete the `capitalize_first` **function** which converts the first letter of the string to uppercase.

Complete the `title_case` **function** which converts the first letter of each word in a string to uppercase.

Complete the `change_case` **function** which converts the uppercase letters of a string into lowercase, and the lowercase to uppercase.

### Expected Functions

```rust
pub fn capitalize_first(input: &str) -> String {
}

pub fn title_case(input: &str) -> String {
}

pub fn change_case(input: &str) -> String {
}
```

### Usage

Here is a program to test your functions.

```rust
use capitalizing::*;

fn main() {
    println!("{}", capitalize_first("joe is missing"));
    println!("{}", title_case("jill is leaving A"));
    println!("{}", change_case("heLLo THere"));
}
```

And its output

```console
$ cargo run
Joe is missing
Jill Is Leaving A
HEllO thERE
$
```

---

## Skills, Tech Stack & Concepts

- **Original task focus:** Complete the capitalize_first function which converts the first letter of the string to uppercase. Complete the title_case function which converts the first letter of each word in a string to uppercase. Complete the change_ca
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

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
