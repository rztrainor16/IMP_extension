import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from interpreter import *

# # TEST 1: Arithmeitc test 

# state = initial_state()

# expression = APlus(
#     ANum(10),
#     AMult(ANum(5), ANum(2))
# )

# result = eval_aexp(state, expression)

# assert result == 20
# print("TEST 1 PASSED: Arithmetic expressions")


# # =====================================================
# # TEST 2: BOOLEAN EXPRESSIONS
# # =====================================================

# expression = BLeq(ANum(5), ANum(10))

# result = eval_bexp(state, expression)

# assert result == True
# print("TEST 2 PASSED: Boolean expressions")


# # =====================================================
# # TEST 3: VARIABLE ASSIGNMENT
# # =====================================================

# state = initial_state()

# x = Loc(1)

# command = CAssign(x, ANum(25))

# state = eval_com(command, state)

# assert lookup(state, x) == 25
# print("TEST 3 PASSED: Variable assignment")


# # =====================================================
# # TEST 4: SEQUENTIAL COMMANDS
# # =====================================================

# x=Loc(1)
# y = Loc(2)

# command = CSeq(
#     CAssign(x, ANum(10)),
#     CAssign(y, APlus(ALoc(x), ANum(5)))
# )

# state = eval_com(command, state)

# assert lookup(state, x) == 10
# assert lookup(state, y) == 15

# print("TEST 4 PASSED: Sequential commands")


# # =====================================================
# # TEST 5: WHILE LOOP
# # =====================================================

# counter = Loc(3)

# command = CSeq(
#     CAssign(counter, ANum(0)),
#     CWhile(
#         BLeq(ALoc(counter), ANum(4)),
#         CAssign(
#             counter,
#             APlus(ALoc(counter), ANum(1))
#         )
#     )
# )

# state = eval_com(command, state)

# assert lookup(state, counter) == 5

# print("TEST 5 PASSED: While loops")



# # =====================================================
# # TEST 6: CLASS DEFINITION
# # =====================================================

# state = initial_state()

# student_class = ClassDef(
#     name="Student",
#     attributes={
#         "age": 0,
#         "mark": 0
#     },
#     methods={}
# )

# eval_com(student_class, state)

# assert "Student" in state.classes

# print("TEST 6 PASSED: Class definition")


# # =====================================================
# # TEST 7: OBJECT CREATION
# # =====================================================

# eval_com(
#     NewObject("student1", "Student"),
#     state
# )

# assert "student1" in state.objects
# assert state.objects["student1"].class_name == "Student"

# print("TEST 7 PASSED: Object creation")


# # =====================================================
# # TEST 8: ATTRIBUTE ASSIGNMENT
# # =====================================================

# eval_com(
#     AttributeAssign("student1", "age", ANum(21)),
#     state
# )

# assert state.objects["student1"].attributes["age"] == 21

# print("TEST 8 PASSED: Attribute assignment")


# # =====================================================
# # TEST 9: ATTRIBUTE ACCESS
# # =====================================================

# result = eval_aexp(
#     state,
#     AttributeAccess("student1", "age")
# )

# assert result == 21

# print("TEST 9 PASSED: Attribute access")


# # =====================================================
# # TEST 10: OBJECT INDEPENDENCE
# # =====================================================

# eval_com(
#     NewObject("student2", "Student"),
#     state
# )

# eval_com(
#     AttributeAssign("student2", "age", ANum(19)),
#     state
# )

# assert state.objects["student1"].attributes["age"] == 21
# assert state.objects["student2"].attributes["age"] == 19

# print("TEST 10 PASSED: Independent objects")


# # =====================================================
# # TEST 11: MULTIPLE ATTRIBUTES
# # =====================================================

# eval_com(
#     AttributeAssign("student1", "mark", ANum(85)),
#     state
# )

# assert state.objects["student1"].attributes["mark"] == 85

# print("TEST 11 PASSED: Multiple attributes")


# # =====================================================
# # TEST 12: METHOD CALL
# # =====================================================

# # Create a new class with a method

# student_class = ClassDef(
#     name="StudentWithMethods",
#     attributes={
#         "mark": 0
#     },
#     methods={
#         "study": AttributeAssign(
#             "student3",
#             "mark",
#             APlus(
#                 AttributeAccess("student3", "mark"),
#                 ANum(10)
#             )
#         )
#     }
# )

# eval_com(student_class, state)

# eval_com(
#     NewObject("student3", "StudentWithMethods"),
#     state
# )

# eval_com(
#     MethodCall("student3", "study"),
#     state
# )

# assert state.objects["student3"].attributes["mark"] == 10

# print("TEST 12 PASSED: Method calls")


# # =====================================================
# # TEST 13: METHOD CALLED MULTIPLE TIMES
# # =====================================================

# eval_com(
#     MethodCall("student3", "study"),
#     state
# )

# eval_com(
#     MethodCall("student3", "study"),
#     state
# )

# assert state.objects["student3"].attributes["mark"] == 30

# print("TEST 13 PASSED: Repeated method calls")


# print("\nALL TESTS COMPLETED!")

# # =====================================================
# # TEST 6: CLASS DEFINITION
# # =====================================================

# state = initial_state()

# student_class = ClassDef(
#     name="Student",
#     attributes={
#         "age": 0,
#         "mark": 0
#     },
#     methods={}
# )

# eval_com(student_class, state)

# assert "Student" in state.classes

# print("TEST 6 PASSED: Class definition")


# # =====================================================
# # TEST 7: OBJECT CREATION
# # =====================================================

# eval_com(
#     NewObject("student1", "Student"),
#     state
# )

# assert "student1" in state.objects
# assert state.objects["student1"].class_name == "Student"

# print("TEST 7 PASSED: Object creation")


# # =====================================================
# # TEST 8: ATTRIBUTE ASSIGNMENT
# # =====================================================

# eval_com(
#     AttributeAssign("student1", "age", ANum(21)),
#     state
# )

# assert state.objects["student1"].attributes["age"] == 21

# print("TEST 8 PASSED: Attribute assignment")


# # =====================================================
# # TEST 9: ATTRIBUTE ACCESS
# # =====================================================

# result = eval_aexp(
#     state,
#     AttributeAccess("student1", "age")
# )

# assert result == 21

# print("TEST 9 PASSED: Attribute access")


# # =====================================================
# # TEST 10: OBJECT INDEPENDENCE
# # =====================================================

# eval_com(
#     NewObject("student2", "Student"),
#     state
# )

# eval_com(
#     AttributeAssign("student2", "age", ANum(19)),
#     state
# )

# assert state.objects["student1"].attributes["age"] == 21
# assert state.objects["student2"].attributes["age"] == 19

# print("TEST 10 PASSED: Independent objects")


# # =====================================================
# # TEST 11: MULTIPLE ATTRIBUTES
# # =====================================================

# eval_com(
#     AttributeAssign("student1", "mark", ANum(85)),
#     state
# )

# assert state.objects["student1"].attributes["mark"] == 85

# print("TEST 11 PASSED: Multiple attributes")


# # =====================================================
# # TEST 12: METHOD CALL
# # =====================================================

# # Create a new class with a method

# student_class = ClassDef(
#     name="StudentWithMethods",
#     attributes={
#         "mark": 0
#     },
#     methods={
#         "study": AttributeAssign(
#             "student3",
#             "mark",
#             APlus(
#                 AttributeAccess("student3", "mark"),
#                 ANum(10)
#             )
#         )
#     }
# )

# eval_com(student_class, state)

# eval_com(
#     NewObject("student3", "StudentWithMethods"),
#     state
# )

# eval_com(
#     MethodCall("student3", "study"),
#     state
# )

# assert state.objects["student3"].attributes["mark"] == 10

# print("TEST 12 PASSED: Method calls")


# # =====================================================
# # TEST 13: METHOD CALLED MULTIPLE TIMES
# # =====================================================

# eval_com(
#     MethodCall("student3", "study"),
#     state
# )

# eval_com(
#     MethodCall("student3", "study"),
#     state
# )

# assert state.objects["student3"].attributes["mark"] == 30

# print("TEST 13 PASSED: Repeated method calls")


# print("\nALL TESTS COMPLETED!")



# # =====================================================
# # TEST 14: NON-EXISTENT CLASS
# # =====================================================

# try:
#     eval_com(
#         NewObject("teacher1", "Teacher"),
#         state
#     )
#     assert False, "Should have raised ValueError"

# except ValueError:
#     print("TEST 14 PASSED: Rejects non-existent class")


# # =====================================================
# # TEST 15: NON-EXISTENT OBJECT
# # =====================================================

# try:
#     eval_com(
#         AttributeAssign("unknown", "age", ANum(20)),
#         state
#     )
#     assert False, "Should have raised ValueError"

# except ValueError:
#     print("TEST 15 PASSED: Rejects non-existent object")


# # =====================================================
# # TEST 16: NON-EXISTENT ATTRIBUTE
# # =====================================================

# try:
#     eval_com(
#         AttributeAssign("student1", "height", ANum(180)),
#         state
#     )
#     assert False, "Should have raised ValueError"

# except ValueError:
#     print("TEST 16 PASSED: Rejects non-existent attribute")


# # =====================================================
# # TEST 17: NON-EXISTENT METHOD
# # =====================================================

# try:
#     eval_com(
#         MethodCall("student3", "play"),
#         state
#     )
#     assert False, "Should have raised ValueError"

# except ValueError:
#     print("TEST 17 PASSED: Rejects non-existent method")

# Test: Print

test_print = """
x := 10
y := 20
add_res := x+y 
print(add_res)
"""

tokens = lexer(test_print)

# for token in tokens:
#     print(token.type, token.value)
parser = Parser(tokens)
ast = parser.parse_program()

state = initial_state()

for command in ast:
    state = eval_com(command, state)

# division by 2 
test_divby2 = """
x := 10
y := 2
div_res := x/y 
print(div_res)
"""

tokens = lexer(test_divby2)
parser = Parser(tokens)
ast = parser.parse_program()

state = initial_state()

for command in ast:
    state = eval_com(command, state)

# FActorial
test_factorial ="""
n := 5
fact_res := 1
count := 1

while count <= n do {
    fact_res := fact_res * count;
    count := count + 1;
}
print(fact_res)
"""

tokens = lexer(test_factorial)
parser = Parser(tokens)
ast = parser.parse_program()

state = initial_state()

for command in ast:
    state = eval_com(command, state)

# Fibonacci

test_fib ="""
n := 7

a := 0
b := 1
count := 0

while count < n do {
    temp := a + b;
    a := b;
    b := temp;
    count := count + 1;
}
fib_res := a
print (fib_res)
"""

tokens = lexer(test_fib)
parser = Parser(tokens)
ast = parser.parse_program()

state = initial_state()

for command in ast:
    state = eval_com(command, state)

# langauge specific

test_lang_spec = """
class Player {
    health
    power 

    method decPower(){
        this.power := this.power-10
    }
}

newObj player1 := Player

player1.health :=  200
player1.power := 100

player1.decPower()

health := player1.health
power := player1.power

print(health)
print(power)

"""
tokens = lexer(test_lang_spec)
parser = Parser(tokens)
ast = parser.parse_program()

state = initial_state()

for objcommand in ast:
    state = eval_com(objcommand, state)




# # TEest 18: Atrribute duplication 

# test_duplicate_object = """
# class Player {
#     health 
#     health
#     power 

#     method decreasePower{
#         power := power-1
#     }
# }


# newObj player1 := Player
# player1.health :=  200

# """

# tokens = lexer(test_duplicate_object)
# parser = Parser(tokens)
# ast = parser.parse_program()

# state = initial_state()

# try:
#     ast = parser.parse_program()

#     print("TEST FAILED: Duplicate attribute was allowed")

# except SyntaxError as e:
#     print("TEST PASSED: Duplicate attribute rejected")
#     print(e)

# # Test 19: OBJECT DUPLICATION 

# test_duplicate_object = """
# class Player {
#     health 
#     power 

#     method decreasePower{
#         power := power-1
#     }
# }


# newObj player1 := Player
# player1.health :=  200

# newObj player1 := Player
# """

# tokens = lexer(test_duplicate_object)
# parser = Parser(tokens)
# ast = parser.parse_program()

# state = initial_state()

# try:
#     for command in ast:
#         state = eval_ObjOCom(command, state)

#     print("TEST FAILED: Duplicate object was allowed")

# except ValueError as e:
#     print("TEST PASSED: Duplicate object rejected")
#     print(e)

