## Introduction

### Instructions

#### 1- get-ready

Create in your [Gitea](<https://((DOMAIN))/git>) account the repository named `((ROOT))`.

This repository will be the folder where all the exercises must be uploaded.

Once created, clone that repository on your desktop.

To do so, open a Unix shell (e.g. Git Bash on Windows), you are going to type commands in it.

First, tell Git to remember your password (like a web browser would):

```
git config --global credential.helper store
```

If your username was `choumi` this is the command that will need to be used:

```
git clone https://((DOMAIN))/git/choumi/((ROOT)).git
```

This command needs to be adapted with **your own username**.

#### 2- set

Once the repository is created, use your code editor to write your first shell script called `hello.sh`

When executed, this script must print `Hello choumi!`, where `choumi` is your username.

##### Usage

If the username is `choumi`:

```console
$ bash hello.sh
Hello choumi!
$
```

#### 3- go-say-hello

After that the `hello.sh` is executing correctly, it needs to be uploaded to the repository with the following commands:

1. `git add hello.sh`
2. `git commit -m "My very first commit"`
3. `git push`

Once these steps are applied, the file can now be submitted for grading on the platform by clicking on the "RUN INTRODUCTION TEST" button.

This action will run the tests on your submitted `hello.sh` file.

### Recommendation

Videos designed to give **hints** are assigned to each quest. It is strongly suggested to watch them as you go.

There are subtitles available in French and English.

---

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Foundation (editorial; not official).
- **Tech stack:** Bash, Unix shell, Git, Gitea, code editor.
- **Skills and concepts:** Repository creation and cloning, writing and executing Bash scripts, staging/committing/pushing changes.
- **Prerequisites:** Basic shell navigation and text editing.
- **Expected outcome:** Create and push `hello.sh` to the assigned Gitea repo; verify its username-dependent output.
- **Audit coverage:** No separate audit README was found for this exercise; use the original instruction's output contract and acceptance criteria.

### Notes

The source suggests `credential.helper store`, which may keep credentials unencrypted; a credential manager is safer outside a controlled exercise environment.

## Learning Resources

- [Pro Git](https://git-scm.com/book/en/v2)
- [Bash Manual](https://www.gnu.org/software/bash/manual/bash.html)
