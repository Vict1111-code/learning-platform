## scytale_cipher

### Instructions

Create a **function** which creates a scytale cipher (also known as spartan cipher).

In practice, it is represented by a strip wrapped around a cylinder. The message is written across the loops of the strip (not along the strip). The message becomes _coded_ if the radius of the cylinder changes, or the strip is removed from the cylinder.

Your function should recreate the scytale cipher, so that the `&str` represents the message, and the `usize` represents the number of times the strip is wrapped around the cylinder.

### Example

**size 6:** `"scytale Code"` -> `"sec yCtoadle"`

```console
--------------------------------
  |s|  |c|  |y|  |t|  |a|  |l|
  |e|  | |  |C|  |o|  |d|  |e|
--------------------------------
```

**size 8:** `"scytale Code"` -> `"sCcoydtea l e"`

```console
------------------------------------------
  |s|  |c|  |y|  |t|  |a|  |l|  |e|  | |
  |C|  |o|  |d|  |e|  | |  | |  | |  | |
------------------------------------------
```

### Expected Functions

```rust
pub fn scytale_cipher(message: &str, i: usize) -> String {
    todo!()
}
```

### Usage

Here is a program to test your function

```rust
use scytale_cipher::scytale_cipher;

fn main() {
    println!("\"scytale Code\" size=6 -> {:?}", scytale_cipher("scytale Code", 6));
    println!("\"scytale Code\" size=8 -> {:?}", scytale_cipher("scytale Code", 8));
}
```

And its output

```console
$ cargo run
"scytale Code" size=6 -> "sec yCtoadle"
"scytale Code" size=8 -> "sCcoydtea l e"
$
```

---

## Skills, Tech Stack & Concepts

- **Original task focus:**  scytale_cipher Instructions Create a function which creates a scytale cipher (also known as spartan cipher). In practice, it is represented by a strip wrapped around a cylinder. The message is written across the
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
