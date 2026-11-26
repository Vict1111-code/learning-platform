## score

### Instructions

Let's play a little.

Create a function named `score` that given a `&str`, computes the score for that given string as a `u64`.

Each letter has a value, you just have to sum the values of the letters in the given string. Each letter has its own assigned value, independently of being uppercase or lowercase.

This table showcases the assigned value for each letter:

| Letter                       | Value |
| ---------------------------- | :---: |
| A, E, I, O, U, L, N, R, S, T |   1   |
| D, G                         |   2   |
| B, C, M, P                   |   3   |
| F, H, V, W, Y                |   4   |
| K                            |   5   |
| J, X                         |   8   |
| Q, Z                         |  10   |

### Expected functions

> You'll need to work out the function signature for yourself.

### Usage

Here is a program to test your function.

```rust
use scores::*;

fn main() {
    println!("{}", score("a"));
    println!("{}", score("ã ê Á?"));
    println!("{}", score("ThiS is A Test"));
}
```

And its output

```console
$ cargo run
1
0
14
$
```

### Notions

- [patterns](https://doc.rust-lang.org/book/ch18-00-patterns.html)

---

## Skills, Tech Stack & Concepts

- **Source focus:**  score Instructions Let's play a little. Create a function named score that given a &str , computes the score for that given string as a u64 . Each letter has a value, you just have to sum the values of the lett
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
