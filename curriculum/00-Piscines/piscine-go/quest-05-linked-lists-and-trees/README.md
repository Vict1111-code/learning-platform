# Quest 05 — Linked Lists and Trees

**Recommended sequence:** prerequisite-based editorial order; not an official 01edu unlock schedule.

## Prerequisites

Complete the preceding Go quests covering structs, pointers, `interface{}`, type assertions, slices, function callbacks, recursion and comparison-based sorting. Learners should be able to follow pointer links and reason about `nil`.

## Learning objectives

Build and traverse linked lists; preserve head/tail invariants when mutating nodes; apply higher-order callbacks; maintain ordered lists; construct, traverse, validate and modify binary-search trees. Explain edge cases and test pointer/link integrity after changes.

## Required exercise order (not alphabetical)

### Linked-list fundamentals

1. [`listpushfront`](./listpushfront/README.md) — Head insertion; introduce NodeL/List and empty-list invariants
2. [`listpushback`](./listpushback/README.md) — Tail insertion; maintain Head and Tail
3. [`listsize`](./listsize/README.md) — Count nodes by traversal
4. [`listlast`](./listlast/README.md) — Read final node data, including empty list
5. [`listat`](./listat/README.md) — Access zero-based node positions safely

### Callbacks and linked-list mutation

6. [`listforeach`](./listforeach/README.md) — Apply callbacks to all nodes
7. [`listforeachif`](./listforeachif/README.md) — Apply callbacks only when a predicate matches
8. [`listfind`](./listfind/README.md) — Find the first matching Data field
9. [`listreverse`](./listreverse/README.md) — Reverse links and update Head/Tail
10. [`listremoveif`](./listremoveif/README.md) — Delete matching elements and repair links
11. [`listclear`](./listclear/README.md) — Reset the list to an empty state

### Sorting, merging and insertion

12. [`listsort`](./listsort/README.md) — Introduce NodeI; sort an integer linked list
13. [`listmerge`](./listmerge/README.md) — Append existing NodeL chains without allocating new nodes
14. [`sortedlistmerge`](./sortedlistmerge/README.md) — Merge pre-sorted NodeI lists
15. [`sortlistinsert`](./sortlistinsert/README.md) — Insert into a pre-sorted NodeI list

### Binary-search trees

16. [`btreeinsertdata`](./btreeinsertdata/README.md) — Build BST nodes with Left, Right and Parent links
17. [`btreeapplypreorder`](./btreeapplypreorder/README.md) — Visit nodes root-left-right
18. [`btreeapplypostorder`](./btreeapplypostorder/README.md) — Visit nodes left-right-root
19. [`btreeapplyinorder`](./btreeapplyinorder/README.md) — Visit nodes left-root-right
20. [`btreeapplybylevel`](./btreeapplybylevel/README.md) — Visit nodes breadth-first
21. [`btreelevelcount`](./btreelevelcount/README.md) — Calculate height in levels
22. [`btreemin`](./btreemin/README.md) — Find minimum node via left links
23. [`btreemax`](./btreemax/README.md) — Find maximum node via right links
24. [`btreeisbinary`](./btreeisbinary/README.md) — Validate the full BST ordering invariant
25. [`btreesearchitem`](./btreesearchitem/README.md) — Find an existing TreeNode by Data before transplant/deletion
26. [`btreetransplant`](./btreetransplant/README.md) — Replace a subtree with consistent Parent/root links
27. [`btreedeletenode`](./btreedeletenode/README.md) — Delete a BST node while preserving ordering

## Source and prerequisite notes

- `listpushfront` through `listclear` use `NodeL`/`List` with `interface{}` data. `listsort`, `sortedlistmerge` and `sortlistinsert` use the separate integer-only `NodeI`; do not conflate the node types.
- The original `listforeachif` statement's `IsPositiveNode` example asserts `int` even for additional numeric type cases; review the supplied snippet critically when testing instead of silently modifying the preserved source.
- `btreetransplant` and `btreedeletenode` sample programs use `BTreeSearchItem`. The authentic official `btreesearchitem` subject has now been recovered and placed before both; complete it before using that helper.
- Some tree instructions do not specify duplicate-key or nil-root policies; do not present editorial test ideas as official audit requirements.

## Completion criteria

- [ ] Complete all original exercise requirements in the recommended order.
- [ ] For list mutations, test empty/singleton/multiple-node cases, head/tail consistency and preserved traversal.
- [ ] For BST tasks, test traversal order, parent links and root changes; confirm ordering is preserved following modifications.
- [ ] Explain the relevant complexity and prerequisite concepts without reference solutions.
- [ ] Check any supplied audit independently; original task statements remain authoritative.

## Learning resources

- [Go Tour — Structs](https://go.dev/tour/moretypes/2)
- [Go Tour — Pointers](https://go.dev/tour/moretypes/1)
- [Go Specification — Function types](https://go.dev/ref/spec#Function_types)
- [Binary search tree — overview](https://en.wikipedia.org/wiki/Binary_search_tree)
- [Tree traversal — overview](https://en.wikipedia.org/wiki/Tree_traversal)
