## job control

### Objectives

You must follow the same [principles](https://public.01-edu.org/subjects/0-shell/) as the first subject.

Job control refers to the ability to selectively stop (suspend) the execution of processes and continue (resume) their execution at a later point.

In `job control`, you will have to implement the following [builtins](https://www.gnu.org/savannah-checkouts/gnu/bash/manual/bash.html#Job-Control-Builtins):

- jobs
- bg
- fg
- kill

You must also be able to stop jobs with the `Ctrl + Z`.

### Instructions

- The project has to be written in a compiled language like (C, Rust Go or other), **interpreted languages like (Perl and others) are not allowed**.
- The code must respect the [good practices](https://public.01-edu.org/subjects/good-practices/)

This project will help you learn about:

- Job control
- Process creation and synchronization
- Commands syntax
- Scripting language

### Usage

```
student$ ./0-shell
$ ls -lRr / 2>1 >/dev/null  &
[1] 8287
$ sleep 50 &
[2] 8870
$ jobs
[1]-  Running                 ls -lRr / 2>1 >/dev/null  &
[2]+  Running                 sleep 50 &
$ jobs -l
[1]- 8287 Running                 ls -lRr / 2>1 >/dev/null  &
[2]+ 8870 Running                 sleep 50 &
$ kill 8287
[1]+  Terminated              ls -lRr / 2>1 >/dev/null
$ jobs
[2]+  Running                 sleep 50 &
$ exit
student$
```

---

## Reconstruction learning guide

> **Editorial supplement, not the original 01edu grading contract.** The historical source instructions above and the [original peer audit](./audit/README.md) are retained without changes.

### Prerequisites

Rust ownership and error handling, OS process IDs, process groups, terminal foreground/background states, POSIX signals and a working shell foundation.

### Skills, Tech Stack & Concepts

- **Estimated difficulty:** Advanced Unix process-control extension (editorial).
- **Tech stack:** Rust/Cargo, Unix command-line, source-permitted OS facilities.
- **Core concepts:** Background jobs, job table, PID/status tracking, `jobs` and `jobs -l`, `fg`, `bg`, `kill`, Ctrl+Z suspend and process/terminal coordination.

### Suggested implementation milestones

Design an explicit job-state model; integrate background execution; implement job listing and transitions; add foreground/background switching and signal handling with cleanup.

### Independent validation and audit considerations

Original audit's jobs/jobs -l PID display, background and foreground transitions, suspend/resume with Ctrl+Z, process termination, multiple concurrent jobs and cleanup after exit.

**Contract extension warning:** The official job-control example starts external commands such as `sleep` and uses redirection/background notation. This exceeds what the base 0-shell is required to support and partially conflicts with its ban on external binaries. Treat the additional behavior as belonging to this extension; document the permitted command execution approach and peer-audit interpretation rather than silently weakening the base project contract.

### Learning Resources

- [Rust std::process](https://doc.rust-lang.org/std/process/)
- [Rust std::os::unix](https://doc.rust-lang.org/std/os/unix/)
- [Linux process groups](https://man7.org/linux/man-pages/man2/setpgid.2.html)
- [Linux waitpid](https://man7.org/linux/man-pages/man2/waitpid.2.html)
- [Linux signal](https://man7.org/linux/man-pages/man7/signal.7.html)
- [Original peer audit](./audit/README.md)
