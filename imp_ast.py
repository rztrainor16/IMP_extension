from dataclasses import dataclass
from typing import Union

"""

Abstract Syntax Tree: A hierarchical data structure constructed by the parser to represents the syntactic structure of source code. 

"""

# Terminals 

@dataclass(frozen=True)
class Loc:
    value: int

Number = int

# AExp: Arithmetic expressions

@dataclass(frozen=True)
class ANum:
    value: Number

@dataclass(frozen=True)
class ALoc:
    location: Loc

@dataclass(frozen=True)
class APlus:
    left: "AExp"
    right: "AExp"

@dataclass(frozen=True)
class ASub:
    left: "AExp"
    right: "AExp"

@dataclass(frozen=True)
class AMult:
    left: "AExp"
    right: "AExp"

@dataclass(frozen=True)
class ADiv:
    left: "AExp"
    right: "AExp"

# Object oriented in AExp so they can retrieve numerical values stored in objects 

@dataclass
class AttributeAccess:
    object_name: str
    attribute: str

# Access current object attribute  
@dataclass(frozen=True)
class ThisAttributeAccess:
    attribute: str

AExp = Union[ANum, ALoc, APlus, ASub, AMult, AttributeAccess, ThisAttributeAccess]

# BExp: Boolean expressions 

@dataclass(frozen=True) 
class BTrue:
    pass

@dataclass(frozen=True)
class BFalse:
    pass

@dataclass(frozen=True)
class BEq:
    left: AExp
    right: AExp

@dataclass(frozen=True)
class BLeq:
    left: AExp
    right: AExp

@dataclass
class BLT:
    left: object
    right: object

@dataclass(frozen=True)
class BNot:
    expression: "BExp"

@dataclass(frozen=True)
class BAnd:
    left: "BExp"
    right: "BExp"

@dataclass(frozen=True)
class BOr:
    left: "BExp"
    right: "BExp"

BExp = Union[BTrue, BFalse, BEq, BLeq, BNot, BAnd, BOr]

### Object oriented additions into the grammar

#Defining a class
@dataclass
class ClassDef:
    name: str
    attributes: list # Does not need a value 
    # constructor: object
    methods: dict
    parent: str = None

#Object creation 
@dataclass
class NewObject:
    name: str
    class_name: str

@dataclass
class AttributeAssign:
    object_name: str
    attribute: str
    expression: object

@dataclass
class ThisAttributeAssign:
    attribute: str
    expression: AExp
    
@dataclass
class MethodCall:
    object_name: str
    method_name: str


ObjOCom = Union[AttributeAssign,NewObject,AttributeAccess,MethodCall,ClassDef]

# Com: Commands

@dataclass(frozen=True)
class CSkip:
    pass

@dataclass
class CPrint:
    expression: object

@dataclass(frozen=True)
class CAssign:
    location: Loc
    expression: AExp

@dataclass(frozen=True)
class CSeq:
    first: "Com"
    second: "Com"

@dataclass(frozen=True)
class CIf:
    condition: BExp
    then_command: "Com"
    else_command: "Com"

@dataclass(frozen=True)
class CWhile:
    condition: BExp
    body: "Com"

Com = Union[CSkip, CAssign, CSeq, CIf, CWhile, ClassDef, NewObject, AttributeAssign, MethodCall]


