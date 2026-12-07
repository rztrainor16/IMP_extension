import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from parser import *
from ast import*


### Arithmetic Test 

test_aexp1 = """
x := 10 + 5 - 3
"""

tokens = lexer(test_aexp1)
parser = Parser(tokens)
ast = parser.parse_program()

print("AEXP 1 - Addition and subtraction")
print(ast)

# TEST 2: Division

test_aexp2 = """
x := 20 / 4
"""

tokens = lexer(test_aexp2)
parser = Parser(tokens)
ast = parser.parse_program()

print("AEXP 2 Division")
print(ast)

# Precedence test

test_aexp_p1 = """
x := 2 + 3 * 4
"""

tokens = lexer(test_aexp_p1)
parser = Parser(tokens)
ast = parser.parse_program()

print("AEXP Prec 1:")
print(ast)

test_aexp_p2 = """
x := (a + 5) * 2
"""

tokens = lexer(test_aexp_p2)
parser = Parser(tokens)
ast = parser.parse_program()

print("AEXP Prec 2: ")
print(ast)

### Boolean test

# OR

test_bexp1 = """
x := a <= 10 && b == 5
"""

tokens = lexer(test_bexp1)
parser = Parser(tokens)
ast = parser.parse_program()

print("BEXP 1 - Comparisons and AND")
print(ast)

# AND 

test_bexp2 = """
x := !(a <= 10) || b == 5
"""

tokens = lexer(test_bexp2)
parser = Parser(tokens)
ast = parser.parse_program()

print("BEXP 2 - OR and NOT")
print(ast)

### com test

# if and else 

test_com1 = """
if x <= 10 then
    x := x + 1
else
    x := x - 1
"""

tokens = lexer(test_com1)
parser = Parser(tokens)
ast = parser.parse_program()

print("COM 1 - IF ELSE")
print(ast)

# While 

test_com2 = """
while x <= 5 do {
    x := x + 1;
    y := y * 2
}
"""

tokens = lexer(test_com2)
parser = Parser(tokens)
ast = parser.parse_program()

print("COM 2 - WHILE")
print(ast)


### OO

# Class defintiions

test_class1 = """
class Player {
    health
    power
}
"""

tokens = lexer(test_class1)
parser = Parser(tokens)
ast = parser.parse_program()

print("OOP 1 - Class definition")
print(ast)

#determine whether constructor works adn methods 

test_class2 = """
class Player {
    health
    power


}
"""

tokens = lexer(test_class2)
parser = Parser(tokens)
ast = parser.parse_program()

print("OOP 2 - Constructor")
print(ast)

#  object instantiation

test_class4 = """
newObj player1 := Player
"""

tokens = lexer(test_class4)
parser = Parser(tokens)
ast = parser.parse_program()

print("OOP 4 - Object creation")
print(ast)

# Assign an attribute

test_class5 = """
player1.health := 100
"""

tokens = lexer(test_class5)
parser = Parser(tokens)
ast = parser.parse_program()

print("OOP 5 - Attribute assignment")
print(ast)

# Access an attribute 

test_class6 = """
x := player1.health + 10
"""

tokens = lexer(test_class6)
parser = Parser(tokens)
ast = parser.parse_program()

print("OOP 6 - Attribute access")
print(ast)

# this. test

test_class7 = """
x := this.health + 10
"""

tokens = lexer(test_class7)
parser = Parser(tokens)
ast = parser.parse_program()

print("OOP 7 - This attribute access")
print(ast)

# this.assignment

test_class8 = """
class Player {
    health

    method damage {
        this.health := this.health - 10
    }
}
"""

tokens = lexer(test_class8)
parser = Parser(tokens)
ast = parser.parse_program()

print("OOP 8 - This attribute assignment")
print(ast)

# INHERITAANCE 

test_class9 = """
class Animal {
    age
}

class Dog inherits Animal {
    breed
}
"""

tokens = lexer(test_class9)
parser = Parser(tokens)
ast = parser.parse_program()

print("OOP 9 - Inheritance")
print(ast)


# TEST EVERYTHING

test_class10 = """
class Player {

    health
    power
    level


    method heal {
        this.health := this.health + 10
    }

    method levelUp {
        this.level := this.level + 1
    }
}

newObj player1 := Player

player1.health := 80
"""

tokens = lexer(test_class10)
parser = Parser(tokens)
ast = parser.parse_program()

print("OOP 10 - Complete class")
print(ast)



# test_class = """
# class Player {
#     health 
#     power

#     method decreasePower(){
#         power := power-1
#     }
#     method increasepower(){
#         power := power+10
#     }
# }

# newObj player1 := Player

# // newObj player1 := Player
# """

# tokens = lexer(test_class)
# parser = Parser(tokens)

# ast = parser.parse_program()

# print(ast)
        
        

# def parse_while(self):
#     self.expect("WHILE")
#     condition = self.parse_bexp()

#     return CWhile()

    # test_program = """
    # x := true;
    # y := false;
    # z := true && false;
    # a := true || false;
    # b := !true;
    # c := 5 == 5;
    # d := 5 <= 10;
    # e := true || false && true;
    # """

    # tokens = lexer(test_program)

    # parser = Parser(tokens)

    # ast = parser.parse_program()

    # for statement in ast:
    #     print(statement)


# source = """
# if 5 <= 10 then
#     x := 100
# else
#     x := 200
# """

# tokens = lexer(source)

# for token in tokens:
#     print(token)
# parser = Parser(tokens)
# ast = parser.parse_program()

# state = initial_state()
# final_state = eval_com(ast[0], state)

# assert lookup(final_state, Loc("x")) == 100

# print("TEST IF TRUE PASSED")



# test_program = """
# x := 0
# while x <= 5 do
#     x := x + 1
# """

# # 1. Lexical analysis
# tokens = lexer(test_program)

# # 2. Parsing
# parser = Parser(tokens)
# ast = parser.parse_program()

# print("WHILE LOOP AST:")
# print(ast)

# # 3. Execute program
# state = initial_state()

# for command in ast:
#     state = eval_com(command, state)

# # 4. Check result
# assert lookup(state, Loc("x")) == 6

# print("WHILE TEST PASSED")
# print("Final value of x:", lookup(state, Loc("x")))


# source_code = """
# x := 10
# {
#     x := x + 5;
#     x := x * 2;
# }
# """

# tokens = lexer(source_code)
# for token in tokens:
#     print(token)
# parser = Parser(tokens)
# ast = parser.parse_program()

# state = initial_state()

# for command in ast:
#     state = eval_com(command, state)

# assert lookup(state, Loc("x")) == 30

# print("BLOCK TEST PASSED")

