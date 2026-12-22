import random

from odd_even_linked_list import group_odd_even, to_linked_list, to_list


def _brute_force(values):
    return values[0::2] + values[1::2]


class TestGroupOddEven:
    def test_a_simple_example(self):
        assert to_list(group_odd_even(to_linked_list([1, 2, 3, 4, 5]))) == [1, 3, 5, 2, 4]

    def test_an_unsorted_list(self):
        result = to_list(group_odd_even(to_linked_list([2, 1, 3, 5, 6, 4, 7])))
        assert result == [2, 3, 6, 7, 1, 5, 4]

    def test_an_empty_list(self):
        assert to_list(group_odd_even(to_linked_list([]))) == []

    def test_a_single_node(self):
        assert to_list(group_odd_even(to_linked_list([1]))) == [1]

    def test_two_nodes_are_already_odd_even_grouped(self):
        assert to_list(group_odd_even(to_linked_list([1, 2]))) == [1, 2]

    def test_relative_order_within_each_group_is_preserved(self):
        """Position 1,3,5,... must stay in their original relative
        order among themselves, and likewise for positions
        2,4,6,... - not just any odd/even split of the values."""
        result = to_list(group_odd_even(to_linked_list([10, 20, 30, 40, 50, 60])))
        assert result == [10, 30, 50, 20, 40, 60]


class TestRandomStressAgainstBruteForce:
    def test_many_random_lists_match_a_slicing_based_reference(self):
        """The core correctness property: the in-place two-
        pointer rewiring must produce the same result as simply
        slicing a plain Python list into its odd- and even-
        indexed elements and concatenating them - confirming the
        even_head bookkeeping correctly splices the even chain
        onto the odd chain's tail, across many random list
        lengths."""
        rng = random.Random(1)
        for _ in range(200):
            n = rng.randint(0, 15)
            values = [rng.randint(0, 50) for _ in range(n)]
            got = to_list(group_odd_even(to_linked_list(values)))
            assert got == _brute_force(values)
