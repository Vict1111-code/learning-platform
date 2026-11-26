## auto-jobs

### Instructions

In this exercise, you will create four files called `task1`, `task2`, `task3`, and `task4`, which will contain the necessary formulas to set up a group of scheduled tasks in the group

##### task1:

Time: `Every Friday, at 20:41`
Command: `echo "01"`

##### task2:

Time: `Every minute`
Command: `sh /home/user01/check`

##### task3:

Time: `Everyday midnight at 12 AM`
Command: `sh /home/user01/backup`

##### task4:

Time: `After Every Reboot`
Command: `01exec`

All file content must be in this format:

```console
$ cat task-example | cat -e
* * * * * {command}$
$
```

Once it is done, use the command below to create the file `auto-jobs.tar` to be submitted.

```console
$ tar -cf auto-jobs.tar task1 task2 task3 task4
$ ls
task1 task2 task3 task4 auto-jobs.tar
```

**Only `auto-jobs.tar` should be submitted.**

### Hints

Linux Cron utility is an effective way to schedule a routine background job at a specific time and/or day on an on-going basis.

You can use the `crontab` command to manage your jobs. This command can be called in four different ways:

`crontab -l`: List the jobs for the current user
`crontab -r`: Remove all jobs for the current users.
`crontab -e`: Edit jobs for the current user.

##### Linux Crontab Format:

`MIN HOUR DOM MON DOW CMD`

##### Table: Crontab Fields (Linux Crontab Syntax):

| Field | Description  |               Allowed Value |
| ----: | ------------ | --------------------------: |
|   MIN | Minute field |                     0 to 59 |
|  HOUR | Hour field   |                     0 to 23 |
|   DOM | Day of month |                        1-31 |
|   MON | Month field  |                        1-12 |
|   DOW | Day Of Week  |                         0-6 |
|   CMD | Command      | Any command to be executed. |

##### Examples:

1. Schedule a job every hour at the fifth minute, every day: `5 * * * * {command}`

2. Schedule a job 5 minutes after midnight every day: `5 0 * * * {command}`

> You have to use Man or Google to know more about commands flags, in order to solve this exercise!
> Google and Man will be your friends!

### References

- [an editor for cron schedule expressions](https://crontab.guru/).


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`in-the-dark`](../in-the-dark/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Cron syntax for scheduled jobs.

### Implementation milestones

1. Write one cron line per task file with the right five time fields and command.

### Independent test matrix

- [ ] Check each expression with crontab.guru.

### Original audit and source boundaries

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [crontab(5) man page](https://man7.org/linux/man-pages/man5/crontab.5.html)
- [crontab.guru (cron expression checker)](https://crontab.guru/)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/auto-jobs); original Git blob `515a1d0c04278c20ca2555f3e85f5e795416b39a`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
