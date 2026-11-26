## matrix

### Instructions

Define a data structure to represent a matrix of any size **known at compile-time**.

We will consider a matrix as a rectangular arrangement of scalars. It can be represented as a 2 dimensional array. You will use the definition of `Scalar` from the [lalgebra-scalar](../lalgebra_scalar/README.md) exercise.

Implement the following associated functions:

- `zero`: which returns a matrix of size `W` x `H` with all the positions filled by `T::zero()`.
- `identity`: which returns the identity matrix of size `S`.

> Remember that arrays must have a size known at compile-time. The expected structure below gives some hints but you _will_ have to make some modifications to the types for the exercise to be correct.

### Expected Functions and Structure

```rust
#[derive(Debug, Eq, PartialEq, Clone, Copy)]
pub struct Matrix<W, H, T>(pub [[T; W]; H]);

impl<W, H, T> Matrix<W, H, T> {
    pub fn zero() -> Self {
        todo!()
    }
}

impl<S, T> Matrix<S, S, T> {
    pub fn identity() -> Self {
        todo!()
    }
}
```

### Usage

Here is a program to test your function.

```rust
use matrix::*;

fn main() {
    let m = Matrix([[0; 4]; 3]);
    println!("{:?}", m);
    println!("{:?}", Matrix::<4, 4, u32>::identity());
    println!("{:?}", Matrix::<3, 4, f64>::zero());
}
```

And its output:

```console
$ cargo run
Matrix([[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]])
Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
Matrix([[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]])
$
```

### Notions

- [Traits](https://doc.rust-lang.org/book/ch19-03-advanced-traits.html)
- [Constant generics](https://rust-lang.github.io/rfcs/2000-const-generics.html)

---

## Skills, Tech Stack & Concepts

- **Task focus:**  matrix Instructions Define a data structure to represent a matrix of any size known at compile-time . We will consider a matrix as a rectangular arrangement of scalars. It can be represented as a 2 dimensional array. 
- **Concepts:** Rust collections, iterators, numerical structures and ownership-safe transformation.
- **Tech stack:** Rust, Cargo and standard collections / approved crates.
- **Prerequisites:** Ownership, borrowing, loops, arrays, vectors and functions.
- **Expected learning:** Demonstrate type-safe data manipulation, understand ownership across iteration, test normal and pathological cases and justify algorithmic complexity.
- **Difficulty:** Intermediate (provisional).

## Learning Resources

- [Rust Book: Collections](https://doc.rust-lang.org/book/ch08-00-common-collections.html)
- [Rust By Example: Iterators](https://doc.rust-lang.org/rust-by-example/trait/iter.html)
- [Rust standard library](https://doc.rust-lang.org/std/)

---

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
