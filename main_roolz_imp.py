"""
ROOLz_IMP is an extension of the big-step operational IMP language, that incorporates a simplified set of object-oriented principles 

This is the file that runs the file with my code

"""

from lexer import *
from parser import *
from interpreter import *

def run_roolz(filename):

    with open(filename, "r") as file:
        source_code = file.read()

    print (source_code)

    tokens = lexer(source_code)
    for token in tokens:
        print (token)
    # Lexical analysis
    # lexer = Lexer(source_code)
    # tokens = lexer.tokenise()

    # Parsing
    parser = Parser(tokens)
    ast = parser.parse_program()

    # Interpretation
    state = State(
        variables={},
        classes={},
        objects={}
    )

    final_state = eval_com(ast, state)

    return final_state


if __name__ == "__main__":
    run_roolz("program.roolz")