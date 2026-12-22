# odd-even-linked-list

Regrouping a singly linked list so that all odd-positioned nodes
(1st, 3rd, 5th, ...) come before all even-positioned nodes (2nd,
4th, 6th, ...), built entirely from scratch in O(1) extra space
by relinking nodes in place. Positions are 1-indexed, matching the
classic formulation of this problem, and each group's relative
internal order is preserved.

## Decisions worth knowing

- **Two pointers, `odd` and `even`, walk their own interleaved
  chain of nodes simultaneously** - `odd` always points at the
  last odd-positioned node linked so far, `even` at the last
  even-positioned one, letting both chains be built in a single
  forward pass.
- **`even_head` is saved *before* the rewiring starts** - by the
  time the odd chain's tail is reached (needed to splice the even
  chain onto it), the `even` pointer has already moved on and no
  longer points to the start of its own chain, so this reference
  must be captured early or it would be lost.
- **Grouping is by *position*, not value** - this is explicitly
  different from, and not to be confused with, partitioning a
  list by whether each node's *value* is odd or even (a distinct
  problem this project does not solve).

## Usage

```python
from odd_even_linked_list import group_odd_even, to_linked_list, to_list

to_list(group_odd_even(to_linked_list([1, 2, 3, 4, 5])))  # [1, 3, 5, 2, 4]
```

## Tests

`pytest` (7 tests) plus an end-to-end demo: a round-robin task-
queue regrouping scenario, a relative-order-preservation check,
degenerate cases, and 200 random lists matched against an
independent slicing-based reference
(`values[0::2] + values[1::2]`).

- `test_many_random_lists_match_a_slicing_based_reference` is the
  strongest available correctness check - confirming the
  `even_head` bookkeeping correctly splices the even chain onto
  the odd chain's tail across many random list lengths.

## Known limitations

- Mutates the original list's node `next` pointers in place rather
  than building a new list; a caller needing to preserve the
  original list structure must build a fresh copy first, as the
  test suite and demo do via `to_linked_list`.
- Groups strictly by node position in the list, not by any
  property of the node's value - a caller wanting a value-based
  odd/even partition needs a different function entirely.
