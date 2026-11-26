## cipher

### Instructions

The Atbash cipher is an encryption method in which each letter of a word is replaced by its mirror letter in the alphabet.

Your objective is to create a **function** named `cipher` which must return a `Result`.

`cipher` should compare the original string with a ciphered string. It should return an empty value (`()`) if the cipher is correct. If the cipher is incorrect it should return the error type `CipherError` with the expected cipher (`expected: String`).

### Expected Function and structure

```rust
#[derive(Debug, PartialEq)]
pub struct CipherError {
    // expected public fields
}

pub fn cipher(original: &str, ciphered: &str) -> Result<(), CipherError> {
    todo!()
}
```

### Usage

Here is a program to test your function:

```rust
use cipher::*;

fn main() {
    println!("{:?}", cipher("1Hello 2world!", "1Svool 2dliow!"));
    println!("{:?}", cipher("1Hello 2world!", "svool"));
}
```

And its output:

```console
$ cargo run
Ok(())
Err(CipherError { expected: "1Svool 2dliow!" })
$
```

---

## Skills, Tech Stack & Concepts

- **Original task focus:**  cipher Instructions The Atbash cipher is an encryption method in which each letter of a word is replaced by its mirror letter in the alphabet. Your objective is to create a function named cipher which must ret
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
