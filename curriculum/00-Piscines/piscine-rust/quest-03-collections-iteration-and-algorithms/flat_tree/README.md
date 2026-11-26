## flat_tree

### Instructions

Create the `flatten_tree` **function** which receives a `std::collections::BTreeSet` and returns a new `Vec` with the elements of the binary tree in order.

### Expected function

```rust
pub fn flatten_tree<T: ToOwned<Owned = T>>(tree: &BTreeSet<T>) -> Vec<T> {
    todo!()
}
```

### Usage

Here is a possible program to test your function:

```rust
use flat_tree::*;
use std::collections::BTreeSet;

fn main() {
    let tree = BTreeSet::from([34, 0, 9, 30]);
    println!("{:?}", flatten_tree(&tree));

    let tree = BTreeSet::from(["Slow", "kill", "will", "Horses"]);
    println!("{:?}", flatten_tree(&tree));
}
```

And its output:

```console
$ cargo run
[0, 9, 30, 34]
["Horses", "Slow", "kill", "will"]
$
```


---

## Reconstruction learning guide (editorial; original source above unchanged)

### Prerequisites

Complete Rust Piscine exercises on borrowed slices, `&str`, collection iteration and `Option`. For `flat_tree`, review `BTreeSet` and owned-versus-borrowed values.

## Skills, Tech Stack & Concepts

Rust ownership, safe borrowing, collection APIs, algorithm contracts, complexity and edge-case testing. **Focus:** Traverse BTreeSet in sorted order with ToOwned and borrowed data.

### Implementation checkpoints

1. Preserve the original function signature and required return type.
2. Design edge cases for empty, singleton, duplicate or non-matching input as appropriate.
3. Implement and test independently, including the original sample.
4. Explain algorithmic complexity and any ownership or Unicode assumptions not specified by the statement.

### Assessment caveats

No upstream peer-audit directory exists in the pinned public subject folder. Do not claim private-assessor behavior or add a fabricated original audit.

## Learning Resources

- [The Rust Programming Language — Collections](https://doc.rust-lang.org/book/ch08-00-common-collections.html)
- [Rust standard library](https://doc.rust-lang.org/std/)
- [Rust testing](https://doc.rust-lang.org/book/ch11-00-testing.html)

### Original provenance

[Official original statement](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/flat_tree/README.md) with upstream Git blob SHA `b61ae6470eea02f6def16c671c498c880ba6728d`. Original content above the divider is preserved byte-for-byte.

---

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
