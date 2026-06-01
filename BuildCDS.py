import os,glob
import json
from pathlib import Path
from cdsparser import parser
from cdsparser.parser import Function, Literal

verbose = True

premise_expansions = {}
conditions = {}
expUses = {}
rules = {}
exprules = {}
actions = {}
Tree = {'rules': [], 'children': {}}

def merge_premises_and(premises1, premises2):
    # Premises1 and Premises2 are OR arrays of AND expressions.
    # (A1 OR B1) AND (A2 OR B2) gives (A1 AND A2) OR (A1 AND B2) OR (B1 AND A2) OR (BA AND B2)
    if len(premises1) == 0:
        mergedpremises = premises2.copy()
    elif len(premises2) == 0:
        mergedpremises = premises1.copy()
    else:
        mergedpremises = []
        for premise1 in premises1:
            for premise2 in premises2:
                mergedpremise = sorted(list(set(premise1+premise2)),key = lambda exp: exp[1].toString())
#                mergedpremise = premise1.copy()
#                mergedpremise.extend(premise2)
                if mergedpremise not in mergedpremises:
                    mergedpremises.append(mergedpremise)
    return mergedpremises


def merge_premises_or(premises1,premises2):
    # Premises1 and Premises2 are OR arrays of AND expressions
    # (A1 OR B1) OR (A2 OR B2) gives (A1 OR B1 OR A2 OR B2)
    #mergedpremises = premises1.copy()
    #mergedpremises.extend(premises2)
    mergedpremises = premises1.copy()
    for premise in premises2:
        if not premise in mergedpremises:
            mergedpremises.append(premise)
    return mergedpremises

def negate_premises(premises):
    negated = []
    if len(premises) == 1:
        for item in premises[0]:
            negitem = (not item[0],item[1])
            negated.append([negitem])
    else:
        for premise in premises:
            negated = merge_premises_and(negated, negate_premises([premise]))
    return negated

def expand_premise(item):
    # Returns all AND combinations of expressions that can match the given premise
#    if item.identifier in premise_expansions:
#        return premise_expansions[item.identifier]
    expansions = []
    if item.premise.operation in [None, 'ALL OF']:
        for expression in item.premise.expressions:
            if expression.condition.premise:
                subexpansions = expand_premise(expression.condition)
            else:
                subexpansions = [[(True,expression)]]
            if expression.value ==False:
                subexpansions = negate_premises(subexpansions)
            expansions = merge_premises_and(expansions, subexpansions)

    elif item.premise.operation == 'ANY OF':
        for expression in item.premise.expressions:
            if expression.condition.premise:
                subexpansions = expand_premise(expression.condition)
            else:
                subexpansions = [[(True,expression)]]
            if expression.value == False:
                subexpansions = negate_premises(subexpansions)
            expansions = merge_premises_or(expansions, subexpansions)

    premise_expansions[item.identifier]=expansions
    return expansions

def expand_folder(folder,disease, premises):
    if folder.premise:
        premises2 = expand_premise(folder)
        fpremises = merge_premises_and(premises,premises2)
    else:
        fpremises = premises
    for subfolder in folder.folders:
        expand_folder(subfolder,disease, fpremises)
    for rule in folder.rules:
        ruleid = f'{disease}_{rule.identifier}'
        age_min_value=age_max_value = delay_min_value = delay_max_value = None
        if rule.action.age_min: age_min_value = rule.action.age_min.getId()
        if rule.action.age_max: age_max_value = rule.action.age_max.getId()
        if rule.action.delay_min: delay_min_value = rule.action.delay_min.getId()
        if rule.action.delay_max: delay_max_value = rule.action.delay_max.getId()

        rules[ruleid] = {"trigger": rule.trigger,
                         "action":rule.action.action,
                         "status": rule.action.status,
                         "age_min": age_min_value,
                         "age_max": age_max_value,
                         "delay_base": rule.action.delay_base,
                         "delay_min": delay_min_value,
                         "delay_max": delay_max_value,
                         "messages": rule.action.messages,
                         "disease": disease}
        if rule.premise:
            premises3 = expand_premise(rule)
            premises = merge_premises_and(fpremises,premises3)

        if verbose:
            print(f"Expansion for {ruleid} is ")
            print (premises_to_string(premises))

        iteration = 0
        for premise in premises:
            expruleid  = f"{ruleid}#{iteration}"
            iteration += 1
            exprules[expruleid] = {'node': Tree, 'premise': premise}
            Tree['rules'].append(expruleid)
            for expression in premise:
                dir = expression[0]
                expid = expression[1].condition.getId()
                desc = expression[1].condition.toString()
                if expid in expUses:
                    if dir and expruleid not in expUses[expid]['required by']:
                        expUses[expid]['required by'].append(expruleid)
                    if not dir and expruleid not in expUses[expid]['excluded by']:
                        expUses[expid]['excluded by'].append(expruleid)
                else:
                    if dir:
                        expUses[expid] = {'term':desc, 'required by':[expruleid], 'excluded by': []}
                    else:
                        expUses[expid] = {'term':desc, 'required by':[], 'excluded by': [expruleid]}

def expression_to_string(expression):
    neg = "!" if expression[0] == False else ""
    return neg+expression[1].condition.getId()

def premise_to_string(premise):
    if len(premise) == 0:
        return ""
    result = expression_to_string(premise[0])
    for expression in premise[1:]:
        result = f"{result} and {expression_to_string(expression)}"
    return result
def premises_to_string(premises):
    if len(premises) == 0:
        return ""
    result = f"    {premise_to_string(premises[0])}"
    for premise in premises[1:]:
        result = f"{result}\n or {premise_to_string(premise)}"
    return result

data = ""
for infile in glob.glob("rules/*.cds"):
    with open(infile,"r",encoding="utf-8") as f:
        data += f.read()

try :
    myCDS = parser.parse(data)
except Exception as e:
    print(e)

for synth in myCDS.synths:
    expand_premise(synth)

targets = []
for target in myCDS.targets:

    disease = target.identifier
    targets.append(disease)

    for folder in target.folders:
        expand_folder(folder, disease,[])

# We now have:
# In expressions, all elementary expressions required for rules, and the list of rules requiring them
# Elementary expressions rely only upon non synthetic conditions, either primitive or calculated
# In Rules, the triggers (to be done : and actions) for expanded rules
if verbose:
    for expression in expUses:
        print (f"{expression} is required by rules:")
        print (expUses[expression]["required by"], sep=',')
        print (f"{expression} is excluded by rules:")
        print (expUses[expression]["excluded by"], sep=',')

sorted_exp = sorted(expUses.items(), key = lambda item: len(item[1]['required by'])+len(item[1]['excluded by']), reverse = True)

# sorted_exp is now sorted from the most used to the less used expression
# We explore it sequentially
# For each expression, and for each attached expanded rule:
# Either the rule is not attached yet to a decision tree, and we start a new one
# Or the rule is already attached to a decision tree, and we append the expression to it

finalfunctions = {}
filters = []
for function in myCDS.functions:
    finalfunction = { 'operation': function.operation, 'operands':[]}
    for operand in function.operands:
        param = operand.value if type(operand) is Literal else operand.getId()
        finalfunction['operands'].append(param)
    finalfunctions [function.getId()] = finalfunction
    if function.operation == 'HIST':
        filter = finalfunction['operands'][0]
        if filter not in filters:
            filters.append(filter)

for expression in sorted_exp:
    term = expression[0]
    expUse = expression[1]

    for expruleId in expUse['required by']:
        rule =exprules[expruleId]
        curnode = rule['node']
        if term not in curnode['children']:
            newnode = {"desc":expUse['term'],"True":{'rules': [], 'children': {}}, "False":{'rules': [], 'children': {}}}
            curnode['children'][term] = newnode
        rule['node'] = curnode['children'][term]["True"]
        # Shift down the rule in the tree
        curnode['children'][term]["True"]['rules'].append(expruleId)
        curnode['rules'].remove(expruleId)

    for expruleId in expUse['excluded by']:
        rule = exprules[expruleId]
        curnode = rule['node']
        if term not in curnode['children']:
            newnode = {"desc":expUse['term'],"True": {'rules': [], 'children': {}}, "False": {'rules': [], 'children': {}}}
            curnode['children'][term] = newnode
        rule['node'] = curnode['children'][term]["False"]
        # Shift down the rule in the tree
        curnode['children'][term]["False"]['rules'].append(expruleId)
        curnode['rules'].remove(expruleId)

CDSRules = {
    'targets': targets,
    'filters': filters,
    'functions': finalfunctions,
    'calcs': myCDS.calcs,
    "tree" : Tree['children'],
    "rules": rules
}

with open("CDSRules.json","w", encoding = "utf-8") as outfile:
    json.dump(CDSRules,outfile, indent=1)




