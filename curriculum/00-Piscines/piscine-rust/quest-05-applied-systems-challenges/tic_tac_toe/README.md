## tic_tac_toe

### Instructions

You must create some functions for a tic-tac-toe checker.

Create a function named `tic_tac_toe`, which receives a tic-tac-toe table. It should return the appropriate string: `"player O won"`, `"player X won"` or `"tie"`.

Also create the following functions, which each accept a player and a table. These functions should return `true` if the player has completed one of the diagonals, rows or columns:

### Expected functions

```rust
pub fn tic_tac_toe(table: [[char; 3]; 3]) -> String {
}

pub fn diagonals(player: char, table: [[char; 3]; 3]) -> bool {
}

pub fn horizontal(player: char, table: [[char; 3]; 3]) -> bool {
}

pub fn vertical(player: char, table: [[char; 3]; 3]) -> bool {
}
```

### Usage

Here is a program to test your `tic_tac_toe`. You'll need to test the other functions yourself.

```rust
use tic_tac_toe::*;

fn main() {
    println!(
        "{}",
        tic_tac_toe([['O', 'X', 'O'], ['O', 'P', 'X'], ['X', '#', 'X']])
    );
    // tie
    println!(
        "{}",
        tic_tac_toe([['X', 'O', 'O'], ['X', 'O', 'O'], ['#', 'O', 'X']])
    );
    // player O won

    let diag = [['O', 'O', 'X'], ['O', 'X', 'O'], ['X', '#', 'X']];

    println!("{}", tic_tac_toe(diag));
    // player X won
}
```

And its output

```console
$ cargo run
tie
player O won
player X won
$
```

### Notions

- [references and borrowing](https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html)

---

## Skills, Tech Stack & Concepts

- **Original task focus:** You must create some functions for a tic-tac-toe checker. Create a function named tic_tac_toe , which receives a tic-tac-toe table. It should return the appropriate string: "player O won" , "player X won" or "tie" . Also crea
- **Concepts:** Rust structs, enums, iterators, algorithm design and lifetimes.
- **Tech stack:** Rust, Cargo, compiler and relevant standard traits.
- **Prerequisites:** Rust ownership, types, structs/enums and functions; traits and generic syntax as appropriate.
- **Expected outcomes:** Implement a type-safe API, explain generic constraints and borrowing decisions, handle invalid states and test the original requirements.
- **Estimated difficulty:** Intermediate–Advanced (provisional).

## Learning Resources

- [Rust Book: Generics and Traits](https://doc.rust-lang.org/book/ch10-00-generics.html)
- [Rust Book: Closures](https://doc.rust-lang.org/book/ch13-01-closures.html)
- [Rust By Example](https://doc.rust-lang.org/rust-by-example/)

---

**Navigation:** [↑ Quest 5](../README.md) · [Rust Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
