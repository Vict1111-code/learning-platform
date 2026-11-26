## lem-in

### Objectives

This project is meant to make you code a digital version of an ant farm.

Create a program `lem-in` that will read from a file (describing the ants and the colony) given in the arguments.

Upon successfully finding the quickest path, `lem-in` will display the content of the file passed as argument and each move the ants make from room to room.

How does it work?

- You make an ant farm with tunnels and rooms.
- You place the ants on one side and look at how they find the exit.

You need to find the quickest way to get `n` ants across a colony (composed of rooms and tunnels).

- At the beginning of the game, all the ants are in the room `##start`. The goal is to bring them to the room `##end` with as few moves as possible.
- The shortest path is not necessarily the simplest.
- Some colonies will have many rooms and many links, but no path between `##start` and `##end`.
- Some will have rooms that link to themselves, sending your path-search spinning in circles. Some will have too many/too few ants, no `##start` or `##end`, duplicated rooms, links to unknown rooms, rooms with invalid coordinates and a variety of other invalid or poorly-formatted input. In those cases the program will return an error message `ERROR: invalid data format`. If you wish, you can elaborate a more specific error message (example: `ERROR: invalid data format, invalid number of Ants` or `ERROR: invalid data format, no start room found`).

You must display your results on the standard output in the following format :

```console
number_of_ants
the_rooms
the_links

Lx-y Lz-w Lr-o ...
```

- x, z, r represents the ants numbers (going from 1 to number_of_ants) and y, w, o represents the rooms names.

- A room is defined by `"name coord_x coord_y"`, and will usually look like `"Room 1 2", "nameoftheroom 1 6", "4 6 7"`.

- The links are defined by `"name1-name2"` and will usually look like `"1-2", "2-5"`.

Here is an example of this in practice :

```
##start
1 23 3
2 16 7
#comment
3 16 3
4 16 5
5 9 3
6 1 5
7 4 8
##end
0 9 5
0-4
0-6
1-3
4-3
5-2
3-5
#another comment
4-2
2-1
7-6
7-2
7-4
6-5
```

Which corresponds to the following representation :

```console
        _________________
       /                 \
  ____[5]----[3]--[1]     |
 /            |    /      |
[6]---[0]----[4]  /       |
 \   ________/|  /        |
  \ /        [2]/________/
  [7]_________/
```

### Instructions

- You need to create tunnels and rooms.
- A room will never start with the letter `L` or with `#` and must have no spaces.
- You join the rooms together with as many tunnels as you need.
- A tunnel joins only two rooms together never more than that.
- A room can be linked to multiple rooms.
- Two rooms can't have more than one tunnel connecting them.
- Each room can only contain one ant at a time (except at `##start` and `##end` which can contain as many ants as necessary).
- Each tunnel can only be used once per turn.
- To be the first to arrive, ants will need to take the shortest path or paths. They will also need to avoid traffic jams as well as walking all over their fellow ants.
- You will only display the ants that moved at each turn, and you can move each ant only once and through a tunnel (the room at the receiving end must be empty).
- The rooms names will not necessarily be numbers, and in order.
- Any unknown command will be ignored.
- The program must handle errors carefully. In no way can it quit in an unexpected manner.
- The coordinates of the rooms will always be `int`.
- Your project must be written in **Go**.
- The code must respect the [**good practices**](../good-practices/README.md).
- It is recommended to have **test files** for [unit testing](https://go.dev/doc/tutorial/add-a-test).

### Allowed packages

- Only the [standard Go](https://golang.org/pkg/) packages are allowed.

### Usage

Example 1 :

```
$ go run . test0.txt
3
##start
1 23 3
2 16 7
3 16 3
4 16 5
5 9 3
6 1 5
7 4 8
##end
0 9 5
0-4
0-6
1-3
4-3
5-2
3-5
4-2
2-1
7-6
7-2
7-4
6-5

L1-3 L2-2
L1-4 L2-5 L3-3
L1-0 L2-6 L3-4
L2-0 L3-0
$
```

Example 2 :

```
$ go run . test1.txt
3
##start
0 1 0
##end
1 5 0
2 9 0
3 13 0
0-2
2-3
3-1

L1-2
L1-3 L2-2
L1-1 L2-3 L3-2
L2-1 L3-3
L3-1
$
```

Example 3 :

```
$ go run . test1.txt
3
2 5 0
##start
0 1 2
##end
1 9 2
3 5 4
0-2
0-3
2-1
3-1
2-3

L1-2 L2-3
L1-1 L2-1 L3-2
L3-1
$
```

### Bonus

- As a bonus you can create an ant farm visualizer that shows the ants moving trough the colony.

  - Here is an usage example : `./lem-in ant-farm.txt | ./visualizer`

  - The coordinates of the room will be useful only here.

This project will help you learn about :

- Algorithmic
- Ways to receive data
- Ways to output data
- Manipulation of strings
- Manipulation of structures

---

## Reconstruction learning guide

> **Editorial guidance only.** The original 01edu instructions above, the [original peer audit](./audit/README.md), and the [original example corpus](./examples/README.md) are preserved. This section clarifies study progression and independent verification; it is not an official solution or a substitute for the audit.

### Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate to advanced algorithmic Go project (editorial classification).
- **Tech stack:** Go, permitted Go standard library packages, file I/O, automated Go tests, CLI tooling and Git.
- **Prerequisites:** Graph representations (adjacency lists), BFS and shortest paths, maps and slices, deterministic parsing, basic scheduling, and overflow/error-aware integer parsing.
- **Core concepts:** Graph validation and traversal, vertex/edge constraints, multiple feasible start-to-end routes, room occupancy, per-turn tunnel conflicts, ant scheduling, shortest completion time versus shortest single path, and algorithmic complexity.
- **Correctness distinction:** A shortest path for one ant is not automatically an optimal multi-ant schedule. Evaluate the complete move sequence and number of turns against the requirements of the original peer audit.

### Suggested implementation milestones

1. **Parse and validate:** Read the ant count, room declarations, start/end markers, comments and tunnel links into explicit data structures. Reject invalid counts, duplicate or malformed rooms, unknown endpoints, repeated links and invalid graph structures as required by the source.
2. **Find feasible paths:** Construct a graph and identify possible paths from the designated start room to end room. Test cycles and disconnected maps without unbounded traversal.
3. **Plan ant movement:** Evaluate route lengths and congestion, distribute ants where beneficial and produce a safe per-turn schedule with no intermediate-room occupancy conflicts and no tunnel used twice in one turn.
4. **Produce exact output:** Print the original farm description, a blank line, then each turn in the original `L<ant>-<room>` notation. Preserve source-specified error output for bad input.
5. **Check and optimize:** Verify every emitted move against room/tunnel constraints; compare turn counts against the audit's scenarios before optimizing allocation and runtime.

### Independent validation and audit checklist

- [ ] Parse the [official example cases](./examples/README.md) `example00`–`example07` as well as `badexample00` and `badexample01`. The example corpus is in a Markdown reference: copy its code blocks into input files; they are **not** separate `.txt` files in this curriculum tree.
- [ ] Validate the official maximum turn counts: `example00` **6**, `example01` **8**, `example02` **11**, `example03` **6**, `example04` **6**, `example05` **8**.
- [ ] Invalid inputs, including zero ants and a malformed graph, return the source-required `ERROR: invalid data format` prefix without crashing.
- [ ] The audit's larger cases `example06` (100 ants) and `example07` (1,000 ants) meet the stated performance limits when measured on a comparable machine (audit gives 1.5 and 2.5 minutes respectively; results are hardware-dependent).
- [ ] Every ant starts in `##start`, moves at most once per turn and eventually reaches `##end`.
- [ ] No two ants occupy the same intermediate room in a turn; each tunnel is used at most once per turn.
- [ ] Cycles, self-links, duplicate edges, unknown room names, no route and duplicate start/end markers are handled deliberately.
- [ ] Results are correct on repeated runs; any different but valid schedules are checked for validity and completion time rather than rejected for not matching an example line-for-line.
- [ ] The original allowed-packages restriction, CLI interface and [official good-practices reference](../good-practices/README.md) are respected.

### Learning Resources

- [Go standard library — bufio](https://pkg.go.dev/bufio)
- [Go standard library — strconv](https://pkg.go.dev/strconv)
- [Go standard library — testing](https://pkg.go.dev/testing)
- [Breadth-first search — conceptual overview](https://en.wikipedia.org/wiki/Breadth-first_search)
- [Shortest-path problem — background](https://en.wikipedia.org/wiki/Shortest_path_problem)
- [Go official — adding a test](https://go.dev/doc/tutorial/add-a-test)
- [Original peer audit](./audit/README.md)
- [Source-provided examples](./examples/README.md)

**Provenance:** The unchanged project instruction, audit and examples were directly compared with `01-edu/public@master/subjects/lem-in/` on 2026-11-05 and matched exactly before this guide was appended. No executable ant-farm solution was built or benchmarked during this reconstruction.

---

**Navigation:** [↑ Imperative Go projects](../INDEX.md) · [Track roadmap](../QUESTS.md) · [Curriculum map](../../README.md)
