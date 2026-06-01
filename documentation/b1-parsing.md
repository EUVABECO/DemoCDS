#  Build CDS - Parsing

## The parser
The demonstrator is built using the [PEG](https://en.wikipedia.org/wiki/Parsing_expression_grammar) parser generator [Canopy](https://canopy.jcoglan.com/)

After installing Canopy, a Python parser file [grammar.py](../cdsparser/grammar.py) is generated from the [PEG grammar](../cdsparser/grammar.peg) with the command : 
`canopy grammar.peg --lang python 2> error.txt`

It is completed with a [parser.py](../cdsparser/parser.py) program that includes:
 - the classes forming the resulting parsed tree
 - the actions to be performed each time a pattern is recognized by the parser
 - a final wrap-up that embeds at the root of the resulting CDS object the deduplicated lists of synthetic conditions, calculated conditions and function calls that are used somewhere in the tree.
 
Apart from these lists, the structure of the CDS parsed tree mimics the one of the original syntax.

+ A **CDS** consists of **targets** and **messages**.
  
+ A **target** is a set  of **folders**
.
+ A **folder** is characterised by an identifier, a label, possibly a **premise**, included **folders** and **rules**.

+ A **rule** is characterised by an identifier, a label, a **premise**, possibly a trigger (conditional rules) and an action.


+ A **premise** is formed by an **operator** (ALL OF or ANY OF) and a set of **expressions**.

+ An **expression** is formed by a term, an operator and a **literal** comparison value. The term may be a **function** call, a basic or synthetic **condition**, or a **calculated value**. Expressions applied to numbers of dates are converted to functions through the process of [binarization](#Binarizing). The value is then exclusively a boolean, either True or False.

+ A **condition** is defined by a namespace (BASE, COND, SYNTH or CALC), an identifier, a label, and possibly a **premise** if it is a synthetic condition.

+ A **function** is formed by an operation and a list of operands. These operands can be either **literals**, **conditions** or further **functions**.

+ A **calculated value** is formed by an identifier, a label and the associated **function**

+ A **literal** is described by a type (boolean, number, date or string), a value, and in the case of dates a unit (d,w,m,y) that will be used for rounding the compared values.

The parsing actions build and bind the different objects forming the parsed tree. They also check for conditions, expressions, synthetic and calculated conditions, and function calls, if they already existed and in that case use the existing object instead of creating a duplicate.

## Binarizing
Expressions applying to numbers, strings or dates are converted to calls to implicit functions funCompNumber, funCompString or funCompDuration. 

These functions take as arguments the term, the operator and the comparison value of the original expression, and return a boolean expressing whether the expression is true.

Thus, the parsed tree only consists of boolean comparisons, preparing for the next stage of [flattening of the premises](b2-flattening.md).
