## Change struct

### Instructions

You need to rearrange the file structure that you created earlier in the "file-struct" exercise.

Use the correct commands to create the following file structure:

    - Copy the `struct` repo that you created and change its name to `new_struct`.
    - Create the `0_to_3` and `6_to_9` folders.
    - Move the folder `0, 1, 2 and 3` inside the `0_to_3` folder.
    - Move the folder `6, 7, 8 and 9` inside the `6_to_9` folder.
    - Remove the folder `5`.
    - Rename the folder `A`, to `new_folder`
    - Copy the folder `1` inside the folder `8`

```console
$ tree new_struct/
new_struct/
├── 0_to_3
│   ├── 0
│   ├── 1
│   ├── 2
│   └── 3
│       └── text.txt
├── 4
│   └── text2.txt
├── 6_to_9
│   ├── 6
│   ├── 7
│   ├── 8
│   │   └── 1
│   └── 9
└── new_folder
    └── text3.txt
```

Once it is done, use the command below to create the file `change-struct.tar` to be submitted.

```console
$ cd new_struct/
$ tar -cf change-struct.tar *
$ ls
0_to_3  4  6_to_9  change-struct.tar  new_folder
```

**Only `change-struct.tar` should be submitted.**

### Hints

Here is an example of how to move, rename, copy and delete a file or repo:

**_Copy_**

```console
cp `file to copy` `path of destination`
cp -r `repo to copy` `path of destination`
```

**_Move or Rename_**

```console
$ mv `file to move` `path of destination`
$ mv -r `repo to move` `path of destination`
$ ls
text.txt old_repo
$ mv text.txt new_text.txt
$ mv old_repo new_repo
$ ls
new_text.txt old_repo
```

**_Delete_**

```console
$ rm `file to remove`
$ rm -r `repo to remove`
```

> You have to use Man or Google to know more about commands flags, in order to solve this exercise!
> Google and Man will be your friends!


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`file-struct`](../file-struct/README.md) (it reuses `struct/`).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Copying, moving, renaming and removing directories.

### Implementation milestones

1. Copy `struct` to `new_struct` with `cp -r`.
2. Create `0_to_3` and `6_to_9` and move the numbered folders in.
3. Remove `5`, rename `A`, copy `1` into `8`.

### Independent test matrix

- [ ] `tree new_struct/` matches the statement.

### Original audit and source boundaries

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [coreutils — cp](https://www.gnu.org/software/coreutils/manual/html_node/cp-invocation.html)
- [coreutils — mv](https://www.gnu.org/software/coreutils/manual/html_node/mv-invocation.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/change-struct); original Git blob `556dbd34fb2f41e8960dca7589d651219793acb5`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 1](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
