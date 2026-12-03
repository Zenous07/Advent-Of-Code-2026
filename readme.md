# 🎄 Advent of Code 2026

![Language](https://img.shields.io/badge/language-Python-blue)
![Event](https://img.shields.io/badge/Advent%20of%20Code-2026-green)
![Stars](https://img.shields.io/badge/stars-2-yellow)

My solutions to [Advent of Code 2026](https://adventofcode.com/2026), an annual set of Christmas-themed programming puzzles. Each day has two parts, and every solved part earns a ⭐.

Every day's folder includes the puzzle description, the solution code, and a write-up of the approach and complexity.

## Table of Contents

- [Progress](#progress)
- [Repository Structure](#repository-structure)
- [Getting Started](#getting-started)
- [Running a Solution](#running-a-solution)
- [Adding a New Day](#adding-a-new-day)
- [Notes](#notes)
- [Acknowledgements](#acknowledgements)

## Progress

| Day | Puzzle | Part 1 | Part 2 | Approach |
|:---:|--------|:------:|:------:|----------|
| [01](./Day1) | Dusty Shed | [⭐](./Day1/Challange1) | [⭐](./Day1/Challange2) | Frequency counting with a heap |
| [02](./Day2) | Fulminating Farmland | [⭐](./Day2/Challange1) | [⭐](./Day2/Challange2) | Cycle pointer simulation, greedy reordering by letter counts |

> Update this table after solving each day.

## Repository Structure

```
AdventOfCode2026/
├── readme.md                 # Project overview (this file)
├── DayN/
│   ├── readme.md             # Puzzle story and questions
│   ├── Challange1/           # Part 1
│   │   ├── input.txt         # Puzzle input
│   │   ├── readme.md         # Approach and complexity
│   │   └── solution.py       # Solution code
│   └── Challange2/           # Part 2
│       ├── input.txt
│       ├── readme.md
│       └── solution.py
└── ...
```

Every day follows the same layout, where `N` is the day number (`Day1`, `Day2`, ...).

## Getting Started

**Prerequisites**

- Python 3.8 or newer
- No external dependencies

**Clone the repository**

```bash
git clone https://github.com/<your-username>/AdventOfCode2026.git
cd AdventOfCode2026
```

## Running a Solution

```bash
python DayN/ChallangeX/solution.py
```

For example, Day 1 Part 1:

```bash
python Day1/Challange1/solution.py
```

Each script reads `input.txt` from its own folder, so it can be run from any working directory.

## Adding a New Day

1. Create a folder named `DayN` with a `readme.md` containing the puzzle story and questions.
2. Inside it, create `Challange1` and `Challange2`.
3. In each challenge folder, add:
   - `input.txt` with your puzzle input
   - `solution.py` with your solution
   - `readme.md` explaining the approach, walkthrough, and time and space complexity
4. Add a row to the [Progress](#progress) table and update the stars badge.
5. Commit with a message such as `Add Day N solutions and write-ups`.

## Notes

- Puzzle inputs are unique to each account. To run the code on your own input, replace `input.txt` in the challenge folder with the one from your Advent of Code account.
- Solutions are written for clarity first, with complexity discussed in each challenge's readme.

## Acknowledgements

- [Advent of Code](https://adventofcode.com/) by Eric Wastl for the puzzles. Puzzle text and inputs belong to Advent of Code; this repository only contains my own solutions and notes.