## slices_to_map

### Instructions:


Create a function that borrows two slices and returns a hashmap where the first slice represents the keys and the second represents the values.
- If the slices have different sizes, the function should return the hashmap with the size of the smallest list.

### Expected Function

```rust
pub fn slices_to_map(&[T], &[U]) -> HashMap<&T, &U> {

}
```

### Usage

Here is a program to test your function.

```rust
use slices_to_map::*;

fn main() {
	let keys = ["Olivia", "Liam", "Emma", "Noah", "James"];
	let values = [1, 3, 23, 5, 2];
	println!("{:?}", slices_to_map(&keys, &values));
}
```

And its output

```console
$ cargo run
{"James": 2, "Liam": 3, "Emma": 23, "Noah": 5, "Olivia": 1}
$
```


---

## Reconstruction learning guide (editorial; original statement above preserved)

### Prerequisites

Review Rust borrowing, arrays, collections, structs, generics and interfaces as applicable. For `roman_numbers_iter`, **complete `roman_numbers` first**: the official instructions explicitly require its code. For `matrix_determinant`, review determinants of 2×2 matrices before 3×3. For `step_iterator`, review `Iterator` and numeric operator bounds.

## Skills, Tech Stack & Concepts

Rust standard-library types, original function and trait signatures, iteration, error boundaries, code reuse, algorithmic complexity, source-preservation. **Focus:** Borrowed slice keys and values, HashMap references and minimum common length.

### Learning milestones and independent checks

1. Review the unchanged original expected type/signature and all source examples.
2. Identify input domains, boundary cases, empty or unequal input sizes where relevant.
3. Implement against the original contract without changing the supplied task or runner.
4. Explain ownership, generic type bounds and algorithm correctness for your implementation.

### Audit and source limitations

The pinned first-party directory has no public `audit/` folder. These checks are editorial learning suggestions, not claimed hidden assessor requirements. Some original source examples may omit trait bounds or public type details; preserve them and research compile-compatible implementations independently.

## Learning Resources

- [Rust Book — collections](https://doc.rust-lang.org/book/ch08-00-common-collections.html)
- [Rust Book — traits](https://doc.rust-lang.org/book/ch10-02-traits.html)
- [Iterator trait](https://doc.rust-lang.org/std/iter/trait.Iterator.html)
- [Rust testing](https://doc.rust-lang.org/book/ch11-00-testing.html)

### Official source provenance

[First-party original README](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/slices_to_map/README.md); original Git blob SHA `7f04ca10da43eba35fe1ee1018c0b232ac1068ed`. Text above the divider remains the original instruction.

---

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
