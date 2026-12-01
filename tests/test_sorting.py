import unittest

import _bootstrap  # noqa: F401
from courier_planner.models import Parcel
from courier_planner.sorting import merge_sort_parcels


class MergeSortTests(unittest.TestCase):
    def test_sorts_priority_then_deadline_then_reward(self):
        parcels = [
            Parcel("A", "A", "D1", 1.0, 3, 5, 10),
            Parcel("B", "B", "D1", 1.0, 5, 8, 10),
            Parcel("C", "C", "D1", 1.0, 5, 2, 10),
            Parcel("D", "D", "D1", 1.0, 5, 2, 30),
        ]
        result = merge_sort_parcels(parcels)
        self.assertEqual([item.parcel_id for item in result], ["D", "C", "B", "A"])

    def test_is_stable_for_equal_keys_and_does_not_mutate_input(self):
        first = Parcel("A", "A", "D1", 1.0, 3, 5, 10)
        second = Parcel("B", "B", "D1", 1.0, 3, 5, 10)
        original = [first, second]
        result = merge_sort_parcels(original)
        self.assertEqual(result, original)
        self.assertEqual(original, [first, second])

    def test_empty_and_single_item(self):
        self.assertEqual(merge_sort_parcels([]), [])
        parcel = Parcel("A", "A", "D1", 1.0, 1, 10, 5)
        self.assertEqual(merge_sort_parcels([parcel]), [parcel])


if __name__ == "__main__":
    unittest.main()
