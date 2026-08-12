from django.core.management.base import BaseCommand
from courses.models import Course
from learning.models import Topic


class Command(BaseCommand):

    help = "Create Python learning topics"

    def handle(self, *args, **kwargs):

        course = Course.objects.filter(
            title__iexact="python programming"
        ).first()

        if not course:
            self.stdout.write(
                self.style.ERROR(
                    "Python Programming course not found."
                )
            )
            return

        topics = [
            {
                "title": "Introduction to Python",
                "description": "Learn Python basics and features.",
                "content": """
DEFINITION

Python is a high-level, interpreted programming language.

KEY POINTS

• Easy to learn
• Simple syntax
• Open source
• Platform independent
• Used in AI, web development and automation

EXAMPLE

print("Hello, World!")
"""
            },

            {
                "title": "Variables and Data Types",
                "description": "Learn variables and common Python data types.",
                "content": """
DEFINITION

A variable is a name used to store a value.

DATA TYPES

• int - Whole numbers
• float - Decimal numbers
• str - Text
• bool - True or False

EXAMPLE

name = "Student"
age = 18
marks = 85.5
passed = True

print(name)
print(age)
"""
            },

            {
                "title": "Operators",
                "description": "Learn different operators used in Python.",
                "content": """
DEFINITION

Operators are symbols used to perform operations.

ARITHMETIC OPERATORS

+  Addition
-  Subtraction
*  Multiplication
/  Division
%  Modulus

EXAMPLE

a = 10
b = 5

print(a + b)
print(a * b)
print(a - b)

COMPARISON OPERATORS

>
<
>=
<=
==
!=
"""
            },

            {
                "title": "Conditional Statements",
                "description": "Learn if, elif and else statements.",
                "content": """
DEFINITION

Conditional statements are used to make decisions in a program.

TYPES

• if
• elif
• else

EXAMPLE

marks = 75

if marks >= 40:
    print("Pass")
else:
    print("Fail")

Conditional statements execute code according to a condition.
"""
            },

            {
                "title": "Loops",
                "description": "Learn how to repeat statements using loops.",
                "content": """
DEFINITION

A loop is used to execute a block of code repeatedly.

FOR LOOP

for i in range(1, 6):
    print(i)

WHILE LOOP

i = 1

while i <= 5:
    print(i)
    i += 1

KEY POINTS

• for loop iterates over a sequence
• while loop runs while a condition is True
• break stops a loop
• continue skips an iteration
"""
            },

            {
                "title": "Lists and Tuples",
                "description": "Learn lists and tuples in Python.",
                "content": """
DEFINITION

A list is an ordered and changeable collection.

EXAMPLE

fruits = ["Apple", "Banana", "Mango"]

fruits.append("Orange")

A tuple is an ordered collection that cannot normally be changed.

EXAMPLE

numbers = (10, 20, 30)

LIST

• Uses [ ]
• Mutable

TUPLE

• Uses ( )
• Immutable
"""
            },

            {
                "title": "Dictionary and Set",
                "description": "Learn dictionaries and sets.",
                "content": """
DEFINITION

A dictionary stores data using key-value pairs.

EXAMPLE

student = {
    "name": "Student",
    "age": 18,
    "course": "Python"
}

print(student["name"])

A set stores unique values.

EXAMPLE

numbers = {10, 20, 30, 20}

Duplicate values are removed automatically.
"""
            },

            {
                "title": "Functions",
                "description": "Learn how to create reusable functions.",
                "content": """
DEFINITION

A function is a reusable block of code designed to perform a task.

EXAMPLE

def greet():
    print("Welcome to Python")

greet()

FUNCTION WITH PARAMETERS

def add(a, b):
    return a + b

result = add(10, 20)

print(result)

KEY POINTS

• def creates a function
• Parameters accept values
• return sends a result
• Functions reduce repeated code
"""
            },

            {
                "title": "Modules and Packages",
                "description": "Learn how to organize Python programs.",
                "content": """
DEFINITION

A module is a Python file containing reusable code.

EXAMPLE

import math

print(math.sqrt(25))

A package is a collection of related Python modules.

KEY POINTS

• Modules improve code reuse
• import is used to use modules
• Packages organize large projects
"""
            },

            {
                "title": "Exception Handling",
                "description": "Learn how to handle runtime errors.",
                "content": """
DEFINITION

Exception handling is used to handle errors during program execution.

KEYWORDS

• try
• except
• finally

EXAMPLE

try:
    number = int(input("Enter number: "))
    print(10 / number)

except ZeroDivisionError:
    print("Cannot divide by zero")

finally:
    print("Program completed")

Exception handling makes programs more reliable.
"""
            }
        ]

        for index, data in enumerate(topics, start=1):

            Topic.objects.update_or_create(
                course=course,
                title=data["title"],
                defaults={
                    "description": data["description"],
                    "content": data["content"],
                    "order": index
                }
            )

        self.stdout.write(
            self.style.SUCCESS(
                "10 Python topics created successfully!"
            )
        )

        
                