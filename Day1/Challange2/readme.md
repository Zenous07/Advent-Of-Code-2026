# Day 1 – Challenge 2 Solution: Dusty Shed

## Problem Recap

Given the same list of container ID numbers, find the three IDs that appear **least** often and multiply them together.

## Approach

The solution follows the same three stages as Challenge 1, with one key difference in how the heap is used: count, rank, and multiply.

1. **Count the occurrences.** Walk through the list once and record how many times each ID appears using a dictionary (ID → count).
2. **Rank with a heap.** Python's `heapq` is a *min-heap*, meaning it always returns the smallest item first. Since this challenge wants the *least* frequent IDs, the counts are stored as they are, with no negation. The ID with the lowest count then sits at the top of the heap.
3. **Pick the bottom three and multiply.** Pop three entries from the heap, take the ID from each, and multiply them into a running product starting at 1. A guard checks that the heap is not empty, so the program does not crash if there are fewer than three distinct IDs.

## Difference from Challenge 1

| | Challenge 1 (most common) | Challenge 2 (least common) |
|---|---|---|
| Value stored with each ID | Negative count | Positive count |
| Why | Flips the min-heap into a max-heap | The min-heap already returns the smallest count first |
| First entry popped | Highest count | Lowest count |

Everything else, including counting, looping three times, and multiplying, is identical.

## Code Walkthrough

- **Frequency dictionary:** Loops over every ID. If the ID is already a key, its count is incremented; otherwise it is added with a count of 1.
- **Heap construction:** Each dictionary entry is pushed onto the heap as a pair of count and ID. Because Python compares tuples element by element, the lowest count comes out first. If two IDs have the same count, the smaller ID comes out first.
- **Extraction loop:** Runs exactly three times, popping the current least frequent entry and multiplying its ID into the result.
- **Input handling:** The input file is located relative to the script file itself, so it can be run from any working directory. The whole file is split on whitespace and each token is converted to an integer.
- **Output:** The final product is printed.

## Time Complexity

Let **n** be the number of IDs in the input and **k** be the number of distinct IDs.

| Step | Time |
|------|------|
| Counting occurrences | O(n) |
| Pushing k entries onto the heap | O(k log k) |
| Popping the bottom 3 entries | O(log k) each, so O(log k) total |
| **Overall** | **O(n + k log k)** |

In the worst case, where nearly every ID is unique, k is close to n and the overall time becomes **O(n log n)**.

## Space Complexity

- The dictionary stores one entry per distinct ID: O(k)
- The heap also stores one entry per distinct ID: O(k)
- The input list itself takes O(n)

**Overall: O(n)** in the worst case.

## Possible Improvements

- Building the heap in one step from the full list of entries (heapify) costs O(k) instead of O(k log k).
- Since only three entries are needed, a "smallest-N" selection brings the ranking step down to roughly O(k), making the whole solution **O(n)**.
- Python's `Counter` class can replace the manual counting loop for shorter and cleaner code.
- Challenges 1 and 2 share the counting step, so both answers can be computed from a single frequency table instead of building it twice.