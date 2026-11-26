## is_anagram

### Instructions

Write a function called `is_anagram` that checks if one string is an anagram of another string. An anagram is a word or phrase formed by rearranging the letters of another, such as "listen" and "silent."

```rust
pub fn is_anagram(s1: &str, s2: &str) -> bool {
	// Your code goes here
}
```

- `s1: &str`: The first input string.
- `s2: &str`: The second input string.

The function should return `true` if `s1` is an anagram of `s2`, and `false` otherwise.
Your task is to implement the `is_anagram` function to determine whether the two input strings are anagrams of each other.

### Usage

Here is a possible runner to test your function:

```rust
use is_anagram::is_anagram;

fn main() {
    let s1 = "listen";
    let s2 = "silent";

    if is_anagram(s1, s2) {
        println!("{} and {} are anagrams!", s1, s2);
    } else {
        println!("{} and {} are not anagrams.", s1, s2);
    }
}
```

And its output:

```console
$ cargo run
listen and silent are anagrams!
```


---

## Reconstruction learning guide (editorial; original source above unchanged)

### Prerequisites

Complete Rust Piscine exercises on borrowed slices, `&str`, collection iteration and `Option`. For `flat_tree`, review `BTreeSet` and owned-versus-borrowed values.

## Skills, Tech Stack & Concepts

Rust ownership, safe borrowing, collection APIs, algorithm contracts, complexity and edge-case testing. **Focus:** Compare characters between two borrowed str inputs and evaluate matching multiplicities.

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

[Official original statement](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/is_anagram/README.md) with upstream Git blob SHA `53375e686806a302056b44ad3ce4e607692e9815`. Original content above the divider is preserved byte-for-byte.

---

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
