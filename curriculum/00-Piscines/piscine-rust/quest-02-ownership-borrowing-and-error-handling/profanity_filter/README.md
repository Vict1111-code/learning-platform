## profanity-filter

### Instructions

Generally it is more desirable to catch the failure of some parts of a program instead of panicking.

For this exercise you will have to create a message blocker.

You will need to create a **function** named `check_ms` which accepts a string and returns a `Result`. It should return an error with the message `"ERROR: illegal"` if the message is either empty or contains the word `stupid`. Otherwise, it should return the content of the message.

##### Expected Function

```rust
pub fn check_ms(message: &str) -> Result<&str, &str> {
    todo!()
}
```

### Usage

Here is a program to test your function

```rust
use profanity_filter::*;

fn main() {
    ["hello there", "", "you are stupid", "stupid"]
        .into_iter()
        .for_each(|m| println!("{:?}", check_ms(m)));
}
```

And its output:

```console
$ cargo run
Ok("hello there")
Err("ERROR: illegal")
Err("ERROR: illegal")
Err("ERROR: illegal")
$
```

### Notions

- [Result Definition](https://doc.rust-lang.org/stable/book/ch09-02-recoverable-errors-with-result.html?highlight=result#recoverable-errors-with-result)

---

## Skills, Tech Stack & Concepts

- **Source focus:**  profanity-filter Instructions Generally it is more desirable to catch the failure of some parts of a program instead of panicking. For this exercise you will have to create a message blocker. You will need to creat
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

**Navigation:** [↑ Quest 2](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
