import yaml,json, datetime
import sys, os, pathlib
import re
from dateutil.relativedelta import relativedelta

verbose = True

def funInterval(edate,Params):
    if Params[0] is None or Params[1] is None:
        return None
    else:
        return(Params[0]-Params[1])


def funHistory(edate,Params):
    Indexes = Patient['FilteredVaccines'][Params[0]]
    index = int(Params[1])
    if abs(index) > len(Indexes):
        return None

    if index != 0:
        if index > 0:
            index = index - 1
        Event = Patient['Vaccines'][Indexes[index]]

        match Params[2]:
            case 'date':
                return Event['date']
            case 'vaccine':
                return Event['product']
            case 'valences':
                return Vaccines[Event['product']]['Valences']
            case 'booster':
                return ('booster' in Event)
    else: # Index = 0 - Applies to all events.
        match Params[2]:
            case 'count':
                return len(Indexes)
            case 'vaccine':
                vaccines = []
                for i in Indexes:
                    vaccine = Patient['Vaccines'][i]
                    if vaccine not in vaccines:
                        vaccines.append(vaccine)
                return vaccines
            case 'valences':
                valences = []
                for i in Indexes:
                    for valence in Vaccines[Patient['Vaccines'][i]]['Valences']:
                        if valence not in valences:
                            valences.append(valence)
                return valences

def funCompNumber(edate,Params):
    term=Params[0]
    if term is None:
        return False
    operator=Params[1]
    value1=Params[2]
    value2=Params[3]
    match operator:
        case '=':
            return term == value1
        case '>=':
            return term >= value1
        case '>':
            return term > value1
        case '<=':
            return term <= value1
        case '<':
            return term < value1
        case 'in':
            return (value1 <= term <= value2)
        case _:
            raise Exception("Operator not supported yet")

def funCompDate(edate,Params):
    term=Params[0]
    if term is None:
        return False
    term = term+edate       # Revert to real dates
    operator=Params[1]
    value1=datetime.datetime.strptime(Params[2],'%Y-%m-%d').date()
    value2=datetime.datetime.strptime(Params[3],'%Y-%m-%d').date()
    match operator:
        case '=':
            return term == value1
        case '>=':
            return term >= value1
        case '>':
            return term > value1
        case '<=':
            return term <= value1
        case '<':
            return term < value1
        case 'in':
            return (value1 <= term <= value2)
        case _:
            raise Exception("Operator not supported yet")

timeunits = {'d':1, 'w':7, 'm':365.25/12, 'y':365.25}

def rangefromduration(duration):
    unit = timeunits[duration[-1]]
    value = eval(duration[0:-1])
    return {'min': datetime.timedelta(days=value*unit), 'max': datetime.timedelta(days=(value+1)*unit)}

def funCompDuration(edate,Params):
    if Params[0] is None:
        return False

    operator=Params[1]
    term = Params[0]
    value1 = rangefromduration(Params[2])['min']
    value2 = rangefromduration(Params[3])['max']

    match operator:
        case '=':
            return value1 <= term < value2
        case '>=':
            return term >= value1
        case '>':
            return term >= value2
        case '<=':
            return term <= value2
        case '<':
            return term < value1
        case 'in':
            return value1 <= term < value2
        case _:
            raise Exception("Operator not supported yet")


def funCompString(edate,Params):
    term=Params[0]
    if term is None:
        return False

    operator=Params[1]
    value1=Params[2]
    value2=Params[3]
    match operator:
        case '=':
            return term == value1
        case '>=':
            return term >= value1
        case '>':
            return term > value1
        case '<=':
            return term <= value1
        case '<':
            return term < value1
        case 'in':
            return (value1 <= term <= value2)
        case 'contains':
            return value1 in term
        case 'contains no':
            return value1 not in term
        case 'contains only':
            for element in term:
                if element == value1:
                    return False
            return True
        case _:
            raise Exception("Operator not supported yet")


Functions = {
    'INTERVAL': funInterval,
    'HIST': funHistory,
    'COMPnumber': funCompNumber,
    'COMPduration': funCompDuration,
    'COMPstring': funCompString,
    'COMPdate': funCompDate
}

def EvalFunction(Patient,edate,Function):
    operation = Rules['functions'][Function]['operation']
    operands = Rules['functions'][Function]['operands']
    Values = []
    for operand in operands:
        Values.append(EvalTerm(Patient,edate,operand))
    return Functions[operation](edate,Values)

def EvalTerm(Patient,edate,Term):
    if type(Term) is not str:      # Literal number
        return Term
    if Term in Results:
        return Results[Term]

    i = Term.find(':')
    if i == -1: # Literal string
        return Term

    scope = Term[:i]
    identifier = Term[i+1:]
    match scope:
        case 'COND':
            if identifier in Patient['Conditions']:
                result = Patient['Conditions'][identifier]
            else:
                result = None
        case 'FUN':
            result = EvalFunction(Patient,edate,Term)
        case 'CALC':
            result = EvalFunction(Patient,edate,Rules['calcs'][identifier])
        case 'BASE':
            if identifier == 'eval':
                result = edate
            else:
                result=Patient[identifier]

    if type(result) == datetime.date:
        # Convert absolute dates to elapsed time until evaluation date
        result = edate - result
    Results[Term] = result
    return result

def ExploreTree(Patient,edate,Node,depth):
    for key in Node:
        branch = "True" if EvalTerm(Patient,edate,key) else "False"
        if verbose: print (depth*"  "+f"Condition {key} is {branch}")
        for rule in Node[key][branch]["rules"]:
            ruleid = rule[0:rule.find("#")]
            Trigger = Rules['rules'][ruleid]['trigger']
            if Trigger is None and ruleid not in BaseActivatedRules:
                BaseActivatedRules.append(ruleid)
            elif ruleid not in ConditionalActivatedRules:
                ConditionalActivatedRules.append(ruleid)
            if verbose: print (depth*"  "+f"activate {ruleid}")

        ExploreTree(Patient,edate,Node[key][branch]["children"],depth+1)

max_age = datetime.timedelta (days = 50000)

def getDateMin(Patient, edate, rule):
    if rule['age_min'] is None:
        age_date_min = Patient['dob']
    else:
        age_date_min = Patient['dob']+rangefromduration(rule['age_min'])['min']

    delay_date_min = Patient['dob']
    if rule['delay_min'] :
        delay_base =EvalTerm(Patient,edate, rule['delay_base'])
        # En nombre de jours entre la base et la date d'évaluation
        if delay_base is not None:
            delay_date_min = edate-delay_base+rangefromduration(rule['delay_min'])['min']

    return max(delay_date_min, age_date_min)

def getDateMax(Patient, edate, rule):

    if rule['age_max'] is None:
        age_date_max = Patient['dob']+ max_age
    else:
        age_date_max = Patient['dob']+rangefromduration(rule['age_max'])['max']

    delay_date_max = Patient['dob']+ max_age
    if rule['delay_max']:
        delay_base = EvalTerm(Patient,edate, rule['delay_base'])
        if delay_base:
            delay_date_max = edate-delay_base+rangefromduration(rule['delay_max'])['max']
    return min(delay_date_max, age_date_max)

with open("CDSRules.json") as file:
    Rules = json.load(file)

with open("Vaccines.json") as f:
    Vaccines = json.load(f)

files = pathlib.Path('test cases').glob('*.yml')

for file in files:
    Pid = file.stem
    with open(file, encoding='utf-8') as data:
        Patient= yaml.safe_load(data)
    for edate in Patient['eval']:

        Results = {}
        BaseActivatedRules = []
        ConditionalActivatedRules = []

        if Patient['Conditions'] == None:
            Patient['Conditions'] = {}

        # Reorder the records by date
        if Patient['Vaccines'] is None:
            Sorted = []
        else:
            Sorted = sorted(Patient['Vaccines'],key = lambda event: event['date'])
        Patient['Vaccines'] = Sorted

        FilteredVaccines = {}
        for valence in Rules['filters']:
            FilteredVaccines[valence]=[]
            for i in range(len(Patient['Vaccines'])):
                if (Patient['Vaccines'][i]['date'] <= edate) and (
                        valence in Vaccines[Patient['Vaccines'][i]['product']]['valences']):
                    FilteredVaccines[valence].append(i)

        Patient['FilteredVaccines'] = FilteredVaccines

        ExploreTree(Patient,edate,Rules['tree'], 0)
        print (Pid)
        print (f"  Base {sorted(BaseActivatedRules)}")
        if len(ConditionalActivatedRules) > 0:
            print (f"  Under condition {sorted(ConditionalActivatedRules)}")

        ActionPriority = {
            'Exception' : 4,
            'Contraindicated' : 3,
            'Recommended' : 2,
            'Neutral' : 1
        }
        StatusPriority = {
            'COMPLETE' : 3,
            'DUE' : 2,
            'UNKNOWN' : 1
        }

        results = {}
        messages = []
        for target in Rules['targets']:
            results[target] = {
                'action': 'Neutral',
                'status': 'UNKNOWN',
                'date_min': Patient['dob'],
                'date_max': edate+max_age,
            }
        for ruleId in BaseActivatedRules:
            rule = Rules['rules'][ruleId]
            target = rule['disease']
            action = rule['action']
            status = rule['status'] or 'UNKNOWN'
            if ActionPriority[action] < ActionPriority[results[target]['action']]:
                continue
            date_min = getDateMin(Patient, edate, rule)
            date_max = getDateMax(Patient,edate, rule)
            if ActionPriority[action] > ActionPriority[results[target]['action']]:
                # Overwrite all previous rules
                results[target]['action'] = action
                results[target]['status'] = rule['status']
                results[target]['date_min'] = date_min
                results[target]['date_max'] = date_max
                messages = []
            else: # same priority
                if StatusPriority[status] > StatusPriority[results[target]['status']]:
                    results[target]['status'] = status
                if date_min > results[target]['date_min']:
                    results[target]['date_min'] = date_min
                if date_max < results[target]['date_max']:
                    results[target]['date_max'] = date_min
            for message in rule['messages']:
                if message not in messages:
                    messages.append(message)

            # Add here the processing of Conditional Rules, taking into account the action for the disease

        with open(f'results/{Pid}_{edate}.txt','w',encoding = 'utf-8') as outfile:
            print(f"Patient {Pid}",file = outfile)
            print(f"Born {Patient['dob']}",file = outfile)
            print(f"Evaluation on {edate}",file = outfile)
            for target in Rules['targets']:
                result = results[target]
                print(target.upper(),  file = outfile)
                print(f"  Action = {result['action']}, Status ={result['status']}",  file = outfile)
                if result['status'] == 'DUE':
                    print(f"To do between {result['date_min']} and {result['date_max']}",file=outfile)





