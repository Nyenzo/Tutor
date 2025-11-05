"""
Seed Data Script for Python Tutor

This script populates Firestore with sample course data including:
- Courses
- Lessons
- Practicals
- Quizzes
- Flashcards

Run this script once to populate your database with initial content.

Usage:
    python seed_data.py
"""

import os
import sys
from datetime import datetime
from services.firestore_service import FirestoreService

# Initialize Firestore
db = FirestoreService()

def seed_courses():
    """Create sample courses."""
    courses = [
        {
            'id': 'python_basics',
            'title': 'Learn Python Fundamentals',
            'description': 'Master the fundamentals of Python programming from variables to functions',
            'difficulty_level': 'beginner',
            'estimated_hours': 20,
            'total_lessons': 5,
            'created_at': datetime.now(),
            'updated_at': datetime.now()
        }
    ]
    
    for course in courses:
        course_id = course.pop('id')
        db.set_document('courses', course_id, course)
        print(f"✓ Created course: {course['title']}")

def seed_lessons():
    """Create sample lessons."""
    lessons = [
        {
            'id': 'intro_to_python',
            'course_id': 'python_basics',
            'title': 'Introduction to Python',
            'sequence_number': 1,
            'difficulty_level': 'beginner',
            'estimated_minutes': 30,
            'content': """# Introduction to Python

Python is a high-level, interpreted programming language known for its simplicity and readability.

## Why Learn Python?

- **Easy to Learn**: Python's syntax is clear and intuitive
- **Versatile**: Used in web development, data science, AI, automation, and more
- **Large Community**: Extensive libraries and frameworks
- **High Demand**: Top programming language for jobs

## Your First Python Program

```python
print("Hello, World!")
```

This simple program displays text on the screen. The `print()` function is one of the most commonly used functions in Python.

## Key Concepts

- Variables and data types
- Basic operators
- Input and output
- Comments in code

Let's start your Python journey!""",
            'learning_objectives': [
                'Understand what Python is and why it\'s popular',
                'Write your first Python program',
                'Understand basic Python syntax'
            ],
            'has_practical': True,
            'has_quiz': True,
            'created_at': datetime.now()
        },
        {
            'id': 'variables_datatypes',
            'course_id': 'python_basics',
            'title': 'Variables and Data Types',
            'sequence_number': 2,
            'difficulty_level': 'beginner',
            'estimated_minutes': 45,
            'content': """# Variables and Data Types

Variables are containers for storing data values. In Python, you don't need to declare variable types explicitly.

## Creating Variables

```python
name = "Alice"
age = 25
height = 5.6
is_student = True
```

## Data Types

### 1. Numbers
- **Integer (int)**: Whole numbers like 5, -3, 1000
- **Float**: Decimal numbers like 3.14, -0.5

```python
score = 100      # int
temperature = 98.6  # float
```

### 2. Strings (str)
Text enclosed in quotes:

```python
greeting = "Hello"
message = 'Welcome to Python!'
```

### 3. Booleans (bool)
True or False values:

```python
is_active = True
is_completed = False
```

### 4. Lists
Ordered collections:

```python
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
```

## Type Checking

Use the `type()` function to check a variable's type:

```python
x = 10
print(type(x))  # <class 'int'>
```""",
            'learning_objectives': [
                'Create and use variables',
                'Understand different data types',
                'Convert between data types'
            ],
            'has_practical': True,
            'has_quiz': True,
            'created_at': datetime.now()
        },
        {
            'id': 'operators_expressions',
            'course_id': 'python_basics',
            'title': 'Operators and Expressions',
            'sequence_number': 3,
            'difficulty_level': 'beginner',
            'estimated_minutes': 40,
            'content': """# Operators and Expressions

Operators are special symbols that perform operations on variables and values.

## Arithmetic Operators

```python
a = 10
b = 3

print(a + b)  # Addition: 13
print(a - b)  # Subtraction: 7
print(a * b)  # Multiplication: 30
print(a / b)  # Division: 3.333...
print(a // b) # Floor division: 3
print(a % b)  # Modulus (remainder): 1
print(a ** b) # Exponentiation: 1000
```

## Comparison Operators

```python
x = 5
y = 10

print(x == y)  # Equal to: False
print(x != y)  # Not equal to: True
print(x < y)   # Less than: True
print(x > y)   # Greater than: False
print(x <= y)  # Less than or equal: True
print(x >= y)  # Greater than or equal: False
```

## Logical Operators

```python
a = True
b = False

print(a and b)  # Both must be True: False
print(a or b)   # At least one True: True
print(not a)    # Opposite: False
```

## String Operators

```python
first = "Hello"
last = "World"

print(first + " " + last)  # Concatenation: "Hello World"
print(first * 3)           # Repetition: "HelloHelloHello"
```""",
            'learning_objectives': [
                'Use arithmetic operators for calculations',
                'Compare values with comparison operators',
                'Combine conditions with logical operators'
            ],
            'has_practical': True,
            'has_quiz': True,
            'created_at': datetime.now()
        },
        {
            'id': 'control_flow',
            'course_id': 'python_basics',
            'title': 'Control Flow (If/Else)',
            'sequence_number': 4,
            'difficulty_level': 'beginner',
            'estimated_minutes': 50,
            'content': """# Control Flow - If/Else Statements

Control flow allows your program to make decisions based on conditions.

## Basic If Statement

```python
age = 18

if age >= 18:
    print("You are an adult")
```

## If-Else Statement

```python
temperature = 30

if temperature > 25:
    print("It's hot outside")
else:
    print("It's cool outside")
```

## If-Elif-Else Chain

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

## Nested If Statements

```python
age = 20
has_license = True

if age >= 18:
    if has_license:
        print("You can drive")
    else:
        print("You need a license")
else:
    print("You're too young to drive")
```

## Ternary Operator (One-line If-Else)

```python
age = 20
status = "adult" if age >= 18 else "minor"
print(status)  # adult
```""",
            'learning_objectives': [
                'Use if statements to make decisions',
                'Create complex conditions with elif',
                'Nest conditions for advanced logic'
            ],
            'has_practical': True,
            'has_quiz': True,
            'created_at': datetime.now()
        },
        {
            'id': 'loops',
            'course_id': 'python_basics',
            'title': 'Loops (For and While)',
            'sequence_number': 5,
            'difficulty_level': 'beginner',
            'estimated_minutes': 55,
            'content': """# Loops in Python

Loops allow you to repeat code multiple times.

## For Loops

### Iterating Over a Range

```python
for i in range(5):
    print(i)  # Prints 0, 1, 2, 3, 4
```

### Iterating Over a List

```python
fruits = ["apple", "banana", "orange"]

for fruit in fruits:
    print(fruit)
```

### With Index

```python
colors = ["red", "green", "blue"]

for i, color in enumerate(colors):
    print(f"{i}: {color}")
```

## While Loops

Repeat while a condition is True:

```python
count = 0

while count < 5:
    print(count)
    count += 1  # Don't forget to increment!
```

## Loop Control

### Break - Exit the loop

```python
for num in range(10):
    if num == 5:
        break
    print(num)  # Prints 0-4
```

### Continue - Skip current iteration

```python
for num in range(5):
    if num == 2:
        continue
    print(num)  # Prints 0, 1, 3, 4 (skips 2)
```

### Else Clause

```python
for i in range(3):
    print(i)
else:
    print("Loop completed!")
```

## Nested Loops

```python
for i in range(3):
    for j in range(2):
        print(f"i={i}, j={j}")
```""",
            'learning_objectives': [
                'Use for loops to iterate over sequences',
                'Create while loops with conditions',
                'Control loop execution with break and continue'
            ],
            'has_practical': True,
            'has_quiz': True,
            'created_at': datetime.now()
        }
    ]
    
    for lesson in lessons:
        lesson_id = lesson.pop('id')
        db.set_document('lessons', lesson_id, lesson)
        print(f"✓ Created lesson: {lesson['title']}")

def seed_practicals():
    """Create sample practicals."""
    practicals = [
        {
            'id': 'hello_world_practical',
            'lesson_id': 'intro_to_python',
            'title': 'Your First Python Program',
            'description': 'Write a program that prints a greeting message',
            'instructions': 'Use the print() function to display "Hello, Python!" on the screen.',
            'starter_code': '# Write your code here\n',
            'solution_code': 'print("Hello, Python!")',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': 'Hello, Python!',
                    'description': 'Print the greeting message'
                }
            ],
            'hints': [
                'Use the print() function',
                'Put text in quotes: "text"'
            ],
            'difficulty_level': 'beginner',
            'estimated_minutes': 10,
            'created_at': datetime.now()
        },
        {
            'id': 'variables_practical',
            'lesson_id': 'variables_datatypes',
            'title': 'Working with Variables',
            'description': 'Create variables and perform basic operations',
            'instructions': 'Create two variables: name (string) with your name, and age (integer) with your age. Print them using an f-string.',
            'starter_code': '# Create your variables here\nname = \nage = \n\n# Print them\n',
            'solution_code': 'name = "Alice"\nage = 25\n\nprint(f"My name is {name} and I am {age} years old")',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': 'My name is Alice and I am 25 years old',
                    'description': 'Print name and age using f-string'
                }
            ],
            'hints': [
                'Use quotes for strings',
                'Use f"text {variable}" for f-strings',
                'No quotes needed for numbers'
            ],
            'difficulty_level': 'beginner',
            'estimated_minutes': 15,
            'created_at': datetime.now()
        }
    ]
    
    for practical in practicals:
        practical_id = practical.pop('id')
        db.set_document('practicals', practical_id, practical)
        print(f"✓ Created practical: {practical['title']}")

def seed_quizzes():
    """Create sample quizzes."""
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
                        'display()',
                        'print()',
                        'show()',
                        'output()'
                    ],
                    'correct_answer': 1,
                    'explanation': 'The print() function displays output to the console',
                    'points': 10
                }
            ],
            'created_at': datetime.now()
        }
    ]
    
    for quiz in quizzes:
        quiz_id = quiz.pop('id')
        db.set_document('quizzes', quiz_id, quiz)
        print(f"✓ Created quiz: {quiz['title']}")

def seed_flashcards():
    """Create sample flashcards."""
    flashcards = [
        {
            'id': 'fc_python_01',
            'lesson_id': 'intro_to_python',
            'question': 'What does print() do in Python?',
            'answer': 'The print() function displays text or values to the console/screen',
            'category': 'syntax',
            'difficulty': 'beginner',
            'created_at': datetime.now()
        },
        {
            'id': 'fc_variables_01',
            'lesson_id': 'variables_datatypes',
            'question': 'What is a variable in Python?',
            'answer': 'A variable is a container that stores a data value. In Python, you create variables by assigning a value: x = 10',
            'category': 'concepts',
            'difficulty': 'beginner',
            'created_at': datetime.now()
        },
        {
            'id': 'fc_datatypes_01',
            'lesson_id': 'variables_datatypes',
            'question': 'What are the basic data types in Python?',
            'answer': 'Integer (int), Float (float), String (str), Boolean (bool), List, Dictionary, Tuple',
            'category': 'concepts',
            'difficulty': 'beginner',
            'created_at': datetime.now()
        }
    ]
    
    for flashcard in flashcards:
        flashcard_id = flashcard.pop('id')
        db.set_document('flashcards', flashcard_id, flashcard)
        print(f"✓ Created flashcard: {flashcard['question'][:50]}...")

def seed_artifacts():
    """Create the artifacts structure."""
    artifact_data = {
        'initialized': True,
        'created_at': datetime.now()
    }
    
    db.set_document('artifacts', 'python_tutor_app', artifact_data)
    print(f"✓ Created artifacts structure")

def main():
    """Run all seed functions."""
    print("\n🌱 Seeding Firestore Database...\n")
    
    try:
        seed_courses()
        print()
        seed_lessons()
        print()
        seed_practicals()
        print()
        seed_quizzes()
        print()
        seed_flashcards()
        print()
        seed_artifacts()
        
        print("\n✅ Database seeded successfully!")
        print("\nRefresh your application to see the new content.\n")
        
    except Exception as e:
        print(f"\n❌ Error seeding database: {str(e)}")
        sys.exit(1)

if __name__ == '__main__':
    main()
