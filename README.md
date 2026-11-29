# Stacks and Queues Lab

## Overview

This project demonstrates the implementation of two fundamental data structures in Python: stacks and queues.

The stack is used to validate balanced parentheses, while the queue simulates a customer raffle system that randomly selects a winner and removes customers in the order they entered.

## Learning Objectives

- Implement stack and queue data structures.
- Understand LIFO (Last In, First Out) behavior.
- Understand FIFO (First In, First Out) behavior.
- Apply data structures to real-world problems.
- Validate functionality using automated unit tests.
- Practice Git branching, committing, and merging.

## Technologies Used

- Python 3.8+
- Python random module
- Python unittest module
- Git and GitHub
- Visual Studio Code

## Project Structure

```text
stacks-and-queues-lab/
├── custom_stack.py
├── custom_queue.py
├── test_structures.py
├── .gitignore
└── README.md
```

## Stack Implementation

The `custom_stack.py` file contains the `is_valid_parentheses(s: str) -> bool` function.

The function uses a Python list as a stack to determine whether parentheses, square brackets, and curly braces are correctly balanced and nested.

### How It Works

1. Initialize an empty stack.
2. Define a dictionary of matching bracket pairs.
3. Push opening brackets onto the stack.
4. When a closing bracket is encountered, check whether
   it matches the most recent opening bracket.
5. Return False if a mismatch occurs.
6. Return True if the stack is empty after processing
   the entire string.

### Example Results

| Input | Expected Output |
| --- | --- |
| `()` | True |
| `{[()]}` | True |
| `([]{})` | True |
| `(` | False |
| `([)]` | False |
| `(()` | False |

## Queue Implementation

The `custom_queue.py` file contains the `Queue` class, which uses a Python list to store customer entries.

The queue follows FIFO behavior, meaning the first customer added is the first customer removed.

### Queue Methods

| Method | Description |
| --- | --- |
| `enqueue(item)` | Adds an item to the end of the queue. |
| `dequeue()` | Removes and returns the first item. |
| `peek()` | Returns the first item without removing it. |
| `is_empty()` | Checks whether the queue is empty. |
| `select_and_announce_winner()` | Randomly selects a winner and removes all customers up to and including the winner. |

### Customer Raffle System

The raffle system:

1. Adds 20 customers to the queue during test setup.
2. Randomly selects a winning customer.
3. Removes customers from the front of the queue up to
   and including the winner.
4. Returns the winning customer's name.
5. Preserves the remaining customers in their original order.

The winner selection method returns None if the queue is empty.

## Installation

Clone the repository:

```bash
git clone https://github.com/a-gbatie/stacks-and-queues-lab.git
```

Navigate to the project directory:

```bash
cd stacks-and-queues-lab
```

Verify that Python is installed:

```bash
python3 --version
```

No external dependencies are required.

## Running the Project and Tests

Run the provided automated test file from the project root:

```bash
python3 test_structures.py
```

The test file demonstrates both the stack validator
and the customer raffle system.

For more detailed test output, run:

```bash
python3 -m unittest test_structures -v
```

## Testing Results

All five provided automated unit tests passed successfully.

| Test | Result |
| --- | --- |
| Queue enqueue count | Passed |
| Queue peek | Passed |
| Random winner selection | Passed |
| Valid parentheses | Passed |
| Invalid parentheses | Passed |

### Screenshot of Completed Tests

![alt text](image.png)

## Time Complexity

| Operation | Time Complexity |
| --- | --- |
| Stack push | O(1) amortized |
| Stack pop | O(1) |
| Parentheses validation | O(n) |
| Queue enqueue | O(1) amortized |
| Queue dequeue | O(n) |
| Queue peek | O(1) |
| Queue is_empty | O(1) |
