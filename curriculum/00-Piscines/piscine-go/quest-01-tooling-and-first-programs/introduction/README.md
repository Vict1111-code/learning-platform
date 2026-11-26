# Introduction — Git, GitHub and Your First Shell Script

> **Adapted learning exercise.** This is a GitHub-based adaptation of the original 01edu Gitea introduction. The original source instructions are preserved in the historical appendix below. This version is intended for the reconstructed learning-platform curriculum, not as a claim about an official 01edu submission endpoint.

## Goal

Set up a GitHub repository, clone it, create a small Bash script, verify its behavior, and push your first Git commit. At the end, you should understand the difference between your local working directory and your GitHub remote.

## Before you start

- Have a GitHub account at https://github.com and install Git, Bash (or Git Bash on Windows), and a text editor.
- Check your tools with `git --version` and `bash --version`.
- Configure Git commit identity using your own name and an email address associated with your GitHub account (you may use GitHub's provided no-reply email). These settings control commit attribution, **not** login credentials.

```bash
git config --global user.name "Your Name"
git config --global user.email "your-github-email@example.com"
```

## Part 1 — Create and clone your GitHub repository

1. Open [GitHub's new-repository page](https://github.com/new). Choose a repository name, for example `go-piscine`, and select Public or Private according to your learning environment.
2. Initialize the repository with a README so that its default branch and first commit exist. Do not create a second repository inside the clone.
3. On the repository page, choose **Code → HTTPS**, then copy the clone URL.
4. In your terminal, run the following command with **your** GitHub username and repository name:

```bash
git clone https://github.com/YOUR-USERNAME/go-piscine.git
cd go-piscine
git remote -v
git status
```

The `git remote -v` output should point to your GitHub repository. Your default branch might be called `main` or something else; do not assume it is `master`.

### Authentication and security

GitHub does not accept an account password for Git operations over HTTPS. When authentication is needed, use [GitHub CLI](https://cli.github.com/) (`gh auth login`), Git Credential Manager, or an appropriately scoped personal access token. If using GitHub CLI, select HTTPS and authorize Git credentials when prompted. SSH is also an option for learners who already have SSH keys configured.

**Do not run `git config --global credential.helper store` for this exercise.** That helper can persist secrets in plaintext. Never paste access tokens into your source files, screenshots or commit messages.

## Part 2 — Write `hello.sh`

Create `hello.sh` **at the root of the cloned repository**. It must print the exact line `Hello YOUR-USERNAME!` with a trailing newline, replacing `YOUR-USERNAME` with your actual GitHub username. For example, a learner whose username is `choumi` should get:

```console
$ bash hello.sh
Hello choumi!
```

Use a Bash script and print only the required greeting. Do not hardcode the example username unless it really is your GitHub username. You may build the message using Bash variables and `printf`, or another permitted Bash technique.

### Verify your script

```bash
bash -n hello.sh
bash hello.sh
git status
```

`bash -n` checks shell syntax. Compare the printed greeting with your actual GitHub username, including capitalization, spacing, punctuation and the final newline.

## Part 3 — Stage, commit and push

```bash
git add hello.sh
git diff --cached
git commit -m "Add first hello shell script"
git push
```

Because the repository was cloned from GitHub, your local branch normally tracks its corresponding remote branch. If Git indicates that no upstream is configured, use `git push -u origin HEAD` instead.

Refresh the GitHub repository page and confirm that `hello.sh` is visible in the latest commit. If your learning platform has its own submission workflow, follow its separately provided instructions; this adaptation **does not assume** the original Gitea-based `RUN INTRODUCTION TEST` button exists here.

## Completion checklist

- [ ] I can explain what Git, GitHub, a repository, a commit and a remote are.
- [ ] I created and cloned a repository owned by my GitHub account.
- [ ] `git remote -v` points to the correct repository.
- [ ] `bash -n hello.sh` reports no syntax errors.
- [ ] `bash hello.sh` prints exactly one greeting using my own GitHub username.
- [ ] I staged, committed and pushed the file.
- [ ] I verified the committed file on GitHub and can explain `git status`.

## Skills, Tech Stack & Concepts

- **Estimated difficulty:** Foundational / beginner (editorial).
- **Tech stack:** Git, GitHub, Bash, terminal, a code editor; optional GitHub CLI or Git Credential Manager.
- **Skills:** Create and clone remote repositories; navigate directories; run a shell script; inspect changes; stage, commit and push.
- **Core concepts:** Local versus remote repositories, working tree, staging area, commit history, branch, upstream, command-line arguments, Bash output and authentication.
- **Prerequisites:** Basic computer use, access to a terminal, a text editor and a GitHub account.
- **Expected outcome:** A GitHub-hosted repository containing a committed `hello.sh` that prints the learner's GitHub username as specified.
- **Assessment:** The completion checklist and exact output contract are recommended for this GitHub adaptation. No separate original audit file has been confirmed for this exercise.

## Learning Resources

- [GitHub Docs — Creating and managing repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories)
- [GitHub Docs — Cloning a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository)
- [GitHub Docs — About authentication to GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github)
- [GitHub Docs — Caching Git credentials](https://docs.github.com/en/get-started/git-basics/caching-your-github-credentials-in-git)
- [GitHub CLI quickstart](https://docs.github.com/en/github-cli/github-cli/quickstart)
- [Pro Git — Free online book](https://git-scm.com/book/en/v2)
- [GNU Bash manual](https://www.gnu.org/software/bash/manual/bash.html)

---

## Historical source — Original 01edu Gitea instructions (unaltered)

The following original instructions are retained verbatim for source traceability. Use the GitHub adaptation above for this learning-platform repository; original Gitea placeholders and its grading button are not available here.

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

**Navigation:** [↑ Quest 1](../README.md) · [Go Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
