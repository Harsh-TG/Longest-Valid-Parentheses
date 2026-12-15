
# Longest Valid Parentheses

## Problem Description
Given a string containing only '(' and ')', find the length of the longest valid (well-formed) parentheses substring.

## Examples

**Example 1:**
- Input: s = "(()"
- Output: 2
- Explanation: The longest valid substring is "()".

**Example 2:**
- Input: s = ")()())"
- Output: 4
- Explanation: The longest valid substring is "()()".

**Example 3:**
- Input: s = ""
- Output: 0

## Approach: Stack

I used a stack-based approach to solve this problem efficiently.

### How It Works
1. Initialize a stack with -1 to track the starting boundary.
2. Traverse the string from left to right.
3. If the current character is '(', push its index onto the stack.
4. If the current character is ')', pop the top element.
5. If the stack becomes empty, push the current index as the new boundary.
6. Otherwise, calculate the valid substring length and update the maximum length.

## Python Solution

The solution is implemented in Python using a stack.

## Complexity Analysis

- **Time Complexity:** O(n) - We traverse the string once.
- **Space Complexity:** O(n) - The stack stores character indexes.

## Test Cases

| Input | Output |
|---|---|
| "(()" | 2 |
| ")()())" | 4 |
| "" | 0 |

## Technologies Used
- Python 3
- Stack Data Structure

## Author
Harsh Tyagi

## Repository
This repository contains my Python solution for the Longest Valid Parentheses problem.
