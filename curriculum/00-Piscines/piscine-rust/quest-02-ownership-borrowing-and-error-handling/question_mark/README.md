## question_mark

### Instructions

Create the following structures. Each has one field:

- `One`: `first_layer` with type `Option<Two>`.
- `Two`: `second_layer` with type `Option<Three>`
- `Three`: `third_layer` with type `Option<Four>`
- `Four`: `fourth_layer` with type `Option<u16>`.

You must also create a **function** associated to the structure `One` called `get_fourth_layer`, which should return the `fourth_layer` value in the `Four` structure.

### Expected Function and structures

```rust
pub struct One {
    // expected public fields
}
pub struct Two {
    // expected public fields
}
pub struct Three {
    // expected public fields
}
pub struct Four {
    // expected public fields
}

impl One {
    pub fn get_fourth_layer(self) -> Option<u16> {
        todo!()
    }
}
```

### Usage

Here is a program to test your function:

```rust
use question_mark::*;

fn main() {
    let a = One {
        first_layer: Some(Two {
            second_layer: Some(Three {
                third_layer: Some(Four {
                    fourth_layer: Some(1000)
                })
            })
        })
    };

    println!("{:?}", a.get_fourth_layer());
}
```

And its output:

```console
$ cargo run
Some(1000)
$
```

### Notions

- [Unpacking options with ?](https://doc.rust-lang.org/stable/rust-by-example/error/option_unwrap/question_mark.html)

---

## Skills, Tech Stack & Concepts

- **Original task focus:** Create the following structures. Each has one field: - One : first_layer with type Option<Two> . - Two : second_layer with type Option<Three> - Three : third_layer with type Option<Four> - Four : fourth_layer with type Option<u16>
- **Concepts:** Option and Result, pattern matching and safe error handling.
- **Tech stack:** Rust, Cargo and Rust standard library subject to task constraints.
- **Prerequisites:** Values, variables, borrowing basics, ownership and type checking.
- **Learning outcome:** Explain the compiler's ownership and borrow rules, implement the exact function API, handle errors without unnecessary panics and test edge cases.
- **Estimated difficulty:** Beginner–Intermediate (provisional).

## Learning Resources

- [Rust Book: Ownership](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html)
- [Rust Book: Error Handling](https://doc.rust-lang.org/book/ch09-00-error-handling.html)
- [Rust By Example](https://doc.rust-lang.org/rust-by-example/)

---

**Navigation:** [↑ Quest 2](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
