## borrow

### Instructions

Create a **function** named `str_len`, you'll need to complete the function signature. Your function should accept a borrowed string, and return its length (in characters).

### Expected functions

```rust
pub fn str_len(s: ) -> usize {
}
```

### Usage

Here is a possible program to test your function:

```rust
use borrow::*;

fn main() {
	let s = "hello";
	let s1 = "camelCase".to_string();
	let s2 = "olá!";

	println!("\tstr_len(\"{}\") = {}", s, str_len(s));
	println!("\tstr_len(\"{}\") = {}", s1, str_len(&s1));
	println!("\tstr_len(\"{}\") = {}", s2, str_len(s2));
}
```

And its output:

```console
$ cargo run
str_len("hello") = 5
str_len("camelCase") = 9
str_len("olá!") = 4
$
```

### Notions

- [Primitive Type str](https://doc.rust-lang.org/std/primitive.str.html)

---

## Skills, Tech Stack & Concepts

- **Original task focus:** Create a function named str_len , you'll need to complete the function signature. Your function should accept a borrowed string, and return its length (in characters). 
- **Concepts:** move semantics, ownership and borrowing, references, lifetime safety.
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
