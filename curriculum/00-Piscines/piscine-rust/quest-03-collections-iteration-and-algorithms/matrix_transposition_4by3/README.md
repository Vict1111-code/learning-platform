## matrix_transposition_4by3

### Instructions

- Define the structure matrix as a tuple of tuples of `i32`'s

- Define a **function** which calculates the transpose matrix of a 4x3 matrix (4 rows by 3 columns) which is a 3x4 matrix (3 rows by 4 columns).

- Note:

  - The transpose of a matrix `A` is the matrix `A'` where `A'`'s columns are `A`'s row and the rows are the columns:

Example:

```console
( a b c )   __ transposition __>   ( a d g j )
( d e f )                          ( b e h k )
( g h i )                          ( c f i l )
( j k l )
```

- Matrix must implement Debug, PartialEq and Eq. You can use derive.

- Remember that a library has to be defined so the elements mube made public in order to be called from an external crate.

### Notions

[paths for referring to an item in the module tree](https://doc.rust-lang.org/stable/book/ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html)

### Expected Function and Structs

```rust
pub struct Matrix4by3(
    pub (i32, i32, i32),
    pub (i32, i32, i32),
    pub (i32, i32, i32),
    pub (i32, i32, i32),
);

pub struct Matrix3by4(
    pub (i32, i32, i32, i32),
    pub (i32, i32, i32, i32),
    pub (i32, i32, i32, i32),
);

pub fn transpose(m: Matrix4by3) -> Matrix3by4 {

}
```

### Usage

Here is a possible program to test your function,

```rust
fn main() {
    let matrix = Matrix4by3((1, 2, 3), (4, 5, 6), (7, 8, 9), (10, 11, 12));
    println!("Original matrix {:?}", matrix);
    println!("Transpose matrix {:?}", transpose(matrix));
}
```

And its output:

```console
$ cargo run
Original matrix Matrix4by3((1, 2, 3), (4, 5, 6), (7, 8, 9), (10, 11, 12))
Transpose matrix Matrix3by4((1, 4, 7, 10), (2, 5, 8, 11), (3, 6, 9, 12))
$
```


---

## Reconstruction learning guide (editorial; original statement above preserved)

### Prerequisites

Review Rust borrowing, arrays, collections, structs, generics and interfaces as applicable. For `roman_numbers_iter`, **complete `roman_numbers` first**: the official instructions explicitly require its code. For `matrix_determinant`, review determinants of 2×2 matrices before 3×3. For `step_iterator`, review `Iterator` and numeric operator bounds.

## Skills, Tech Stack & Concepts

Rust standard-library types, original function and trait signatures, iteration, error boundaries, code reuse, algorithmic complexity, source-preservation. **Focus:** Tuple-backed 4×3 and 3×4 matrix shapes and transpose mapping.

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

[First-party original README](https://github.com/01-edu/public/blob/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/matrix_transposition_4by3/README.md); original Git blob SHA `34a18bbdc01b2c0b901a0fe0c9a07a0c764e4b10`. Text above the divider remains the original instruction.

---

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
