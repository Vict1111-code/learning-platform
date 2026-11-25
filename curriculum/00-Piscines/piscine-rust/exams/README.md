# Rust Piscine — Exam bank (checkpoints)

Exams, also called **checkpoints**, are timed individual tests in the 01Edu Piscine. Their exercises are kept here, separate from the numbered quests and from the [raids](../raids/README.md). Each folder holds the exact official statement and any original files from [`01-edu/public@cf255dd8`](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects), with **no editorial guide**, so practice stays close to exam conditions.

**44 exercises.** These are official Rust exercise subjects that appear in no Rust Piscine quest and no track. `01-edu/public` publishes no checkpoint list, so membership is **by elimination**.

How to practise: finish the quests first, then pick exercises at random, set a timer, write the solution without notes, and test it against the examples in the statement.

| Exercise | Task (first line of the official statement) |
|---|---|
| [`armstrong_number`](./armstrong_number/README.md) | Create a function which checks if the number is a valid Armstrong number. The function will return the number if it is a valid one and… |
| [`bowling_score`](./bowling_score/README.md) | Create a library that implements a `struct` to calculate the score of a player in the game of… |
| [`brackets_matching`](./brackets_matching/README.md) | Create a **program** that takes an undefined number of command-line arguments. For each argument, if the expression is correctly… |
| [`brain_fuck`](./brain_fuck/README.md) | Write a `Brainfuck` interpreter program. The source code will be given as the first argument. The code will always be valid. `Brainfuck`… |
| [`car_rental`](./car_rental/README.md) | Create a struct named `Car` and another one named `RentalBusiness`. |
| [`check_user_name`](./check_user_name/README.md) | Sometimes it is more desirable to catch the failure of some parts of a program instead of just calling panic. |
| [`count_factorial_steps`](./count_factorial_steps/README.md) | Create a **function** named `count_factorial_steps` that receives a factorial number and counts how many multiplications are necessary… |
| [`counting_words`](./counting_words/README.md) | Create a function named `counting_words`, that receives a `&str`. It should return each word in the string and the number of times it… |
| [`display_table`](./display_table/README.md) | Define the `Table` struct below, and implement the associated functions `new` and `add_row`. You can see how they should work from the… |
| [`dress_code`](./dress_code/README.md) | Create a function called `choose_outfit` that receives the following input: |
| [`drop_the_blog`](./drop_the_blog/README.md) | Define the following structures: |
| [`drop_the_thread`](./drop_the_thread/README.md) | > Interior mutability is a design pattern in Rust that allows you to mutate data even with immutable references to that data. |
| [`filter_table`](./filter_table/README.md) | - Define the associated functions for the `Table` struct: - `new`: which creates a new empty table. - `add_rows`: which adds a new row… |
| [`format_me`](./format_me/README.md) | In this exercise you will implement the trait `Display` for the structure `Park` and the enum `ParkType`. |
| [`get_document_id`](./get_document_id/README.md) | Create the following structures which will help you get the `document_id` of the document you need. |
| [`hello_rust`](./hello_rust/README.md) | #### 1- get-ready |
| [`inv_pyramid`](./inv_pyramid/README.md) | Create a function named `inv_pyramid` that takes a string and an integer as input and returns a vector of strings. This function should… |
| [`invert_sentence`](./invert_sentence/README.md) | Write a function called `invert_sentence` that takes a string as input and returns an equal string with their words in reverse order.… |
| [`lastup`](./lastup/README.md) | Complete the `lastup` function that takes a string and puts the last letter of each word in uppercase and the rest in lowercase. |
| [`lucas_number`](./lucas_number/README.md) | Complete the body of the **function** `lucas_number`. |
| [`luhn_algorithm`](./luhn_algorithm/README.md) | Create a function which checks if a number is valid per the Luhn formula. |
| [`lunch_queue`](./lunch_queue/README.md) | You will need to create an API, so that a program can organize a queue of people. |
| [`markdown_to_html`](./markdown_to_html/README.md) | Create a function which converts markdown into HTML. |
| [`min_and_max`](./min_and_max/README.md) | Create a **function** named `min_and_max` that receives three `i32` and returns a `tuple` with the minimum and the maximum number… |
| [`minesweeper`](./minesweeper/README.md) | Create a function that takes a minesweeper board as an array of strings and return the board solved. |
| [`modify_letter`](./modify_letter/README.md) | Create a **function** `remove_letter_sensitive` that returns a string without the letter specified as argument. |
| [`moving_targets`](./moving_targets/README.md) | You will have a linked list of `Target` named `Field`. |
| [`negative_spelling`](./negative_spelling/README.md) | In this exercise, you'll create the function `negative_spell` that will spell a negative number. |
| [`nextprime`](./nextprime/README.md) | Create a **function** which returns the first prime number which is greater than or equal to the `u64` passed as an argument. |
| [`office_worker`](./office_worker/README.md) | Create a structure `OfficeWorker` with the following public fields: |
| [`order_books`](./order_books/README.md) | Build a module named `library` which contains two sub-modules: |
| [`organize_garage`](./organize_garage/README.md) | Create a structure `Garage` with generic values. It must derive at least `Debug`, `PartialEq`, and `Eq`, and will have the following… |
| [`own_and_return`](./own_and_return/README.md) | Create a struct `Film` that has one field `name` of type `String`. |
| [`partial_sums`](./partial_sums/README.md) | Create a function named `parts_sums`, that receives a slice of `u64`, and returns a vector with the partial sums of the received array. |
| [`previousprime`](./previousprime/README.md) | Create a **function** which returns the biggest prime number which is smaller than the `u64` passed as an argument. |
| [`prime_checker`](./prime_checker/README.md) | Create a **function** `prime_checker` that takes an `usize` and check if it is a prime number. |
| [`project_motion`](./project_motion/README.md) | For this exercise, you will have to create a [projectile… |
| [`queens`](./queens/README.md) | In a chess game, a queen can attack pieces which are on the same rank (row), file (column), or diagonal. |
| [`rot21`](./rot21/README.md) | The purpose of this exercise is to create a `rot21` function that works like the ROT13 cipher. |
| [`rpn`](./rpn/README.md) | Write a **program** which takes a `&str` containing an equation written in `Reverse Polish Notation` (RPN). It should evaluate the… |
| [`scalar`](./scalar/README.md) | Create the following **functions**, which each accept two parameters: |
| [`scytale_decoder`](./scytale_decoder/README.md) | Create a **function** which **decodes** a scytale cipher (also known as spartan cipher). |
| [`smallest`](./smallest/README.md) | Create a function named `smallest` that gets the smallest number in the `HashMap`. |
| [`vehicles`](./vehicles/README.md) | - Create the trait Vehicle with the model and year |

Source hashes: [`RECOVERED-EXAM-BANKS-2026-11-25.json`](../../../RECOVERED-EXAM-BANKS-2026-11-25.json). Recovered 2026-11-25.
