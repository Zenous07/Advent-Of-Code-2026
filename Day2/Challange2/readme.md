# Day 2 – Challenge 2 Solution: Fulminating Farmland

## Problem Recap

The same robot and the same repeating `roygbv` waypoint cycle as Challenge 1, but now the program can be rearranged. The Elves want the ordering of instructions that makes the robot travel as far as possible. At every move, the robot should get the instruction that causes the longest trip from its current color. The task is to find the total distance of the best rearranged program, starting from a red waypoint.

## Approach

The solution is greedy: count the letters, build the best ordering directly from the counts, then simulate it.

1. **Count the occurrences.** Walk through the program once and record how many times each color letter appears using a dictionary (color → count). Only the counts matter, since the program can be freely rearranged.
2. **Build the best ordering.** From any waypoint, staying on the same color costs 6, the color just before it in the cycle costs 5, the one before that costs 4, and so on. So the best order is to use up every instruction of the current color first, then move backward through the cycle to the next color that still has instructions. Starting at red, that backward order is `r, v, b, g, y, o`. Each color is repeated by its count and the pieces are joined into one rearranged program. A color with a count of zero is simply skipped.
3. **Simulate the rearranged program.** Walk the pointer around the `roygbv` cycle exactly as in Challenge 1, adding up the distance of every move.

## Code Walkthrough

- **Frequency dictionary:** Loops over every letter. If the letter is already a key, its count is incremented; otherwise it is added with a count of 1.
- **Rearranged program:** Six checks run in the fixed order `r`, `v`, `b`, `g`, `y`, `o`. If a color is present in the dictionary, that letter repeated by its count is appended to the new string. Because this order is the backward walk through the cycle, the finished string is the greedy best ordering.
- **Pattern and state:** The cycle is stored as the string `roygbv`. The pointer starts at index 0 (red), and a running total distance is kept.
- **Main loop:** For each instruction in the rearranged program, the pointer first moves forward one position (wrapping at 6) and the step count is set to 1. This counts the move off the current waypoint before any searching begins.
- **Inner loop:** While the color at the pointer does not match the instruction, the pointer moves forward and the step count goes up by one. The final step count is added to the total.
- **First-instruction fix:** Moving the pointer and setting the step count *before* the inner loop, instead of after, means a first instruction of `r` correctly counts as 6. This removes the edge-case bug from Challenge 1.
- **Input handling:** The input file is located relative to the script file itself, so it can be run from any working directory. The whole file is read and stripped of leading and trailing whitespace, giving one continuous string of color letters.
- **Output:** The total distance is printed.

## Worked Example

For the program `rybryb`, the counts are r: 2, y: 2, b: 2. The rearranged order is `rr`, then `bb` (no `v`), then `yy` (no `g`), giving `rrbbyy`. The distances are 6, 6, 4, 6, 4, 6, which total 32, matching the puzzle's example.

## Time Complexity

Let **n** be the number of instructions in the program.

| Step | Time |
|------|------|
| Counting occurrences | O(n) |
| Building the rearranged string | O(n) |
| Simulating the moves (at most 6 pointer moves each) | O(n) |
| **Overall** | **O(n)** |

The dictionary never holds more than six keys, so every lookup and update is O(1).

## Space Complexity

- The dictionary holds at most six entries: O(1)
- The rearranged string has the same length as the input: O(n)
- The input string itself takes O(n)

**Overall: O(n)**.

## Possible Improvements

- **Skip the string and the simulation.** The answer can be computed straight from the counts. Within a color group, every instruction after the first costs 6. The first instruction of a group costs the backward gap from the previous group's color (5 when the previous color in the cycle is present, more when colors are missing). That makes the work after counting O(1).
- **Use `Counter` and a constant order.** Python's `Counter` replaces the manual counting loop, and a single constant string such as `rvbgyo` replaces the six separate `if` checks, which also makes the greedy rule easier to read.
- **Avoid silently dropping bad input.** Characters outside the six valid colors are counted in the dictionary but never added to the rearranged string, so they are ignored without any warning. Validating the input would catch problems such as uppercase letters or stray characters.