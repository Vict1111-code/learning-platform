## job-regist

### Instruction

Create a script, `job-regist.sh`, that will be able to launch and monitor a specific job.

The script needs to launch a specific binary and track its status saving it into a `job.log` file every second. It must append the new update without modifying the previous content.

Each update needs to be appended to the file with the current format: `YYYY-MM-DD hh:mm:ss - <job status>`

The script should stop running as soon as the job it is tracking ends.

If the script is used with a wrong number of argument it should exit with a status code `1` and print the following error message: `"Error: wrong number of arguments!"`.

### Usage

Here an example of how the script should behave:

```console
$ cat job.sh
sleep 2
$ bash job-regist.sh job.sh
$ cat exp.log
2023-02-28 09:02:09 - [1]+  Running                 ...
2023-02-28 09:02:10 - [1]+  Running                 ...
$
```


---

## Reconstruction learning guide (editorial; original source above preserved)

### Prerequisites

[`auto-jobs`](../auto-jobs/README.md).

## Skills, Tech Stack & Concepts

Bash on Linux. **Focus:** Launching and monitoring jobs from a script.

### Implementation milestones

1. Check for exactly one argument, else print `Error: wrong number of arguments!` and exit 1.
2. Launch the given job in the background.
3. Every second append `YYYY-MM-DD hh:mm:ss - <jobs output>` to `job.log` without overwriting.
4. Stop when the job ends.

### Independent test matrix

- [ ] Earlier log lines are kept (append, not overwrite).
- [ ] Wrong argument count exits with status 1.

### Original audit and source boundaries

**Note:** The usage example shows `cat exp.log` although the instructions name the file `job.log`; follow the instructions.

The official subject has no public peer-audit file. Make scripts executable (`chmod +x`) and check output with `| cat -e`.

## Learning Resources

- [Bash — Job control basics](https://www.gnu.org/software/bash/manual/html_node/Job-Control-Basics.html)
- [Bash — Builtins (`read`, `declare`, `export`…)](https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html)

### Official provenance

[Official original](https://github.com/01-edu/public/tree/cf255dd85e85da3dfd55aee4873c89b25c14b04c/subjects/devops/job-regist); original Git blob `b390effe95d35de3d819a5fc485c0316ad5ffa4a`. Content before the divider is original and unchanged.

---

**Navigation:** [↑ Quest 4](../README.md) · [DevOps Piscine roadmap](../../QUESTS.md) · [All Piscines](../../../README.md)
