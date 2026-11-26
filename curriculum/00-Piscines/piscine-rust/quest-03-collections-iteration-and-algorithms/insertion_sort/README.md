## insertion_sort

### Instructions

Implement the insertion-sort algorithm by creating a function named `insertion_sort`. It should execute the iterations of the algorithm **up to** the number indicated by `steps`. See the **Usage** for more information.

The insertion-sort algorithm sorts an array of size `n` in ascending order.

1. Iterates over the slice from `slice[1]` to `slice[n]`.

2. Compares the current element (`slice[key]`) to its predecessor (`slice[key-1]`).

3. If `slice[key]` is smaller than `slice[key-1]`, then `slice[key]` is compared to `slice[key-2]` and so on.

4. All of the elements with values greater than `slice[key]` are shifted right to fit `slice[key]` into its new position.

A step-by-step example of insertion-sort:

![image.png](Insertion-Sort-demo.png)

**Figure 1** - Step-by-step execution of the algorithm insertion sort

### Expected Function

```rust
pub fn insertion_sort(slice: &mut [i32], steps: usize) {
    todo!()
}
```

### Usage

Here is a possible program to test your function,

```rust
use insertion_sort::*;

fn main() {
    let mut target = [5, 3, 7, 2, 1, 6, 8, 4];
    // executes the first iteration of the algorithm
    insertion_sort(&mut target, 1);
    println!("{:?}", target);

    let mut target = [5, 3, 7, 2, 1, 6, 8, 4];
    // executes len - 1 iterations of the algorithm (sorts the slice)
    let len = target.len() - 1;
    insertion_sort(&mut target, len);
    println!("{:?}", target);
}
```

And its output:

```console
$ cargo run
[3, 5, 7, 2, 1, 6, 8, 4]
[1, 2, 3, 4, 5, 6, 7, 8]
$
```


---

## Reconstruction learning guide (editorial; original source above unchanged)

### Prerequisites

Complete Rust exercises on mutable slices, indexing, `for` loops, ownership and borrowed references, then review basic sorting algorithms and loop invariants.

## Skills, Tech Stack & Concepts

Rust, in-place sorting, stable insertion sort, mutable `&mut [i32]` slices, algorithm states, iteration boundaries, complexity and edge-case testing. **Key requirement:** `steps` limits the number of insertion-sort iterations; it is not the number of swaps and must not be ignored.

### Implementation milestones

1. Interpret `insertion_sort(slice: &mut [i32], steps: usize)` and preserve the source contract exactly.
2. Describe what the slice should look like after zero, one, and successive insertion iterations.
3. Handle empty/singleton slices and steps beyond the available iterations safely.
4. Compare intermediate states and final fully sorted output against the original illustration and example runner.

### Assessment and source-safety notes

The official directory contains this README, an original `main.rs` example and `Insertion-Sort-demo.png`, all now restored. Its pinned public directory has no `audit/` folder; do not invent assessor rules or solutions. The illustration is instructional context, not evidence that a learner implementation was tested.

## Learning Resources

- [Rust slices](https://doc.rust-lang.org/std/primitive.slice.html)
- [Rust borrowing](https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html)
- [Insertion sort](https://en.wikipedia.org/wiki/Insertion_sort)
- [Rust testing](https://doc.rust-lang.org/book/ch11-00-testing.html)

### Original source provenance

[Official subject](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/insertion_sort); README Git blob `d581fa3f56865976cde75beaccb3dc70f71f046b`. Original statement above divider is unchanged.

---

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
