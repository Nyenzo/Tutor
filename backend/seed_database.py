"""
Seed Database Script

Populates Firestore with sample course data for Python Tutor application.
Run this script to add courses, lessons, practicals, quizzes, and flashcards.

Usage:
    python seed_database.py
"""

import sys
from datetime import datetime
from services.firestore_service import FirestoreService
from config import Config

def seed_courses(db: FirestoreService):
    """Create sample courses."""
    print("\n📚 Creating courses...")
    
    courses = [
        {
            'id': 'python_basics',
            'title': 'Learn Python Fundamentals',
            'description': 'Master the basics of Python programming including variables, data types, control flow, and functions.',
            'difficulty_level': 'beginner',
            'estimated_hours': 20,
            'total_lessons': 5,
            'created_at': datetime.now(),
            'updated_at': datetime.now()
        }
    ]
    
    for course in courses:
        course_id = course.pop('id')
        db.create_document('courses', course, course_id)
        print(f"  ✅ Created course: {course['title']}")
    
    return len(courses)


def seed_lessons(db: FirestoreService):
    """Create sample lessons."""
    print("\n📖 Creating lessons...")
    
    lessons = [
        {
            'id': 'intro_to_python',
            'course_id': 'python_basics',
            'title': 'Introduction to Python',
            'sequence_number': 1,
            'difficulty_level': 'beginner',
            'estimated_minutes': 30,
            'has_practical': True,
            'has_quiz': True,
            'content': '''# Welcome to Python!

## What is Python?

Python is a high-level, interpreted programming language known for its simplicity and readability. It's one of the most popular programming languages in the world.

## Why Learn Python?

- **Easy to Learn**: Python's syntax is clear and intuitive
- **Versatile**: Used in web development, data science, AI, automation, and more
- **Great Community**: Massive ecosystem of libraries and helpful developers
- **High Demand**: Python developers are in high demand across industries

## Your First Python Program

Let's start with the classic "Hello, World!" program:

```python
print("Hello, World!")
```

This simple line of code displays text on the screen. The `print()` function is one of Python's built-in functions.

## Key Concepts

- Python uses **indentation** instead of curly braces
- Variables don't need type declarations
- Python is **case-sensitive**
- Comments start with `#`

Ready to write some code? Head to the practical exercise!
''',
            'learning_objectives': [
                'Understand what Python is and why it\'s popular',
                'Write your first Python program',
                'Understand basic Python syntax'
            ],
            'key_concepts': [
                'print() function',
                'Comments',
                'Basic syntax rules'
            ]
        },
        {
            'id': 'variables_and_data_types',
            'course_id': 'python_basics',
            'title': 'Variables and Data Types',
            'sequence_number': 2,
            'difficulty_level': 'beginner',
            'estimated_minutes': 45,
            'has_practical': True,
            'has_quiz': True,
            'content': '''# Variables and Data Types

## What are Variables?

Variables are containers for storing data values. In Python, you create a variable by assigning a value to it:

```python
name = "Alice"
age = 25
height = 5.6
is_student = True
```

## Data Types

Python has several built-in data types:

### 1. Strings (str)
Text data enclosed in quotes:
```python
greeting = "Hello"
message = 'Welcome to Python'
```

### 2. Numbers
- **Integers (int)**: Whole numbers
```python
count = 42
year = 2025
```

- **Floats (float)**: Decimal numbers
```python
price = 19.99
temperature = -5.5
```

### 3. Booleans (bool)
True or False values:
```python
is_active = True
has_permission = False
```

### 4. None
Represents absence of value:
```python
result = None
```

## Variable Naming Rules

- Must start with a letter or underscore
- Can contain letters, numbers, and underscores
- Case-sensitive (`age` and `Age` are different)
- Cannot use Python keywords

## Type Conversion

Convert between types:
```python
age = "25"
age_number = int(age)  # Convert string to integer
price = 19.99
price_text = str(price)  # Convert to string
```

Practice these concepts in the exercises!
''',
            'learning_objectives': [
                'Create and use variables',
                'Understand Python data types',
                'Convert between data types'
            ],
            'key_concepts': [
                'Variables',
                'Strings, integers, floats',
                'Type conversion'
            ]
        },
        {
            'id': 'control_flow',
            'course_id': 'python_basics',
            'title': 'Control Flow: If Statements and Loops',
            'sequence_number': 3,
            'difficulty_level': 'beginner',
            'estimated_minutes': 60,
            'has_practical': True,
            'has_quiz': True,
            'content': '''# Control Flow

## If Statements

Make decisions in your code:

```python
age = 18

if age >= 18:
    print("You can vote!")
else:
    print("Too young to vote")
```

### Multiple Conditions

```python
score = 85

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")
```

## Loops

### For Loops
Iterate over sequences:

```python
# Loop through numbers
for i in range(5):
    print(i)  # Prints 0, 1, 2, 3, 4

# Loop through a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)
```

### While Loops
Repeat while condition is true:

```python
count = 0
while count < 5:
    print(count)
    count += 1
```

## Comparison Operators

- `==` equal to
- `!=` not equal to
- `>` greater than
- `<` less than
- `>=` greater than or equal
- `<=` less than or equal

## Logical Operators

Combine conditions:

```python
age = 25
has_license = True

if age >= 18 and has_license:
    print("Can drive")
```

- `and`: Both conditions must be True
- `or`: At least one condition must be True
- `not`: Inverts the condition

Try these out in the practical!
''',
            'learning_objectives': [
                'Use if/elif/else statements',
                'Write for and while loops',
                'Use comparison and logical operators'
            ],
            'key_concepts': [
                'If statements',
                'For loops',
                'While loops',
                'Comparison operators'
            ]
        },
        {
            'id': 'functions',
            'course_id': 'python_basics',
            'title': 'Functions',
            'sequence_number': 4,
            'difficulty_level': 'beginner',
            'estimated_minutes': 45,
            'has_practical': True,
            'has_quiz': True,
            'content': '''# Functions

## What are Functions?

Functions are reusable blocks of code that perform specific tasks.

## Creating Functions

```python
def greet():
    print("Hello!")

# Call the function
greet()  # Output: Hello!
```

## Parameters

Functions can accept input:

```python
def greet(name):
    print(f"Hello, {name}!")

greet("Alice")  # Output: Hello, Alice!
```

## Return Values

Functions can return results:

```python
def add(a, b):
    return a + b

result = add(5, 3)
print(result)  # Output: 8
```

## Default Parameters

Set default values:

```python
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet("Alice")  # Output: Hello, Alice!
greet("Bob", "Hi")  # Output: Hi, Bob!
```

## Multiple Return Values

```python
def get_user_info():
    name = "Alice"
    age = 25
    return name, age

username, user_age = get_user_info()
```

## Docstrings

Document your functions:

```python
def calculate_area(radius):
    """
    Calculate the area of a circle.
    
    Args:
        radius: The radius of the circle
        
    Returns:
        The area of the circle
    """
    return 3.14159 * radius ** 2
```

## Best Practices

- Use descriptive function names
- Keep functions focused on one task
- Add docstrings
- Return values instead of printing

Practice writing functions!
''',
            'learning_objectives': [
                'Define and call functions',
                'Use parameters and return values',
                'Understand function scope'
            ],
            'key_concepts': [
                'Function definition',
                'Parameters',
                'Return values',
                'Docstrings'
            ]
        },
        {
            'id': 'lists_and_dictionaries',
            'course_id': 'python_basics',
            'title': 'Lists and Dictionaries',
            'sequence_number': 5,
            'difficulty_level': 'beginner',
            'estimated_minutes': 50,
            'has_practical': True,
            'has_quiz': True,
            'content': '''# Lists and Dictionaries

## Lists

Lists store multiple items in order:

```python
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", True, 3.14]
```

### Accessing Items

```python
fruits = ["apple", "banana", "cherry"]
print(fruits[0])  # apple
print(fruits[-1])  # cherry (last item)
```

### List Methods

```python
fruits = ["apple", "banana"]

# Add items
fruits.append("cherry")  # Add to end
fruits.insert(0, "mango")  # Insert at position

# Remove items
fruits.remove("banana")  # Remove by value
last = fruits.pop()  # Remove and return last item

# Other operations
fruits.sort()  # Sort alphabetically
fruits.reverse()  # Reverse order
count = len(fruits)  # Get length
```

### List Slicing

```python
numbers = [0, 1, 2, 3, 4, 5]
print(numbers[1:4])  # [1, 2, 3]
print(numbers[:3])   # [0, 1, 2]
print(numbers[3:])   # [3, 4, 5]
```

## Dictionaries

Dictionaries store key-value pairs:

```python
student = {
    "name": "Alice",
    "age": 20,
    "grade": "A"
}

# Access values
print(student["name"])  # Alice
print(student.get("age"))  # 20

# Add/update items
student["email"] = "alice@example.com"
student["age"] = 21

# Remove items
del student["grade"]
removed = student.pop("email")

# Get keys and values
keys = student.keys()
values = student.values()
items = student.items()
```

## List Comprehensions

Create lists efficiently:

```python
# Traditional way
squares = []
for i in range(5):
    squares.append(i ** 2)

# List comprehension
squares = [i ** 2 for i in range(5)]

# With condition
evens = [i for i in range(10) if i % 2 == 0]
```

## Common Patterns

```python
# Check if item exists
if "apple" in fruits:
    print("Found!")

# Loop through dictionary
for key, value in student.items():
    print(f"{key}: {value}")

# Count items
count = len(fruits)
```

Master these data structures!
''',
            'learning_objectives': [
                'Work with lists and dictionaries',
                'Use list methods and slicing',
                'Understand list comprehensions'
            ],
            'key_concepts': [
                'Lists',
                'Dictionaries',
                'List methods',
                'List comprehensions'
            ]
        }
    ]
    
    for lesson in lessons:
        lesson_id = lesson.pop('id')
        db.create_document('lessons', lesson, lesson_id)
        print(f"  ✅ Created lesson: {lesson['title']}")
    
    return len(lessons)


def seed_practicals(db: FirestoreService):
    """Create sample practical exercises."""
    print("\n💻 Creating practicals...")
    
    practicals = [
        {
            'id': 'intro_practical',
            'lesson_id': 'intro_to_python',
            'title': 'Your First Python Program',
            'description': 'Write your first Python program that prints a greeting',
            'difficulty_level': 'beginner',
            'estimated_minutes': 15,
            'instructions': 'Write a program that prints "Hello, Python!" to the console',
            'starter_code': '# Write your code below\n',
            'solution_code': 'print("Hello, Python!")',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': 'Hello, Python!',
                    'description': 'Print the greeting'
                }
            ],
            'hints': [
                'Use the print() function',
                'Remember to use quotes around text',
                'The text should be exactly: Hello, Python!'
            ]
        },
        {
            'id': 'variables_practical',
            'lesson_id': 'variables_and_data_types',
            'title': 'Working with Variables',
            'description': 'Create variables of different types and perform operations',
            'difficulty_level': 'beginner',
            'estimated_minutes': 20,
            'instructions': 'Create variables for name, age, and height, then print them',
            'starter_code': '# Create your variables here\n',
            'solution_code': '''name = "Alice"
age = 25
height = 5.6
print(f"Name: {name}, Age: {age}, Height: {height}")''',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': 'Name: Alice, Age: 25, Height: 5.6',
                    'description': 'Create and display variables'
                }
            ],
            'hints': [
                'Use descriptive variable names',
                'Age should be an integer',
                'Height should be a float',
                'Use f-strings for formatting'
            ]
        }
    ]
    
    for practical in practicals:
        practical_id = practical.pop('id')
        db.create_document('practicals', practical, practical_id)
        print(f"  ✅ Created practical: {practical['title']}")
    
    return len(practicals)


def seed_quizzes(db: FirestoreService):
    """Create sample quizzes."""
    print("\n❓ Creating quizzes...")
    
    quizzes = [
        {
            'id': 'intro_quiz',
            'lesson_id': 'intro_to_python',
            'title': 'Introduction to Python Quiz',
            'passing_score': 70,
            'questions': [
                {
                    'question_id': 'q1',
                    'question_text': 'What is Python?',
                    'question_type': 'multiple_choice',
                    'options': [
                        'A programming language',
                        'A type of snake',
                        'A web browser',
                        'An operating system'
                    ],
                    'correct_answer': 0,
                    'explanation': 'Python is a high-level programming language',
                    'points': 10
                },
                {
                    'question_id': 'q2',
                    'question_text': 'Which function is used to display output in Python?',
                    'question_type': 'multiple_choice',
                    'options': [
                        'echo()',
                        'print()',
                        'display()',
                        'show()'
                    ],
                    'correct_answer': 1,
                    'explanation': 'The print() function displays output',
                    'points': 10
                }
            ]
        },
        {
            'id': 'variables_quiz',
            'lesson_id': 'variables_and_data_types',
            'title': 'Variables and Data Types Quiz',
            'passing_score': 70,
            'questions': [
                {
                    'question_id': 'q1',
                    'question_text': 'Which of these is a valid variable name?',
                    'question_type': 'multiple_choice',
                    'options': [
                        '2names',
                        'my-name',
                        'my_name',
                        'my name'
                    ],
                    'correct_answer': 2,
                    'explanation': 'Variable names can contain underscores but not hyphens or spaces',
                    'points': 10
                },
                {
                    'question_id': 'q2',
                    'question_text': 'What is the data type of: 3.14',
                    'question_type': 'multiple_choice',
                    'options': [
                        'int',
                        'float',
                        'str',
                        'bool'
                    ],
                    'correct_answer': 1,
                    'explanation': 'Numbers with decimals are float type',
                    'points': 10
                }
            ]
        }
    ]
    
    for quiz in quizzes:
        quiz_id = quiz.pop('id')
        db.create_document('quizzes', quiz, quiz_id)
        print(f"  ✅ Created quiz: {quiz['title']}")
    
    return len(quizzes)


def seed_flashcards(db: FirestoreService):
    """Create sample flashcards."""
    print("\n🗂️  Creating flashcards...")
    
    flashcards = [
        {
            'id': 'fc_print',
            'lesson_id': 'intro_to_python',
            'question': 'What function displays output in Python?',
            'answer': 'print() - The print() function displays text or values to the console',
            'category': 'syntax',
            'difficulty': 'beginner'
        },
        {
            'id': 'fc_variable',
            'lesson_id': 'variables_and_data_types',
            'question': 'What is a variable?',
            'answer': 'A variable is a container that stores data values. Created by assigning a value: x = 5',
            'category': 'concepts',
            'difficulty': 'beginner'
        },
        {
            'id': 'fc_string',
            'lesson_id': 'variables_and_data_types',
            'question': 'What is a string in Python?',
            'answer': 'A string (str) is text data enclosed in quotes: "hello" or \'hello\'',
            'category': 'data-types',
            'difficulty': 'beginner'
        },
        {
            'id': 'fc_if',
            'lesson_id': 'control_flow',
            'question': 'What does an if statement do?',
            'answer': 'An if statement executes code only when a condition is True',
            'category': 'control-flow',
            'difficulty': 'beginner'
        },
        {
            'id': 'fc_loop',
            'lesson_id': 'control_flow',
            'question': 'What is a for loop?',
            'answer': 'A for loop iterates over a sequence (like a list or range) and runs code for each item',
            'category': 'control-flow',
            'difficulty': 'beginner'
        }
    ]
    
    for flashcard in flashcards:
        flashcard_id = flashcard.pop('id')
        db.create_document('flashcards', flashcard, flashcard_id)
        print(f"  ✅ Created flashcard: {flashcard['question'][:50]}...")
    
    return len(flashcards)


def seed_advanced_course(db: FirestoreService):
    """Create an advanced Python course focused on OOP, algorithms, and data structures."""
    print("\n📚 Creating advanced course and lessons...")

    course = {
        'id': 'python_advanced',
        'title': 'Advanced Python: OOP, Algorithms & Data Structures',
        'description': 'Deep dive into object-oriented design, core data structures, algorithm design, recursion, and complexity analysis.',
        'difficulty_level': 'intermediate',
        'estimated_hours': 60,
        'total_lessons': 9,
        'created_at': datetime.now(),
        'updated_at': datetime.now()
    }

    course_id = course.pop('id')
    db.create_document('courses', course, course_id)
    print(f"  ✅ Created course: {course['title']}")

    return 1


def seed_advanced_lessons(db: FirestoreService):
    """Seed structured advanced lessons with rubrics and learning objectives."""
    print("\n📖 Creating advanced lessons...")

    lessons = [
        {
            'id': 'oop_introduction',
            'course_id': 'python_advanced',
            'title': 'Object-Oriented Programming: Concepts & Design',
            'sequence_number': 1,
            'difficulty_level': 'intermediate',
            'estimated_minutes': 90,
            'has_practical': True,
            'has_quiz': True,
            'content': '''# OOP Concepts and Design

## Overview
Learn the core OOP principles: encapsulation, abstraction, inheritance, and polymorphism. Focus on designing clean, testable classes and interfaces.

## Learning Activities
- Review class and instance concepts
- Design classes that model real-world objects
- Apply encapsulation and use properties and private members

## Example
```python
class Rectangle:
    def __init__(self, width, height):
        self._width = width
        self._height = height

    @property
    def area(self):
        return self._width * self._height
```
''',
            'learning_objectives': [
                'Explain OOP principles and why they matter',
                'Design classes that model domain entities',
                'Apply encapsulation and document class contracts'
            ],
            'key_concepts': ['classes', 'instances', 'encapsulation', 'abstraction', 'inheritance', 'polymorphism'],
            'prerequisites': ['python_basics'],
            'assessment_rubric': {
                'novice': 'Defines classes but uses global state and exposes internals.',
                'proficient': 'Uses private members, clear methods, and basic unit tests.',
                'advanced': 'Designs reusable, documented classes with SOLID-friendly structure and comprehensive tests.'
            }
        },
        {
            'id': 'classes_objects_patterns',
            'course_id': 'python_advanced',
            'title': 'Classes, Objects & Design Patterns',
            'sequence_number': 2,
            'difficulty_level': 'intermediate',
            'estimated_minutes': 80,
            'has_practical': True,
            'has_quiz': True,
            'content': '''# Classes, Objects & Common Patterns

## Overview
Explore constructor patterns, composition vs inheritance, factory functions, and small, practical design patterns (Factory, Strategy, Singleton in Pythonic style).

## Example
```python
class Logger:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
```
''',
            'learning_objectives': ['Differentiate composition vs inheritance', 'Use small patterns appropriately', 'Write testable class APIs'],
            'key_concepts': ['composition', 'inheritance', 'factory', 'strategy', 'singleton'],
            'prerequisites': ['oop_introduction'],
            'assessment_rubric': {
                'novice': 'Applies inheritance without clear justification.',
                'proficient': 'Chooses composition appropriately and implements patterns correctly.',
                'advanced': 'Extracts interfaces and composes systems that are easy to extend and test.'
            }
        },
        {
            'id': 'recursion_and_dp',
            'course_id': 'python_advanced',
            'title': 'Recursion & Dynamic Programming',
            'sequence_number': 3,
            'difficulty_level': 'intermediate',
            'estimated_minutes': 90,
            'has_practical': True,
            'has_quiz': True,
            'content': '''# Recursion and Dynamic Programming

## Overview
Understand recursion basics, identify recursive structures, and convert naive recursion to memoized and bottom-up dynamic programming.

## Example
```python
# Fibonacci with memoization
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n-1) + fib(n-2)
```
''',
            'learning_objectives': ['Write correct recursive solutions', 'Recognize overlapping subproblems', 'Apply memoization and bottom-up DP'],
            'key_concepts': ['recursion', 'memoization', 'dynamic programming', 'top-down', 'bottom-up'],
            'prerequisites': ['control_flow', 'functions'],
            'assessment_rubric': {
                'novice': 'Produces correct recursive solutions but with exponential time.',
                'proficient': 'Adds memoization to make solutions efficient.',
                'advanced': 'Transforms problems to iterative DP and explains complexity improvements.'
            }
        },
        {
            'id': 'data_structures_core',
            'course_id': 'python_advanced',
            'title': 'Core Data Structures: Arrays, Linked Lists, Stacks & Queues',
            'sequence_number': 4,
            'difficulty_level': 'intermediate',
            'estimated_minutes': 100,
            'has_practical': True,
            'has_quiz': True,
            'content': '''# Core Data Structures

## Overview
Implement and use arrays (lists), singly linked lists, stacks, and queues. Understand time/space tradeoffs and API design.

## Example: Singly Linked List Node
```python
class Node:
    def __init__(self, value, nxt=None):
        self.value = value
        self.next = nxt
```
''',
            'learning_objectives': ['Implement linked lists and list-based stacks/queues', 'Explain complexity implications', 'Design simple APIs for data structures'],
            'key_concepts': ['linked list', 'stack', 'queue', 'push/pop', 'enqueue/dequeue'],
            'prerequisites': ['lists_and_dictionaries'],
            'assessment_rubric': {
                'novice': 'Implements structures that work for small inputs.',
                'proficient': 'Handles edge-cases and documents complexity.',
                'advanced': 'Optimizes memory and provides amortized complexity explanations.'
            }
        },
        {
            'id': 'trees_and_graphs',
            'course_id': 'python_advanced',
            'title': 'Trees & Graphs: Traversals and Representations',
            'sequence_number': 5,
            'difficulty_level': 'intermediate',
            'estimated_minutes': 120,
            'has_practical': True,
            'has_quiz': True,
            'content': '''# Trees and Graphs

## Overview
Study binary trees, tree traversals (inorder, preorder, postorder), graph representations (adjacency list/matrix), and BFS/DFS.

## Example: Binary Tree Traversal (inorder)
```python
def inorder(node):
    if not node:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)
```
''',
            'learning_objectives': ['Implement tree traversals', 'Use BFS/DFS for graphs', 'Choose suitable graph representations'],
            'key_concepts': ['binary tree', 'traversals', 'graph', 'BFS', 'DFS'],
            'prerequisites': ['data_structures_core'],
            'assessment_rubric': {
                'novice': 'Writes traversals that work but lacks iterative alternatives.',
                'proficient': 'Provides iterative and recursive traversals and explains tradeoffs.',
                'advanced': 'Applies traversals within algorithms (shortest path, tree manipulations) and reasons about complexity.'
            }
        },
        {
            'id': 'sorting_searching',
            'course_id': 'python_advanced',
            'title': 'Sorting & Searching Algorithms',
            'sequence_number': 6,
            'difficulty_level': 'intermediate',
            'estimated_minutes': 90,
            'has_practical': True,
            'has_quiz': True,
            'content': '''# Sorting & Searching

## Overview
Implement and compare common sorting algorithms (quick sort, merge sort, insertion sort) and searching (binary search). Analyze average/worst-case complexity.

## Example: Binary Search
```python
def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
```
''',
            'learning_objectives': ['Implement key sorting algorithms', 'Apply binary search correctly', 'Compare algorithmic complexity'],
            'key_concepts': ['quick sort', 'merge sort', 'insertion sort', 'binary search'],
            'prerequisites': ['data_structures_core', 'recursion_and_dp'],
            'assessment_rubric': {
                'novice': 'Implements sorts that work on small arrays.',
                'proficient': 'Chooses appropriate sort and analyzes complexity.',
                'advanced': 'Implements stable/unstable sorts and explains memory/performance tradeoffs.'
            }
        },
        {
            'id': 'complexity_and_optimization',
            'course_id': 'python_advanced',
            'title': 'Complexity, Profiling & Optimization',
            'sequence_number': 7,
            'difficulty_level': 'intermediate',
            'estimated_minutes': 60,
            'has_practical': True,
            'has_quiz': True,
            'content': '''# Complexity and Optimization

## Overview
Learn Big-O notation, time/space tradeoffs, micro-optimizations, and how to profile Python code using `timeit` and `cProfile`.

## Example: timeit
```python
import timeit
print(timeit.timeit('sum(range(1000))', number=1000))
```
''',
            'learning_objectives': ['Analyze algorithms using Big-O', 'Profile Python code', 'Apply targeted optimizations'],
            'key_concepts': ['Big-O', 'profiling', 'timeit', 'cProfile', 'space-time tradeoff'],
            'prerequisites': ['sorting_searching'],
            'assessment_rubric': {
                'novice': 'Estimates complexity for simple loops',
                'proficient': 'Profiles code and identifies hotspots',
                'advanced': 'Applies algorithmic and micro-optimization with measurement-driven changes.'
            }
        },
        {
            'id': 'graph_algorithms',
            'course_id': 'python_advanced',
            'title': 'Graph Algorithms: Shortest Paths & Traversals',
            'sequence_number': 8,
            'difficulty_level': 'advanced',
            'estimated_minutes': 100,
            'has_practical': True,
            'has_quiz': True,
            'content': '''# Graph Algorithms

## Overview
Study Dijkstra's algorithm, Bellman-Ford, and applications of BFS/DFS to shortest path and connectivity problems.

## Example: Dijkstra (outline)
```python
# Use a priority queue (heapq) to implement Dijkstra
import heapq
```
''',
            'learning_objectives': ['Implement Dijkstra and BFS-based solutions', 'Explain when each algorithm applies', 'Reason about correctness and complexity'],
            'key_concepts': ['Dijkstra', 'Bellman-Ford', 'priority queue', 'shortest path'],
            'prerequisites': ['trees_and_graphs', 'sorting_searching'],
            'assessment_rubric': {
                'novice': 'Implements BFS/DFS and simple shortest-path heuristics.',
                'proficient': 'Implements Dijkstra with a heap and proves correctness.',
                'advanced': 'Adapts algorithms for weighted/negative edges and large inputs; profiles performance.'
            }
        },
        {
            'id': 'capstone_project',
            'course_id': 'python_advanced',
            'title': 'Capstone: Build a Mini Project (OOP + DS + Algorithms)',
            'sequence_number': 9,
            'difficulty_level': 'advanced',
            'estimated_minutes': 240,
            'has_practical': True,
            'has_quiz': False,
            'content': '''# Capstone Project

## Overview
Combine OOP, data structures, and algorithms to build a small, testable project (e.g., a task scheduler, simple in-memory DB, or graph explorer).

## Requirements
- Use classes with clear interfaces
- Include unit tests
- Provide README with design decisions and complexity analysis
''',
            'learning_objectives': ['Integrate OOP with data structures', 'Design and document software', 'Measure and optimize performance'],
            'key_concepts': ['system design', 'integration', 'tests', 'documentation'],
            'prerequisites': ['all previous advanced lessons'],
            'assessment_rubric': {
                'novice': 'Produces a working prototype with limited tests.',
                'proficient': 'Delivers a documented solution with tests and complexity notes.',
                'advanced': 'Delivers a polished project with benchmarks, CI tests, and extensible design.'
            }
        }
    ]

    for lesson in lessons:
        lesson_id = lesson.pop('id')
        lesson['created_at'] = datetime.now()
        lesson['updated_at'] = datetime.now()
        db.create_document('lessons', lesson, lesson_id)
        print(f"  ✅ Created lesson: {lesson['title']}")

    return len(lessons)


def seed_advanced_practicals(db: FirestoreService):
    print("\n💻 Creating advanced practicals...")

    practicals = [
        {
            'id': 'practical_linked_list',
            'lesson_id': 'data_structures_core',
            'title': 'Implement a Singly Linked List',
            'description': 'Build a singly linked list with insert, delete, find, and reverse methods.',
            'difficulty_level': 'intermediate',
            'estimated_minutes': 90,
            'instructions': 'Implement Node and LinkedList classes with the required API and unit tests.',
            'starter_code': 'class Node:\n    pass\n\nclass LinkedList:\n    pass\n',
            'solution_code': '''class Node:
    def __init__(self, value, nxt=None):
        self.value = value
        self.next = nxt


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_head(self, value):
        node = Node(value, self.head)
        self.head = node

    def insert_tail(self, value):
        if not self.head:
            self.head = Node(value)
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = Node(value)

    def find(self, value):
        cur = self.head
        while cur:
            if cur.value == value:
                return cur
            cur = cur.next
        return None

    def delete(self, value):
        prev = None
        cur = self.head
        while cur:
            if cur.value == value:
                if prev:
                    prev.next = cur.next
                else:
                    self.head = cur.next
                return True
            prev = cur
            cur = cur.next
        return False

    def to_list(self):
        out = []
        cur = self.head
        while cur:
            out.append(cur.value)
            cur = cur.next
        return out

    def reverse(self):
        prev = None
        cur = self.head
                        'solution_ref': 'linked_list',
''',
            'test_cases': [
                {'input': '', 'expected_output': '', 'description': 'Insert and traverse linked list'},
            ],
            'hints': ['Start with Node, then implement insert at head/tail', 'Write traversal helpers', 'Add unit tests for edge cases']
        },
        {
            'id': 'practical_recursion_dp',
            'lesson_id': 'recursion_and_dp',
            'title': 'Memoize and Optimize Recursive Solutions',
                        'solution_ref': 'recursion_dp',
            'instructions': 'Optimize Fibonacci and coin-change style problems using memoization and tabulation.',
            'starter_code': 'def fib(n):\n    if n < 2:\n        return n\n    return fib(n-1) + fib(n-2)\n',
            'solution_code': '''from functools import lru_cache

@lru_cache(maxsize=None)
def fib_memo(n):
    if n < 2:
        return n
    return fib_memo(n-1) + fib_memo(n-2)

                        'solution_ref': 'bank_account',
    return b


def coin_change_coins(coins, amount):
    dp = [0] + [float('inf')] * amount
    for i in range(1, amount+1):
        for c in coins:
            if c <= i:
                dp[i] = min(dp[i], dp[i-c] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1
''',
            'test_cases': [
                {'input': '', 'expected_output': '', 'description': 'Correctness and performance for n up to 40'},
            ],
            'hints': ['Use functools.lru_cache', 'Measure with timeit', 'Convert to bottom-up DP for large n']
        },
        {
            'id': 'practical_oop_project',
            'lesson_id': 'oop_introduction',
            'title': 'Design a Small Class-Based System',
            'description': 'Design and implement a small domain model using classes and unit tests (e.g., BankAccount with transactions).',
            'difficulty_level': 'intermediate',
            'estimated_minutes': 120,
            'instructions': 'Design API, implement classes, and write tests demonstrating correctness and edge cases.',
            'starter_code': 'class BankAccount:\n    pass\n',
            'solution_code': '''class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError('deposit must be positive')
        self.balance += amount
        self.transactions.append(('deposit', amount))

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError('withdraw must be positive')
        if amount > self.balance:
            raise ValueError('insufficient funds')
        self.balance -= amount
        self.transactions.append(('withdraw', amount))

    def get_balance(self):
        return self.balance

    def get_transactions(self):
        return list(self.transactions)
''',
            'test_cases': [
                {'input': '', 'expected_output': '', 'description': 'Balance updates and transaction history'},
            ],
            'hints': ['Write docstrings', 'Think about error handling for negative balances', 'Add tests for concurrency scenarios (conceptual)']
        }
    ]

    for practical in practicals:
        pid = practical.pop('id')
        practical['created_at'] = datetime.now()
        practical['updated_at'] = datetime.now()
        db.create_document('practicals', practical, pid)
        print(f"  ✅ Created practical: {practical['title']}")

    return len(practicals)


def seed_advanced_quizzes(db: FirestoreService):
    print("\n❓ Creating advanced quizzes...")

    quizzes = [
        {
            'id': 'oop_quiz',
            'lesson_id': 'oop_introduction',
            'title': 'OOP Concepts Quiz',
            'passing_score': 75,
            'questions': [
                {
                    'question_id': 'q1',
                    'question_text': 'Which principle hides internal representation and exposes a public API?',
                    'question_type': 'multiple_choice',
                    'options': ['Inheritance', 'Encapsulation', 'Polymorphism', 'Abstraction'],
                    'correct_answer': 1,
                    'points': 10
                }
            ]
        },
        {
            'id': 'algorithms_quiz',
            'lesson_id': 'sorting_searching',
            'title': 'Algorithms Quiz',
            'passing_score': 70,
            'questions': [
                {
                    'question_id': 'q1',
                    'question_text': 'What is the average-case complexity of quicksort?',
                    'question_type': 'multiple_choice',
                    'options': ['O(n)', 'O(n log n)', 'O(n^2)', 'O(log n)'],
                    'correct_answer': 1,
                    'points': 10
                }
            ]
        }
    ]

    for quiz in quizzes:
        qid = quiz.pop('id')
        quiz['created_at'] = datetime.now()
        quiz['updated_at'] = datetime.now()
        db.create_document('quizzes', quiz, qid)
        print(f"  ✅ Created quiz: {quiz['title']}")

    return len(quizzes)


def seed_advanced_flashcards(db: FirestoreService):
    print("\n🗂️  Creating advanced flashcards...")

    flashcards = [
        {
            'id': 'fc_oop_encapsulation',
            'lesson_id': 'oop_introduction',
            'question': 'What is encapsulation?',
            'answer': 'Encapsulation is the bundling of data with the methods that operate on that data, and restricting direct access to some of the object\'s components.',
            'category': 'oop',
            'difficulty': 'intermediate'
        },
        {
            'id': 'fc_dp_memoization',
            'lesson_id': 'recursion_and_dp',
            'question': 'What is memoization?',
            'answer': 'Memoization is a technique to cache the results of expensive function calls and return the cached result when the same inputs occur again.',
            'category': 'algorithms',
            'difficulty': 'intermediate'
        }
    ]

    for fc in flashcards:
        fid = fc.pop('id')
        fc['created_at'] = datetime.now()
        fc['updated_at'] = datetime.now()
        db.create_document('flashcards', fc, fid)
        print(f"  ✅ Created flashcard: {fc['question'][:50]}...")

    return len(flashcards)


def main():
    """Main function to seed the database."""
    print("=" * 60)
    print("🌱 Python Tutor Database Seeding Script")
    print("=" * 60)
    try:
        # Initialize Firestore
        print("\n🔧 Initializing Firestore connection...")
        db = FirestoreService()
        import os
        credentials_path = os.path.join(os.path.dirname(__file__), Config.FIREBASE_CREDENTIALS_PATH)
        db.initialize(credentials_path)
        print("  ✅ Connected to Firestore")

        # Seed base data
        course_count = seed_courses(db)
        lesson_count = seed_lessons(db)
        practical_count = seed_practicals(db)
        quiz_count = seed_quizzes(db)
        flashcard_count = seed_flashcards(db)

        # Seed advanced course and artifacts
        adv_course_count = seed_advanced_course(db)
        adv_lesson_count = seed_advanced_lessons(db)
        adv_practical_count = seed_advanced_practicals(db)
        adv_quiz_count = seed_advanced_quizzes(db)
        adv_flashcard_count = seed_advanced_flashcards(db)

        # Summary
        print("\n" + "=" * 60)
        print("✅ Database seeding completed successfully!")
        print("=" * 60)
        print(f"\n📊 Summary:")
        print(f"  • {course_count} courses created")
        print(f"  • {lesson_count} lessons created")
        print(f"  • {practical_count} practicals created")
        print(f"  • {quiz_count} quizzes created")
        print(f"  • {flashcard_count} flashcards created")
        print("")
        print("Advanced course & artifacts:")
        print(f"  • {adv_course_count} advanced courses created")
        print(f"  • {adv_lesson_count} advanced lessons created")
        print(f"  • {adv_practical_count} advanced practicals created")
        print(f"  • {adv_quiz_count} advanced quizzes created")
        print(f"  • {adv_flashcard_count} advanced flashcards created")
        print(f"\n🎉 Your Python Tutor app is ready to use!")
        print("=" * 60)

    except Exception as e:
        print(f"\n❌ Error seeding database: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
