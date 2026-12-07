
# import ast
# import imp_ast 

from imp_ast import *
from lexer import *


class Parser:
   
    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0 

    
    def current_token(self):
        if self.position < len(self.tokens):
            return self.tokens[self.position]
        return None
    # def current_token(self):
    #     return self.tokens[self.position]

    def parse_program(self):
        statements = []

        while self.current_token() is not None:
            statement = self.parse_statement()
            statements.append(statement)

        return statements   
    
    def match(self, token_type):

        if (self.current_token() is not None and
            self.current_token().type == token_type):

            self.position += 1
            return True

        return False
    
    def parse_statement(self):

        # token = self.current_token()

        if self.current_token().type == "NEWOBJ":
            return self.parse_newObject()

        if self.current_token().type == "CLASS":
            return self.parse_class()

        if self.current_token().type == "IF":
            return self.parse_if()

        if self.current_token().type == "WHILE":
            return self.parse_while()
        
        if self.current_token().type == "LBRACE":
            return self.parse_block()

        if self.current_token().type == "SKIP":
            return self.parse_skip()
        
        if self.current_token().type == "THIS":
            return self.parse_this_attribute()
        
        if self.current_token().type == "VARIABLE":
            return self.parse_variable()
        
        if self.current_token().type == "PRINT":
            return self.parse_print()
        
        # if self.current_token().type != "VARIABLE":
        raise SyntaxError("Expected a variable name")
        
        # self.position += 1

        # # Check for assignment
        # if self.current_token() is None or self.current_token().type != "ASSIGN":
        #     raise SyntaxError("Expected assignment operator")
        
        
        # self.position += 1

        # # Parse the expression
        # expression = self.parse_or()

        # # # Check for semicolon
        # # if self.current_token() is None or self.current_token().type != "SEMICOLON":
        # #     raise SyntaxError("Expected semicolon")
        
        # # self.position += 1
        
        # return CAssign(Loc(variable.value), expression)
    
    def parse_skip(self):
        self.position += 1
        return CSkip()
    
    def parse_print(self):

        self.position += 1

        if (self.current_token() is None or self.current_token().type != "LPAREN"):
            raise SyntaxError("Expected (")

        self.position += 1

        expression = self.parse_expression()

        if (self.current_token() is None or self.current_token().type != "RPAREN"):
            raise SyntaxError("Expected )")
        
        self.position += 1

        return CPrint(expression)
    
    def parse_block(self):
        if not self.match("LBRACE"):
            raise SyntaxError("Expected {")

        if self.match("RBRACE"):
            return CSkip()

        command = self.parse_statement()

        # Read any additional commands
        while self.match("SEMICOLON"):
            if self.current_token() and self.current_token().type == "RBRACE":
                break

            next_command = self.parse_statement()
            command = CSeq(command, next_command)

        if not self.match("RBRACE"):
            raise SyntaxError("Expected }")

        return command
    
    def parse_variable(self):

        variable = self.current_token().value

        self.position += 1

        if self.match("DOT"):

            attribute = self.parse_attribute()

            # Method call
            if self.match("LPAREN"):

                if not self.match("RPAREN"):
                    raise SyntaxError("Expected ')' after method call")

                return MethodCall(variable, attribute)

            # Attribute assignment
            if not self.match("ASSIGN"):
                raise SyntaxError("Expected ':=' after attribute")

            expression = self.parse_or()

            return AttributeAssign(variable, attribute, expression)

        # Normal variable assignment
        if not self.match("ASSIGN"):
            raise SyntaxError("Expected assignment operator")

        expression = self.parse_or()

        return CAssign(Loc(variable), expression)

    
    def parse_expression(self):

        result = self.parse_term()

        while (self.current_token() is not None and
            self.current_token().type in ("ADD", "SUB")):

            operator = self.current_token().type
            self.position += 1

            right = self.parse_term()

            if operator == "ADD":
                result = APlus(result, right)
            else:
                result = ASub(result, right)

        return result
    
    def parse_term(self):

        result = self.parse_factor()

        while (self.current_token() is not None and
            self.current_token().type in ("MULT", "DIV")):

            operator = self.current_token().type
            self.position += 1

            right = self.parse_factor()

            if operator == "MULT":
                result = AMult(result, right)

            elif operator == "DIV":
                result = ADiv(result, right)

        return result
    
    def parse_factor(self):

        token = self.current_token()

        # Numbers
        if token.type == "NUMBER":
            self.position += 1
            return ANum(int(token.value))
        
        elif token.type == "THIS":

            self.position += 1

            if not self.match("DOT"):
                raise SyntaxError("Expected '.' after this")

            attribute = self.parse_attribute()

            return ThisAttributeAccess(attribute)
        
        elif token.type == "VARIABLE":

            variable = token.value
            self.position += 1

            if self.match("DOT"):

                attribute = self.parse_attribute()

                return AttributeAccess(variable, attribute)

            return ALoc(Loc(variable))

        # Parentheses
        elif token.type == "LPAREN":
            self.position += 1

            result = self.parse_or()

            if self.current_token() is None or self.current_token().type != "RPAREN":
                raise SyntaxError("Expected closing parenthesis")

            self.position += 1
            return result
        # Boolean values
        elif token.type == "TRUE":
            self.position += 1
            return BTrue()

        elif token.type == "FALSE":
            self.position += 1
            return BFalse()

        else:
            raise SyntaxError("Invalid expression")
        
    def parse_comparison(self):

        left = self.parse_expression()

        while (self.current_token() is not None and
            self.current_token().type in ("EQ", "LEQ", "LT")):

            operator = self.current_token().type
            self.position += 1

            right = self.parse_expression()

            if operator == "EQ":
                left = BEq(left, right)

            elif operator == "LEQ":
                left = BLeq(left, right)
            elif operator == "LT":
                left = BLT(left,right)

        return left
        
    
    def parse_not(self):

        if self.match("NOT"):
            expression = self.parse_not()
            return BNot(expression)

        return self.parse_comparison()
        
    def parse_and(self):
        left = self.parse_not()

        while self.match("AND"):
            right = self.parse_not()
            left = BAnd(left, right)

        return left

    def parse_or(self):
        left = self.parse_and()

        while self.match("OR"):
            right = self.parse_and()
            left = BOr(left, right)

        return left

    def parse_if(self):

        self.position += 1 

        condition = self.parse_or()

        if not self.match("THEN"):
            raise SyntaxError("Expected THEN")

        then_command = self.parse_statement()

        if not self.match("ELSE"):
            raise SyntaxError("Expected ELSE")

        else_command = self.parse_statement()

        return CIf(condition, then_command, else_command)
    
    def parse_while(self):

        self.position += 1

        condition = self.parse_or()

        if not self.match("DO"):
            raise SyntaxError("Expected DO")

        body = self.parse_statement()

        return CWhile(condition, body)
    
    def parse_attribute(self):

        if self.current_token() is None or self.current_token().type != "VARIABLE":
            raise SyntaxError("Expected attribute name")

        attribute_name = self.current_token().value

        self.position += 1

        return attribute_name
    
    def parse_this_attribute(self):

        if self.current_token() is None or self.current_token().type != "THIS":
            raise SyntaxError("Expected 'this'")

        self.position += 1

        if self.current_token() is None or self.current_token().type != "DOT":
            raise SyntaxError("Expected '.' after this")
        
        self.position += 1

        attribute = self.parse_attribute()

        if self.current_token() is None or self.current_token().type != "ASSIGN":
            raise SyntaxError("Expected ':=' after attribute")
        
        self.position += 1

        expression = self.parse_or()

        return AttributeAssign("this", attribute, expression)
    
    # def parse_attribute(self):

    #     attribute_name = self.current_token().value

    #     self.position+=1

    #     # print(self.current_token().type)

    #     if not self.match("ASSIGN"):
    #         raise SyntaxError("Expected :=")
        
    #     attribute_value = self.parse_or()

    #     return attribute_name, attribute_value

    
    # def parse_constructor(self):
    #     if not self.match("CONSTRUCTOR"):
    #         raise SyntaxError("Expected CONSTRUCTOR")

    #     if not self.match("LPAREN"):
    #         raise SyntaxError("Expected '(' after constructor")

    #     if not self.match("RPAREN"):
    #         raise SyntaxError("Expected ')' after constructor")

    #     constructor_body = self.parse_block()

    #     return constructor_body

    
    def parse_method(self):

        if self.current_token() is None or self.current_token().type != "METHOD":
           raise SyntaxError("Expected METHOD")
        
        self.position += 1
        
        if self.current_token() is None or self.current_token().type != "VARIABLE":
            raise SyntaxError("Expected method name")

        method_name = self.current_token().value
        self.position += 1

        if not self.match("LPAREN"):
            raise SyntaxError("Expected ( after method name")

        if not self.match("RPAREN"):
            raise SyntaxError("Expected ) after method name")

        method_body = self.parse_block()

        return method_name, method_body


    def parse_class(self):
        # def class ():
        # def class inherits identifier():


        if not self.match("CLASS"):
            raise SyntaxError("Expected CLASS")

        if self.current_token() is None or self.current_token().type != "VARIABLE":
            raise SyntaxError("Expected class name")

        class_name = self.current_token().value

        self.position += 1

        parent = None

        if self.match("INHERITS"):

            if self.current_token() is None or self.current_token().type != "VARIABLE":
                raise SyntaxError("Expected parent class name")

            parent = self.current_token().value
            self.position += 1

            if parent == class_name:
                raise SyntaxError("A class cannot inherit from itself")

        if not self.match("LBRACE"):
            raise SyntaxError("Expected {")
    

        attributes = []
        constructor = None
        methods = {}

        while not self.match("RBRACE"):

            if self.current_token() is None:
                raise SyntaxError("Expected '}' at end of class")

            # print(self.current_token().type)

            # if self.current_token().type == "CLASS":
            #     return self.parse_class()

            if self.current_token().type == "VARIABLE":
                attribute_name = self.parse_attribute()
                # attribute_val = self.parse_attribute()[1]
                # attribute_name, attribute_val = self.parse_attribute()

                if attribute_name in attributes or attribute_name in methods:
                    raise SyntaxError(f"Duplicate member name: {attribute_name}")
            
                # attributes[attribute_name]= attribute_val
                attributes.append(attribute_name)

            # elif self.current_token().type == "CONSTRUCTOR":

            #     if constructor is not None:
            #         raise SyntaxError("Class already has a constructor")

            #     constructor = self.parse_constructor()

            elif self.current_token().type == "METHOD":
                # method_name = self.current_token().value
                # method_val = self.parse_method()
                # methods[method_name] = method_val
                method_name, method_body = self.parse_method()

                if method_name in attributes or method_name in methods:
                    raise SyntaxError(f"Duplicate member name: {method_name}")
                
                # if method_name == "constructor":
                #     raise SyntaxError("Use constructor keyword for constructors")
            
                methods[method_name] = method_body

            else:
                # raise SyntaxError("Expected attribute, constructor or method")
                raise SyntaxError("Expected attribute or method")
        
        # return ClassDef(class_name, attributes, constructor, methods,parent)
        return ClassDef(class_name, attributes, methods, parent)
    

    def parse_newObject(self):

        if not self.match("NEWOBJ"):
            raise SyntaxError("Expected NEWOBJ")
        
        # Read object name
        obj_name = self.current_token().value

        self.position += 1

        if not self.match("ASSIGN"):
            raise SyntaxError("Expected :=")
        

        # Read class name
        class_name = self.current_token().value

        self.position += 1

        return NewObject(
            name=obj_name,
            class_name=class_name
        )
    