## ATM

### Objective

The objective of this project is to show that you have acquired programming logic and that you are able to adapt to new languages.

The programming language you are about to use is [C](https://en.wikipedia.org/wiki/C_%28programming_language%29). You will not be asked to create
a project from scratch, instead you will have **to add features or fix the code of a given application**.

### Instructions

You will be provided with an ATM management system where users can do the following actions:

- Login/Register
- Create a new account
- Check the details of existing accounts
- Update information of existing accounts
- Remove existing accounts
- Check list of owned accounts
- Make transactions

> The application provided will just handle the **login**, the **creation of new accounts** and **checking the list of owned accounts** but you can optimise and refactor the code. The rest of the features must
> be implemented by yourself.

### File System

A folder which you can find [here](https://assets.01-edu.org/atm-system/atm-system.zip) is provided, this folder will have the following `fs`(file system):

```console
.
|
├── data
│   ├── records.txt
│   └── users.txt
├── Makefile
└── src
    ├── auth.c
    ├── header.h
    ├── main.c
    └── system.c
```

The `data` folder presented above will contain information about the users and their accounts:

- `users.txt` will be the file that stores all information about each user
- `records.txt` will be the file that stores all information relevant to the accounts for each user

The format of the content saved in the file will be displayed like this :

`users.txt` (id, name, password):

```console
0 Alice 1234password
1 Michel password1234
....
```

`records.txt` (id, user_id, user name, account id, date of creation, country, phone nº, balance, type of account) :

```console
0 0 Alice 0 10/02/2020 german 986134231 11090830.00 current
1 1 Michel 2 10/10/2021 portugal 914134431 1920.42 savings
2 0 Alice 1 10/10/2000 finland 986134231 1234.21 savings
....
```

### Features

The following features must be implemented by yourself.

1. The **Registration** feature, you must be able to register new users, users with the same name can not exist (names must be unique). They must be saved in the right file.

2. The **Update information of existing account** feature, users must be able to update their country or phone number.

   2.1. You must ask users to input the account `id` they want to change, followed by a prompt asking which field they want to also change (the only fields that are permitted to update is the phone number and the country).

   2.2. Whenever users update an account, it must be saved into the corresponding file.

3. The **Checking the details of existing accounts** feature, users must be able to check just one account at a time.

   3.1. For this they must be asked to input the account id they want to see

   3.2. If the account is either `savings`, `fixed01`, `fixed02` and `fixed03` the system will display
   the information of that account and the interest you will acquire depending on the account:

   - savings: interest rate 7%
   - fixed01(1 year account): interest rate 4%
   - fixed02(2 year account): interest rate 5%
   - fixed03(3 year account): interest rate 8%
   - If the account is current you must display `You will not get interests because the account is of type current`

   For example: for an account of type `savings` with a deposit date of `10/10/2002` and an amount of `$1023.20` the system will show `"You will get $5.97 as interest on day 10 of every month"`.

4. The **Make transaction** feature, users must be able to create transactions, withdrawing or depositing money to a certain account. All transactions
   must be updated and saved into the corresponding file. Accounts of type `fixed01`, `fixed02` and `fixed03` are not allowed to make transactions and an error message should be displayed if transactions are attempted with these accounts.

5. The **Remove existing account** feature, users must be able to delete their own account, the same must happen here, updates must be saved into the corresponding file.

6. The **Transfer owner** feature, users can transfer their account to another user, by:

   6.1. Identifying the account and the user they want to transfer the ownership to

   6.2. Saving the information in the corresponding file

### Bonus

As a bonus you can add a verification to the field **Transfer owner**. Every time a user transfers ownership of an account the other user who received the account
can be alerted that he or she received an account from someone instantly.
Example: if you have two terminals opened logged in with two different users, and one sends the account to the other user,
the user who received the account should be instantly notified.
One of the ways of doing this is by using pipes and child processes (communication between processes).

You can also do more bonus features or update the terminal interface:

- Better terminal interface (TUI)
- Encryption of passwords
- Adding your own Makefile

A relational database can also be added as a bonus. You can use the database of your choice, but we recommend you use SQLite.
To know more about SQLite you can check the [SQLite page](https://www.sqlite.org/index.html).

### Example

You can find an example of the final application [here](https://www.youtube.com/watch?v=xVtikDcGG2E). Don't forget that you are free to
implement whichever kind of interface you desire. It just needs to obey the instructions given above so it can pass the audit.

This project will help you learn about:

- [C](https://en.wikipedia.org/wiki/C_%28programming_language%29) language
  - Language Fundamentals
- Data manipulation
  - File manipulation
  - Data structures
- Makefile
- Terminal UI
- Memory management
- Pipes and child processes

---

## Reconstruction learning guide

> Editorial teaching and audit supplement only. The original 01edu instructions above and [canonical peer audit](./audit/README.md) remain unchanged. This guide is not a reference implementation or substitute assessment.

### Prerequisites

Basic imperative algorithms, file I/O, branching and loops; introductory **C** (functions, structs, arrays, pointers, memory allocation and input validation); Makefile-based compilation. This is a cross-language systems project, not a Go-only exercise.

### Skills, Tech Stack & Concepts

- **Required language:** **C**. Start from the supplied [ATM starter archive](https://assets.01-edu.org/atm-system/atm-system.zip), which includes `src/auth.c`, `src/system.c`, `src/main.c`, `src/header.h`, `Makefile`, `data/users.txt` and `data/records.txt`.
- **Required features:** Unique-name registration, updating an owned account's country/phone, viewing one owned account with type-specific interest, permitted deposits/withdrawals, deletion and transfer of ownership to an existing user.
- **Bank-account rules:** Current accounts have no interest; savings 7%, fixed01 4%/1 year, fixed02 5%/2 years, fixed03 8%/3 years. Fixed accounts cannot accept transactions; withdrawals must not exceed available funds.
- **Persistence:** Changes must appear in text files or an accepted alternative relational database, as the original audit explicitly supports both. Protect owner/account boundaries and handle invalid IDs.

### Suggested implementation milestones

1. Inspect the original starter code, compile it with its Makefile, diagram the account/user file format, and establish baseline tests for existing authentication and accounts.
2. Implement unique username validation and durable registration; prevent malformed or duplicate records.
3. Implement account lookup and type-specific interest calculation/formatting, taking the peer audit's dated examples as acceptance tests.
4. Implement update-only country/phone, then deposits and withdrawals with minimum-balance and fixed-account restrictions.
5. Add persistent account deletion and ownership transfer; verify both source and recipient account lists, including unauthorized account access.
6. Execute the [canonical audit](./audit/README.md) end to end, testing persistence by restarting the application. Optional two-terminal transfer notifications, password encryption, TUI and SQLite migrations are **bonus**, not substitutes for required features.

### Independent test matrix

- [ ] New user appears in persistent storage; duplicate names fail; existing login remains functional.
- [ ] A nonowned or nonexistent account cannot be updated; only country/phone updates persist.
- [ ] The audit's examples show monthly savings interest and annual fixed-account interest correctly, with dates and two-decimal monetary formatting.
- [ ] Current accounts show the required no-interest message; fixed01/02/03 reject deposits and withdrawals.
- [ ] Withdrawals cannot exceed balance; valid deposits/withdrawals persist after restart.
- [ ] Delete existing owned accounts; reject nonexistent deletions; transfer ownership to another existing user and update both users' views.
- [ ] The executable builds from the supplied C starter project; baseline `users.txt`/`records.txt` are not corrupted by failed operations.

### Source and dependency caveats

The original source refers to account type **`savings`**, while an audit example uses **`saving`**; test and document how the submitted implementation reconciles this conflict rather than silently altering upstream text. The original archive includes example plaintext passwords; never use its credentials for real financial applications. The assignment is an **educational mock ATM**, not production banking software; do not claim real financial-grade security. No request for real accounts or transactions is implied.

### Learning Resources

- [C language overview](https://www.gnu.org/software/gnu-c-manual/gnu-c-manual.html)
- [GNU Make manual](https://www.gnu.org/software/make/manual/)
- [OWASP Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
- [SQLite](https://www.sqlite.org/docs.html)
- [Original peer audit](./audit/README.md)

---

**Navigation:** [↑ Inner Ring Imperative Algorithm projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
