"""Regrouping a singly linked list so that all nodes at odd
positions (1st, 3rd, 5th, ...) come first, followed by all nodes
at even positions (2nd, 4th, 6th, ...), built from scratch in
O(1) extra space by relinking nodes in place - positions are
1-indexed, matching the classic formulation of this problem, and
the relative order *within* each group is preserved."""

from __future__ import annotations

from dataclasses import dataclass

__all__ = ["ListNode", "group_odd_even", "to_linked_list", "to_list"]


@dataclass
class ListNode:
    value: int
    next: "ListNode | None" = None


def to_linked_list(values: list[int]) -> ListNode | None:
    head: ListNode | None = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def to_list(head: ListNode | None) -> list[int]:
    values = []
    node = head
    while node is not None:
        values.append(node.value)
        node = node.next
    return values


def group_odd_even(head: ListNode | None) -> ListNode | None:
    """Returns the head of the list formed by regrouping all
    odd-positioned nodes (1-indexed) before all even-positioned
    nodes, preserving each group's relative internal order,
    in-place and in O(1) extra space.

    Two pointers, `odd` and `even`, walk their own interleaved
    chain of nodes simultaneously - `odd` always points at the
    last odd-positioned node linked so far, `even` at the last
    even-positioned one. `even_head` is saved before the
    rewiring starts, since it is needed at the very end to splice
    the even chain onto the tail of the odd chain; saving it first
    is necessary because by the time the odd chain's tail is
    reached, the `even` pointer has moved on and no longer points
    to the start of its own chain.
    """
    if head is None or head.next is None:
        return head

    odd = head
    even = head.next
    even_head = even

    while even is not None and even.next is not None:
        odd.next = even.next
        odd = odd.next
        even.next = odd.next
        even = even.next

    odd.next = even_head

    return head
