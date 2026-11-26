## ownership

### Instruction

Create a **function** named `first_subword`, that **moves** a string (takes ownership of it) and returns the first sub-word in it. You can mutate the original string. It should work for `camelCase`, `PascalCase`, and `snake_case`.

### Expected functions

```rust
pub fn first_subword(mut s: String) -> String {
}
```

### Usage

Here is a program to test your function:

```rust
use ownership::first_subword;

fn main() {
    let s1 = "helloWorld";
    let s2 = "snake_case";
    let s3 = "CamelCase";
    let s4 = "just";

    println!("first_subword({}) = {}", s1, first_subword(s1.to_owned()));
    println!("first_subword({}) = {}", s2, first_subword(s2.to_owned()));
    println!("first_subword({}) = {}", s3, first_subword(s3.to_owned()));
    println!("first_subword({}) = {}", s4, first_subword(s4.to_owned()));
}
```

And its output:

```console
$ cargo run
first_subword(helloWorld) = hello
first_subword(snake_case) = snake
first_subword(CamelCase) = Camel
first_subword(just) = just
$
```

### Notions

- [ownership](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html)

---

## Skills, Tech Stack & Concepts

- **Task focus:** Create a function named first subword , that moves a string (takes ownership of it) and returns the first sub-word in it. You can mutate the original string. It should work for camelCase , PascalCase , and snake case .
- **Core concepts:** Ownership, moves, borrowing and safe string manipulation.
- **Tech stack:** Rust, Cargo, terminal.
- **Prerequisites:** Basic tooling and foundational concepts from earlier quests; consult the original instructions for additional constraints.
- **Expected learning:** Explain requirements and concepts, complete the specified work independently, and review the audit's edge cases and quality criteria.

## Learning Resources

- [Rust Book: Ownership](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html)
- [Rust By Example](https://doc.rust-lang.org/rust-by-example/)

---

**Navigation:** [↑ Quest 2](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
