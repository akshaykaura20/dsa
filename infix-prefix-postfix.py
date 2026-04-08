############################################################

# Evaluating binary (two operands) arithmetic expressions with stack.
# Three types of evaluations

# Infix: Operators in between operands
#   eg: a+b*c
#       evaluated with rules (bodmas)
#   Avoided due to repeated iterations to evaluate operator precedence

# Postfix: Operators after operands
# No rules of precedence or associativity !
#   eg a+b*c written as abc*+
#       evalauted as:
#           a(b*c)+ ; say (b*c) is x
#           ax+
#           a+x
#           i.e. a+(b*c)

# Prefix: Operators before operands
# No rules of precedence or associativity !
#   eg a+b*c written as +a*bc
#       evalauted as:
#           +a(b*c) ; say (b*c) is x
#           +ax
#           a+x
#           i.e. a+(b*c)

# -----------------------------
# Operator Precedence: PEMDAS
# -----------------------------

# Operators                     Symbols
# -----------------------------------------
# Parenthesis                   (), {}, []
# Exponents                     ^
# Multiplication and Division   *, /
# Addition and Subtraction      +, -


# -----------------------------
# Operator Associativity
# -----------------------------

# Operators     Associativity
# -------------------------------
# ^             Right to Left
# *, /          Left to Right
# +, -          Left to Right


# Infix to Postfix (Manually): Moving L -> R, unless (^) which demands L <- R
# 1. Parenthise the expression using precedence and associativity rules
# 2. Evalaute innermost expressions into postfix notations where we write
#    operands first and then operator
# eg:   a+b/c*d
#   1.
#       (a)+((b/c)*(d))
#       (a)+((bc/)*(d))
#       (a)+((bc/)(d)*)
#       (a)((bc/)(d)*)+
#       abc/d*+
#
# eg:   a-b*c+d/e ;doing without step 1, directly step 2 as we can remember preced.
#       a-(bc*)+d/e
#       a-(bc*)+(de/)   ; now - and + have same prec; we go L -> R
#       (abc*-)+(de/)   
#       abc*-de/+
#
# eg:   a+b*c^(d*e)/s
#       a+b*c^(de*)/s
#       a+b*(cde*^)/s
#       a+(bcde*^*)/s
#       a+(bcde*^*s/)
#       abcde*^*s/+
#

# Infix to Postfix Conversion using Stack (Operator stack)

# 1. Scanning the Expression
#   - Scan the infix expression from LEFT to RIGHT.
# 2. Handling Operands
#   - If an operand (A, B, 1, 2, etc.) is encountered:
#       → Append it directly to the postfix expression.
#   - Do NOT push operands onto the stack.
# 3. Handling Left Parenthesis '('
#   - If '(' is encountered:
#       → Push it onto the stack.
# 4. Handling Right Parenthesis ')'
#   - If ')' is encountered:
#       → Pop operators from the stack and append to postfix
#         until '(' is found.
#       → Pop and DISCARD the '('.
#   - Parentheses are NEVER added to postfix expression.
# 5. Handling Operators (+, -, *, /, ^)
#   - If an operator (op1) is encountered:
#     a. If the stack is empty, push the operator onto the stack.
#     b. If the stack is not empty, compare the precedence of the current operator
#       with the operator at the top of the stack.
#           While stack is NOT empty AND top is NOT '(' AND:
#               ( precedence(top) > precedence(op1) )
#                   OR
#               ( precedence(top) == precedence(op1)
#                   AND op1 is LEFT-associative )
#           → Pop the top operator from stack
#           → Append it to postfix expression
#     After popping as required:
#         → Push current operator (op1) onto the stack.
#   - Note:
#       +, -, *, / are LEFT-associative  → Pop on SAME precedence
#       ^ is RIGHT-associative           → Do NOT pop on SAME precedence
# 6. End of Expression
#   - After scanning entire infix expression:
#       → Pop all remaining operators from the stack
#       → Append them to postfix expression until stack is empty.
#
#
# Summary: Move L -> R of given expression
# Operand → Output
# (       → Push
# )       → Pop till ( including (
# Operator → Pop higher precedence. Pop equal precedence ONLY if left-associative.
# End     → Pop all
#
#
# eg: a+b/c+d*(e-f)^g
#   output          operator stack [---> top
#   a
#   a               +
#   ab              +
#   ab              +/      (higher precedence)
#   abc             +/
#   abc/+           +       (prec(+) < prec(/), hence we pop until lower or same prec found)
#   abc/+d          +
#   abc/+d          +*      (higher precedence)
#   abc/+d          +*(     (push left bracket)
#   abc/+de         +*(-    (no comparision of - with ( so we push)
#   abc/+def        +*(-
#   abc/+def-       +*      (the right bracket `)` means pop till `(` bracket)              
#   abc/+def-       +*^     (higher precedence)
#   abc/+def-g      +*^
#   abc/+def-g^*+           (pop remaining)
#
#
# eg: a*(b+c-d)
#   output          stack [---> top 
#   a               
#   a               *
#   a               *(
#   ab              *(
#   ab              *(+
#   abc+            *(-
#   abc+d           *(-
#   abc+d-          *
#   abc+d-*
#
# eg: (a+b^c*d)*(e+f/g)
#   output          stack [---> top 
#                   (
#   a               (
#   a               (+
#   ab              (+
#   ab              (+^
#   abc             (+^
#   abc^            (+*
#   abc^d           (+*
#   abc^d*+        
#   abc^d*+         *
#   abc^d*+         *(
#   abc^d*+e        *(
#   abc^d*+e        *(+
#   abc^d*+ef       *(+
#   abc^d*+ef       *(+/
#   abc^d*+efg      *(+/
#   abc^d*+efg/+    *
#   abc^d*+efg/+*
# 
# 
# 
# 
# 
#    
# TC: O(n) wher n is length of expr
def infix_to_postfix_using_stack(expr):
    pass


# Evaluating postfix expr using stack (Operand stack)
# Pushing oerands into stack (instead of operators)
# 
# 1. Scanning the Expression
#   - Scan the postfix expression from LEFT to RIGHT.
# 2. Handling Operands
#   - If an operand (number) is encountered:
#       → Push it onto the stack.
# 3. Handling Operators (+, -, *, /, ^)
#   - If an operator is encountered:
#       → Pop top TWO operands from the stack.
#           First popped  = operand2 (right operand) [IMPORTANT that first pop goes onto RIGHT]
#           Second popped = operand1 (left operand)
#       → Perform operation:
#           result = operand1 operator operand2
#       → Push the result back onto the stack.
# 4. Final Result
#   - After scanning entire expression:
#       → The stack will contain exactly ONE element.
#       → Pop and return it.
#       → That is the final evaluated result.
#
# Summary: Push numbers, solve on operator.
# Operand → Push to stack
# Operator → Pop 2 → Solve → Push result to stack
# End → One value left is our result
#
# eg: 43+5*
#   evaluation          stack [---> top 
#                       4
#                       4 3
#   4 + 3 = 7           7        (pop both; first to right and sec to left; apply operation + and push result)       
#                       7 5
#   7 * 5 = 35          35          
#
#   => 35 is the evaluated result
#
# eg: 23*84/+
#   evaluation          stack [---> top 
#                       2 3
#   2 * 3 = 6           6       
#                       6 8
#                       6 8 4
#   8 / 4 = 2           6 2
#   6 + 2 = 8           8
#   => 8 is our result
#   
#

def evaluate_postfix_expr(expr):
    pass

# ques: max size of operand stack while evaluating below postfix operation
# 623+-382/+*
#   evaluation          stack [---> top 
#                       6 2 3
#   2 + 3 = 5           6 5
#   6 - 5 = 1           1
#                       1 3 8 2 [MAX size!]
#   8 / 2 = 4           1 3 4
#   3 + 4 = 7           1 7
#   1 * 7               7
#
#   max size of stack in evaluation => 4
# [QUICK TRICK]: If after a point only operators remain in given expr, then the max stack size was before this point
#               Hence, stop it there, your answer lies before this point somewhere

# Infix to Prefix (Manually): Moving L -> R, unless (^) which demands L <- R
# 1. Parenthise the expression using precedence and associativity rules
# 2. Evalaute innermost expressions into prefix notations where we write
#    operator first and then operands
# eg:   a+b*c-d/e
#   1.
#       a+(b*c)-(d/e) as * and / have higher preced.
#       (a+(b*c))-(d/e) as + has higher assoc than - as we move L -> R
#   2.
#       (a+(*bc))-(/de)
#       (+a*bc)-(/de)
#       -+a*bc/de

# eg:   (a+b^c)*d+e ;doing without step 1, directly step 2 as we can remember preced.
#   2.
#       (a+^bc)*d+e
#       (+a^bc)*d+e
#       *(+a^bc)d+e
#       +*(+a^bc)de
#       +*+a^bcde

# Infix to Prefix Conversion using Stack (Operator stack)
# 1. Reverse given expr. Note that `(` -> `)` and `)` -> `(`
# 2. Convert this mirror image expr to postfix
# 3. Reverse the postfix expr.
# We then have PREfix
#
# eg: (a+(b*c)^d)
#   1. Reverse: (d^(c*b)+a)
#   2. Convert it to postfix
#   output          stack [---> top 
#                   (
#   d               (^
#   d               (^(
#   dc              (^(
#   dc              (^(*
#   dcb             (^(*
#   dcb*            (^
#   dcb*^           (+
#   dcb*^a          (+
#   dcb*^a+         
#
#   2. Reverse it to get prefix expr
#   +a^*bcd
#
# TC: O(n) wher n is length of expr
def infix_to_prefix_using_stack(expr):
    pass


# Evaluating prefix expr using stack (Operand stack)
# Pushing operands into stack (instead of operators)
#
# 1. Scanning the Expression
#   - Scan the prefix expression from RIGHT to LEFT.  [IMPORTANT]
# 2. Handling Operands
#   - If an operand (number) is encountered:
#       → Push it onto the stack.
# 3. Handling Operators (+, -, *, /, ^)
#   - If an operator is encountered:
#       → Pop top TWO operands from the stack.
#           First popped  = operand1 (left operand) [IMPORTANT that first pop goes to LEFT]
#           Second popped = operand2 (right operand)
#       → Perform operation:
#           result = operand1 operator operand2
#       → Push the result back onto the stack.
# 4. Final Result
#   - After scanning entire expression:
#       → The stack will contain exactly ONE element.
#       → Pop and return it.
#       → That is the final evaluated result.
#
# Summary: Reverse scan, then same logic.
# Scan RIGHT → LEFT
# Operand → Push to stack
# Operator → Pop 2 → Solve → Push result
# End → One value left is our result