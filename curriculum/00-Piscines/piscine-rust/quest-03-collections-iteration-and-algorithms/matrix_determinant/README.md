## matrix_determinant

### Instructions

Create a **function** which receives a 3x3 matrix (`[[isize; 3]; 3]`) and returns its determinant `isize`.

This is how you calculate a 2x2 matrix determinant:

```sh
|a b|
|c d|

a*d - b*c
```

To calculate a 3x3 matrix determinant you have to take 'a' and multiply it by the determinant of the matrix you get if you get rid of the 'a' column and the 'a' row. Then you subtract the multiplication of 'b' and the determinant of the matrix you get if you get rid of the 'b' column and row. And finally, you do the same process for 'c' and add it to the previous result.

```sh
|a b c|
|d e f|
|g h i|
```

![imagem](determinant-of-a-3x3-matrix-formula-3.png)

### Expected Function

```rust
pub fn matrix_determinant(matrix: [[isize; 3]; 3]) -> isize {
    todo!()
}
```

### Example

Here is a program to test your function:

```rust
use matrix_determinant::*;

fn main() {
    let matrix = [[1, 2, 4], [2, -1, 3], [4, 0, 1]];

    println!(
        "The determinant of the matrix:\n|1  2  4|\n|2 -1  3|  = {}\n|4  0  1|",
        matrix_determinant(matrix)
    );
}
```

And its output:

```sh
$ cargo run
The determinant of the matrix:
|1  2  4|
|2 -1  3|  = 35
|4  0  1|
$
```


---

## Reconstruction learning guide (editorial; original statement above preserved)

### Prerequisites

Review Rust borrowing, arrays, collections, structs, generics and interfaces as applicable. For `roman_numbers_iter`, **complete `roman_numbers` first**: the official instructions explicitly require its code. For `matrix_determinant`, review determinants of 2×2 matrices before 3×3. For `step_iterator`, review `Iterator` and numeric operator bounds.

## Skills, Tech Stack & Concepts

Rust standard-library types, original function and trait signatures, iteration, error boundaries, code reuse, algorithmic complexity, source-preservation. **Focus:** Matrix arithmetic, cofactor expansion and fixed-sized arrays; original diagram preserved.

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

[First-party original README](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/matrix_determinant/README.md); original Git blob SHA `37b0a96f364d659616c87e2e4cbf5f64b4611070`. Text above the divider remains the original instruction.

---

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
