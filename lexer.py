import re

from dataclasses import dataclass

""" 

Lexer: Performs tokenisation to prepare the source code for the parser

"""

@dataclass
class Token:
    type: str
    value: str
    line: int
    column: int


def lexer(source_code: str) -> list[Token]:

    # The dictionary 
    token_specification = [
        ("NUMBER",      r"\d+"),
        ("VARIABLE",  r"[a-zA-Z_][a-zA-Z0-9_]*"),

        ("ASSIGN", r":="),
        ("LEQ", r"<="),
        ("EQ", r"=="),
        ("AND", r"&&"),
        ("OR", r"\|\|"),
        ("ADD", r"\+"),
        ("SUB", r"-"),
        ("MULT", r"\*"),
        ("DIV", r"/"),
        ("NOT", r"!"),
        ("LT", r"<"),
        ("EQUALS", r"="),

        ("SEMICOLON", r";"),
        ("LPAREN", r"\("),
        ("RPAREN", r"\)"),
        ("LBRACE", r"\{"),
        ("RBRACE", r"\}"),
        ("DOT", r"\."),

        ("NEWLINE", r"\n"),
        ("SKIP", r"[ \t\r]+"),
        ("COMMENT", r"//[^\n]*"),
    ]

    # trigger keywords
    keywords = {
        "if": "IF",
        "then": "THEN",
        "else": "ELSE",
        "while": "WHILE",
        "do": "DO",
        "class": "CLASS",
        "inherits": "INHERITS",
        "constructor": "CONSTRUCTOR",
        "method": "METHOD",
        "newObj": "NEWOBJ",
        "true": "TRUE",
        "false": "FALSE",
        "print": "PRINT",
        "this": "THIS"
    }

    token_regex = "|".join( 
        f"(?P<{name}>{pattern})"
        for name, pattern in token_specification
    )

    tokens = []
    line = 1
    line_start = 0

    # Finds the dictionary words in the source code
    for match in re.finditer(token_regex, source_code): #################dont want to skip over unrecognised characters

        token_type = match.lastgroup
        value = match.group()
        column = match.start() - line_start + 1

        if token_type == "NEWLINE":
            line += 1
            line_start = match.end()
            continue

        if token_type in ("SKIP", "COMMENT"):
            continue

        if token_type == "VARIABLE":
            token_type = keywords.get(value, "VARIABLE")

        # Adds recognised tokens to a list of Tokens 
        tokens.append(
            Token(token_type, value, line, column)
        )

    # Check for characters that were not recognised
    recognised = re.sub(token_regex, "", source_code)

    if recognised:
        raise SyntaxError(f"Unrecognised characters: {recognised!r}")

    return tokens