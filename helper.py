 
from dataclasses import dataclass
from imp_ast import *
from lexer import *
from parser import *


"""
Interpreter: Converts the AST into a final program state
"""


@dataclass
class Obj:
    class_name: str
    attributes: dict


@dataclass
class State:
    variables: dict
    classes: dict
    objects: dict


def initial_state() -> State:
    return State(
        variables={},
        classes={},
        objects={}
    )


# -------------------------
# Variable lookup and update
# -------------------------

def lookup(state: State, location: Loc) -> Number:
    return state.variables.get(location, 0)


def update(state: State, location: Loc, number: Number) -> State:

    new_variables = state.variables.copy()
    new_variables[location] = number

    return State(
        variables=new_variables,
        classes=state.classes,
        objects=state.objects
    )


# -------------------------
# Class inheritance helpers
# -------------------------

def get_class_attributes(state: State, class_name: str) -> dict:

    class_def = state.classes[class_name]

    attributes = {}

    # First inherit parent attributes
    if getattr(class_def, "parent", None) is not None:
        attributes.update(
            get_attributes(state, class_def.parent)
        )

    # Child attributes override inherited defaults
    attributes.update(class_def.attributes)

    return attributes


def get_class_methods(state: State, class_name: str) -> dict:

    class_def = state.classes[class_name]

    methods = {}

    # First inherit parent methods
    if getattr(class_def, "parent", None) is not None:
        methods.update(
            get_class_methods(state, class_def.parent)
        )

    # Child methods override inherited methods
    methods.update(class_def.methods)

    return methods


# -------------------------
# Arithmetic expressions
# -------------------------

def eval_aexp(state: State, expression: AExp, current_object=None) -> Number:

    if isinstance(expression, ANum):
        return expression.value

    if isinstance(expression, ALoc):
        return lookup(state, expression.location)

    if isinstance(expression, APlus):
        return (
            eval_aexp(state, expression.left, current_object)
            + eval_aexp(state, expression.right, current_object)
        )

    if isinstance(expression, ASub):
        return (
            eval_aexp(state, expression.left, current_object)
            - eval_aexp(state, expression.right, current_object)
        )

    if isinstance(expression, AMult):
        return (
            eval_aexp(state, expression.left, current_object)
            * eval_aexp(state, expression.right, current_object)
        )

    # Division
    if isinstance(expression, ADiv):

        denominator = eval_aexp(
            state, expression.right, current_object
        )

        if denominator == 0:
            raise ZeroDivisionError("Cannot divide by zero")

        numerator = eval_aexp(
            state, expression.left, current_object
        )

        return numerator / denominator

    # object.attribute
    if isinstance(expression, AttributeAccess):

        if expression.object_name not in state.objects:
            raise ValueError("Object does not exist")

        obj = state.objects[expression.object_name]

        if expression.attribute not in obj.attributes:
            raise ValueError("Attribute does not exist")

        return obj.attributes[expression.attribute]

    # this.attribute
    if isinstance(expression, ThisAttributeAccess):

        if current_object is None:
            raise ValueError("'this' used outside a method")

        obj = state.objects[current_object]

        if expression.attribute not in obj.attributes:
            raise ValueError("Attribute does not exist")

        return obj.attributes[expression.attribute]

    raise TypeError(
        f"Unknown arithmetic expression: {expression!r}"
    )


# -------------------------
# Boolean expressions
# -------------------------

def eval_bexp(state: State, expression: BExp, current_object=None) -> bool:

    if isinstance(expression, BTrue):
        return True

    if isinstance(expression, BFalse):
        return False

    if isinstance(expression, BEq):
        return (
            eval_aexp(state, expression.left, current_object)
            == eval_aexp(state, expression.right, current_object)
        )

    if isinstance(expression, BLeq):
        return (
            eval_aexp(state, expression.left, current_object)
            <= eval_aexp(state, expression.right, current_object)
        )

    if isinstance(expression, BNot):
        return not eval_bexp(
            state, expression.expression, current_object
        )

    if isinstance(expression, BAnd):
        return (
            eval_bexp(state, expression.left, current_object)
            and eval_bexp(state, expression.right, current_object)
        )

    if isinstance(expression, BOr):
        return (
            eval_bexp(state, expression.left, current_object)
            or eval_bexp(state, expression.right, current_object)
        )

    raise TypeError(
        f"Unknown boolean expression: {expression!r}"
    )


# -------------------------
# Class definition
# -------------------------

def eval_ObjOCom(objcommand: ObjOCom, state: State) -> State:

    # Define a class
    if isinstance(objcommand, ClassDef):

        if objcommand.name in state.classes or objcommand.name in state.objects:
            raise ValueError(
                f"Name '{objcommand.name}' is already in use"
            )

        parent = getattr(objcommand, "parent", None)

        if parent is not None and parent not in state.classes:
            raise ValueError(
                f"Parent class '{parent}' does not exist"
            )

        # Store class definition
        state.classes[objcommand.name] = objcommand

        return state

    # -------------------------
    # Create an object
    # -------------------------

    if isinstance(objcommand, NewObject):

        if objcommand.class_name not in state.classes:
            raise ValueError("Class does not exist")

        if objcommand.name in state.objects or objcommand.name in state.classes:
            raise ValueError(
                f"Name '{objcommand.name}' is already in use"
            )

        class_def = state.classes[objcommand.class_name]

        # Collect inherited attributes
        attributes = get_class_attributes(
            state, objcommand.class_name
        )

        # Create independent attribute dictionary
        state.objects[objcommand.name] = Obj(
            class_name=objcommand.class_name,
            attributes=attributes.copy()
        )

        # Run constructor, if one exists
        methods = get_class_methods(
            state, objcommand.class_name
        )

        if "constructor" in methods:

            eval_com(
                methods["constructor"],
                state,
                objcommand.name
            )

        return state

    # -------------------------
    # Assign an attribute
    # -------------------------

    if isinstance(objcommand, AttributeAssign):

        if objcommand.object_name not in state.objects:
            raise ValueError("Object does not exist")

        obj = state.objects[objcommand.object_name]

        if objcommand.attribute not in obj.attributes:
            raise ValueError("Attribute does not exist")

        value = eval_aexp(
            state, objcommand.expression, objcommand.object_name
        )

        obj.attributes[objcommand.attribute] = value

        return state

    # -------------------------
    # Call a method
    # -------------------------

    if isinstance(objcommand, MethodCall):

        if objcommand.object_name not in state.objects:
            raise ValueError("Object does not exist")

        obj = state.objects[objcommand.object_name]

        methods = get_class_methods(
            state, obj.class_name
        )

        if objcommand.method_name not in methods:
            raise ValueError("Method does not exist")

        method_body = methods[objcommand.method_name]

        eval_com(
            method_body,
            state,
            objcommand.object_name
        )

        return state

    raise TypeError(
        f"Unknown OOP command: {objcommand!r}"
    )


# -------------------------
# Command evaluation
# -------------------------

def eval_com(command: Com, state: State, current_object=None) -> State:

    if isinstance(command, CSkip):
        return state

    if isinstance(command, CAssign):

        value = eval_aexp(
            state, command.expression, current_object
        )

        return update(
            state, command.location, value
        )

    if isinstance(command, CSeq):

        state_after_first = eval_com(
            command.first, state, current_object
        )

        return eval_com(
            command.second, state_after_first, current_object
        )

    if isinstance(command, CIf):

        if eval_bexp(
            state, command.condition, current_object
        ):

            return eval_com(
                command.then_command, state, current_object
            )

        return eval_com(
            command.else_command, state, current_object
        )

    if isinstance(command, CWhile):

        current_state = state

        while eval_bexp(
            current_state, command.condition, current_object
        ):

            current_state = eval_com(
                command.body, current_state, current_object
            )

        return current_state

    # OOP commands
    if isinstance(
        command,
        (ClassDef, NewObject, AttributeAssign, MethodCall)
    ):

        return eval_ObjOCom(command, state)

    raise TypeError(
        f"Unknown command: {command!r}"
    )