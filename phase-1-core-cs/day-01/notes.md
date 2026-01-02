# Day 1 — Time Complexity & Binary Search Foundations

## What is a program?
A program is a sequence of instructions that operate on memory.
Performance depends more on **algorithmic structure** than on language or hardware.

## Time Complexity (Intuition)
Time complexity describes how the amount of work grows as input size grows.

- O(1): Constant amount of work, independent of input size
- O(n): Work grows linearly with input
- O(n²): Nested dependency on input size
- O(log n): Problem size shrinks at each step

The key question is:
**What happens to the work when input size doubles?**

## Why Big-O ignores constants
Because for large inputs, growth rate dominates.
2n and 100n both scale linearly.

## Binary Search (Concept)
Binary search works by maintaining an invariant:
- If the target exists, it must lie within the current search range.

Each comparison removes half of the remaining search space.
This is not about speed — it is about **structure and guarantees**.
