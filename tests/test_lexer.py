import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from lexer import *

### Testing tokenisation ###

# Testing arithmetic

test_arithmetic = """ 
x := 10
y := x + 5
"""

tokens = lexer(test_arithmetic)

for token in tokens:
    print(token)

### Test Com 

test5 = """
if x <= 10 then
    x := 100
else
    x := 200
"""

tokens = lexer(test5)

print("TEST 5 - IF and ELSE")
for token in tokens:
    print(token)

# Comments 

test11 = """
// This is a comment
x := 10 // Another comment
y := 20
"""

tokens = lexer(test11)

print("TEST 11 - Comments")
for token in tokens:
    print(token)


# Testing Object Oriented tokenisation

test_oo = """
class Student {
    age = 0;
    mark = 0;

    study {
        this.mark := this.mark + 10;
    }
}

student1 := new Student;
student1.age := 21;
student1.study();
"""

tokens = lexer(test_oo)

for token in tokens:
    print(token)


# method

test8 = """
class Player {
    health

    method heal {
        this.health := this.health + 10
    }
}
"""

tokens = lexer(test8)

print("TEST 8  methods")
for token in tokens:
    print(token)

# test obj creations 

test_obj_create = """
newObj player1 := Player
"""

tokens = lexer(test_obj_create)

print("TEST 9 - Object creation")
for token in tokens:
    print(token)


# TEst inheritance
test10 = """
class Dog inherits Animal {
    breed
}
"""

tokens = lexer(test10)

print("TEST 10 - Inheritance")
for token in tokens:
    print(token)

test13 = "x := 10 @ 5"

try:
    tokens = lexer(test13)
    print("TEST 13 FAILED - Invalid character accepted")

except SyntaxError:
    print("TEST 13 PASSED - Invalid character rejected")