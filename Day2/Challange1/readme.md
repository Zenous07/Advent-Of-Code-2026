# Day 2 – Challenge 1 Solution: Fulminating Farmland

## Problem Recap

Waypoints repeat in a cycle of six colors: `roygbv`. A robot starts on a red waypoint and follows a program (a string of color letters). For each instruction, it travels forward to the very next waypoint of that color. The task is to find the total distance traveled over the whole program.

A key detail: if the robot is already on the requested color, it does not stay put. It travels a full 6 waypoints to the next one of that color.

## Approach

The solution simulates the robot directly using a pointer that walks around the color cycle.

1. **Track the robot's position in the cycle.** A pointer holds the current index (0 to 5) in `roygbv`. Moving forward by one waypoint increments the pointer, wrapping back to 0 after 5 using modulo 6.
2. **Walk until the color matches.** For each instruction, keep stepping the pointer forward and counting steps until the waypoint at the pointer matches the requested color.
3. **Add the distance and move off the waypoint.** Add the counted steps to the running total. Then advance the pointer by one more position, since the robot has to leave the waypoint it just reached, and reset the step counter to 1 to account for that move.

The "reset to 1" is what makes repeated colors work correctly. After landing on a color, the pointer is already one step ahead, so reaching the same color again requires five more steps, giving a total of 6.

## Code Walkthrough

- **Pattern and state:** The cycle is stored as the string `roygbv`. Three variables are kept: the pointer position, the current step count, and the running total distance.
- **Main loop:** Iterates over every instruction in the program, one character at a time.
- **Inner loop:** While the color at the pointer does not match the instruction, the pointer moves forward by one (wrapping at 6) and the step count goes up by one.
- **After a match:** The step count is added to the total, the pointer moves forward one position, and the step count is set to 1 for the next instruction.
- **Input handling:** The input file is located relative to the script file itself, so it can be run from any working directory. The whole file is read and stripped of leading and trailing whitespace, so the program is one continuous string of color letters.
- **Output:** The total distance is printed.

## Time Complexity

Let **n** be the number of instructions in the program.

| Step | Time |
|------|------|
| Inner loop per instruction | At most 6 pointer moves, so O(1) |
| Processing all n instructions | O(n) |
| **Overall** | **O(n)** |

The inner loop never runs more than six times per instruction because the cycle has only six colors.

## Space Complexity

- The pointer, step counter, and total each use constant space: O(1)
- The cycle string has a fixed length of 6: O(1)
- The input string itself takes O(n)

**Overall: O(n)** because of the input, with O(1) extra working space.

## Possible Improvements

- **Replace the inner loop with arithmetic.** Map each color to its index (0 to 5). The distance from the current index to the target index is the difference modulo 6, and if that comes out as 0 it should be 6. This gives O(1) per instruction with no walking.
- **Fix the first-instruction edge case.** The pointer and step counter both start at 0, so if the very first instruction is `r`, the robot is treated as having traveled 0 instead of 6 (it is already on red and must reach the next red). Starting the pointer at index 1 with the step counter at 1, which treats the robot as having already moved off the starting waypoint, makes the first instruction behave like every other one.
- **Validate the input.** The inner loop only terminates for the letters `r`, `o`, `y`, `g`, `b`, `v`. A stray character, such as a newline in the middle of the file, would make it loop forever, so skipping or rejecting invalid characters is safer.