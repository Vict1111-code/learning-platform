## lalgebra_scalar

### Instructions

Define a `Scalar` trait which implements the operations `Add`, `Sub`, `Mul`, `Div` and any other restrictions you may need. Use a trait inheritance (supertraits)

Another condition for a number to be a scalar is to have a `zero` (as the neutral element in the addition), and a `one` (as the neutral element in the multiplication). Therefore the `Scalar` trait will require these two functions (described below).

After finishing completing the declaration of the trait, implement the `Scalar` trait for `u32`, `u64`, `i32`, `i64`, `f32` and `f64`.

### Expected Function (The signature must be completed)

> You need add the impl for each cases asked in the subject

```rust
pub trait Scalar: _ {
	type Item;

	fn zero() -> Self::Item;
	fn one() -> Self::Item;
}
```

### Usage

Here is a program to test your function.

```rust
use lalgebra_scalar::*;

fn main() {
	println!("{:?}", f64::zero());
	println!("{:?}", i32::zero());
	println!("{:?}", f64::one());
	println!("{:?}", i32::one());
}
```

And its output:

```console
$ cargo run
0.0
0
1.0
1
$
```

### Notions

- [Module std::ops](https://doc.rust-lang.org/std/ops/index.html)
  [Module std::marker::Sized](https://doc.rust-lang.org/std/marker/trait.Sized.html)

---

## Skills, Tech Stack & Concepts

- **Source:** Restored from the original [01edu public `lalgebra_scalar` specification](https://github.com/01-edu/public/tree/master/subjects/lalgebra_scalar), which was missing from the reconstructed Piscine while its dependent exercises were present.
- **Estimated difficulty:** Intermediate (editorial, not official).
- **Tech stack:** Rust, Cargo, standard library traits and numeric primitive types.
- **Skills and concepts:** Trait inheritance (supertraits), associated types, operator traits, zero and one identity values, implementations for primitive numeric types.
- **Prerequisites:** Rust traits, generics, associated types and `std::ops` basics.
- **Expected learning outcomes:** Declare `Scalar` with the necessary supertraits and implement it for `u32`, `u64`, `i32`, `i64`, `f32` and `f64`.
- **Validation and edge cases:** Verify the documented `zero()` and `one()` outputs and compile-time compatibility with the later `matrix` and `matrix_ops` tasks.

## Learning Resources

- [Rust std::ops](https://doc.rust-lang.org/std/ops/index.html)
- [Rust Sized trait](https://doc.rust-lang.org/std/marker/trait.Sized.html)
- [Rust Book — Traits](https://doc.rust-lang.org/book/ch10-02-traits.html)
- [Rust Book — Advanced traits](https://doc.rust-lang.org/book/ch20-02-advanced-traits.html)

---

**Navigation:** [↑ Quest 3](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
