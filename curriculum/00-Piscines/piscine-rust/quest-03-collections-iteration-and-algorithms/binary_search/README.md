## binary_search

### Instructions

Write a function called `binary_search` that performs a binary search on a sorted list of integers. The function should take the following arguments:    
- `sorted_list: &[i32]`: A reference to a sorted list of integers to search within.
- `target: i32`: The integer value to search for within the list.

### Expected Function

```rust
pub fn binary_search(sorted_list: &[i32], target: i32) -> Option<usize> {
	// Your code goes here
}
```

The function should return an `Option<usize>` representing the index of the `target` in the list if found, or `None` if the `target` is not in the list.

### Usage

Here is a possible runner to test your function:

```rust
use binary_search::binary_search;

fn main() {
    let sorted_list = vec![1, 3, 5, 7, 9, 11, 13];
    let target = 7;
    
    match binary_search(&sorted_list, target) {
        Some(index) => println!("{} found at index {}", target, index),
        None => println!("{} not found in the list", target),
    }
}
```

And its output:

```console
$ cargo run
7 found at index 3
```

### Resources

- [Binary search algorithm](https://en.wikipedia.org/wiki/Binary_search_algorithm)


---

## Reconstruction learning guide (editorial; original source above unchanged)

### Prerequisites

Complete Rust Piscine exercises on borrowed slices, `&str`, collection iteration and `Option`. For `flat_tree`, review `BTreeSet` and owned-versus-borrowed values.

## Skills, Tech Stack & Concepts

Rust ownership, safe borrowing, collection APIs, algorithm contracts, complexity and edge-case testing. **Focus:** Search sorted i32 slices with Option<usize>; empty and missing targets.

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

[Official original statement](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/binary_search/README.md) with upstream Git blob SHA `fb98d17f908971c29267907d3cbeade817f2cd25`. Original content above the divider is preserved byte-for-byte.

---

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
