## Introduction

### Instructions

> Watch the videos:
>
> - [Shell and Terminal](https://www.youtube.com/watch?v=6IFFfRF3ZFo)
> - [Common shell commands](https://www.youtube.com/watch?v=WsqxJu8mBNE)

#### 1- get-ready

Create in your [Gitea](<https://((DOMAIN))/git/user/login>) account the repository named `((ROOT))`.

This repository will be the folder where all the exercises must be uploaded.

Once created, clone that repository on your desktop.

To do so, open a Unix shell (e.g. Git Bash on Windows), you are going to type commands in it.

First, tell Git to remember your password (like a web browser would):

```
git config --global credential.helper store
```

If your username was `01-user` this is the command that will need to be used:

```
git clone https://((DOMAIN))/git/01-user/((ROOT)).git
```

This command needs to be adapted with **your own username**.

#### 2- set

Once the repository is created, use your code editor to write your first shell script called `hello-devops.sh`

When executed, this script must print `Hello 01-user!`, where `01-user` is your username.

##### Usage

If the username is `01-user`:

```console
$ bash hello-devops.sh
Hello 01-user!
$
```

#### 3- go-say-hello

After that the `hello-devops.sh` is executing correctly, it needs to be uploaded to the repository with the following commands:

1. `git add hello-devops.sh`
2. `git commit -m "My very first commit"`
3. `git push`

Once these steps are applied, the file can now be submitted for grading on the platform by clicking on the "RUN HELLO-DEVOPS TEST" button.

This action will run the tests on your submitted `hello-devops.sh` file.

### Recommendation

Videos designed to give **hints** are assigned. It is strongly suggested to watch them as you go.

There are subtitles available in French and English.


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

None.

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Terminal basics, Git setup and a first submitted script.

### Implementation milestones

1. Create the repository and clone it.
2. Configure Git and make your first commit and push.
3. Write the requested script, make it executable and run it.

### Independent test matrix

- [ ] The repository contains the expected file and history.

### Original audit and source boundaries

**Note:** The statement uses a campus Gitea host (`((DOMAIN))`) and `((ROOT))` repository name; use any Git host and name your repository as your programme requires.

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [Pro Git book](https://git-scm.com/book/en/v2)
- [GNU Bash manual](https://www.gnu.org/software/bash/manual/bash.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/hello-devops); original Git blob `89a51696ccaa8e9d575747b613908e62f283a033`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
