from cdsparser import grammar

Conditions = {'BASE': {}, 'COND': {}, 'SYNTH': {}, 'CALC': {} }
Calcs = {}
Functions = {}
Expressions = {}

class CDS:
    def __init__(self):
        self.synths=[]
        self.calcs = {}
        self.functions = []
        self.targets=[]
        self.messages = []
    def add_target(self,aTarget):
        self.targets.append(aTarget)
    def add_synth(self,synth):
        self.synths.append(synth)
    def add_calc(self,calc):
        self.calcs[calc.identifier] = calc.function.getId()
    def add_message(self,message):
        self.messages.append(message)
    def add_function(self,function):
        function.setId(len(self.functions))
        self.functions.append(function)
    def print(self):
        for calc in self.calcs:
            print(f"DEF {calc.toString()}")
        for synth in self.synths:
            print(f"DEF {synth.toString()}")
        for target in self.targets:
            target.print()
        #for message in self.messages:
        #    message.print()

class Target:
    def __init__(self,id):
        self.identifier = id
        self.folders=[]

    def add_folder(self,aFolder):
        self.folders.append(aFolder)

    def print(self):
        print (f"TARGET {self.identifier}")
        for folder in self.folders:
            folder.print()

class Folder:
    def __init__(self,id,label):
        self.identifier = "FOLDER:"+id
        self.label = label
        self.premise = None
        self.folders = []
        self.rules = []

    def add_premise(self,premise):
        self.premise = premise

    def add_folder(self,aFolder):
        self.folders.append(aFolder)

    def add_rule(self,aRule):
        self.rules.append(aRule)

    def print(self):
        print(f"{self.identifier} {self.label}")
        if self.premise:
            self.premise.print()
        for folder in self.folders:
            folder.print()
        for rule in self.rules:
            rule.print()
    def toString(self):
        return f"FOLDER {self.identifier}"


class Rule:
    def __init__(self,id,label,trigger, premise, action):
        self.identifier = "RULE:"+id
        self.label = label
        self.trigger = trigger
        self.premise = premise
        self.action = action
            
    def print(self):
        print (f"{self.identifier} {self.label}")
        self.premise.print()
        print (f"END {self.identifier}\n")
    def toString(self):
        return self.identifier

class Action:
    def __init__(self,action):
        self.action = action
        self.status = None
        self.age_min = None
        self.age_max = None
        self.delay_min = None
        self.delay_max = None
        self.delay_base = None
        self.messages = []
    def set_status(self, status):
        self.status = status
    def set_age(self,age_min,age_max):
        self.age_min = age_min
        self.age_max = age_max
    def set_delay(self, base, delay_min,delay_max):
        self.delay_base = base
        self.delay_min=delay_min
        self.delay_max=delay_max
    def add_message(self,message):
        self.messages.append(message)

class Premise:
    def __init__(self,operation):
        self.operation = operation
        self.expressions=[]
    def add_expression(self, anExpression):
        self.expressions.append(anExpression)
    def toString(self):
        if self.operation == None:
            return (f"{self.expressions[0].toString()}")
        else:
            str = f"{self.operation}\n"
            for expression in self.expressions:
                str += f"{expression.toString()}\n"
            return str[0:-1]
    def print(self):
        print(f"IF {self.toString()}")  

class Expression:
    def __init__(self, condition, operator, value):
        self.condition = condition
        self.operator = operator
        self.value = value
    def toString(self):
        return (f"{self.condition.getId()} {self.operator} {self.value}")

class Function:
    def __init__(self,operation):
        self.identifier = None
        self.premise = None
        self.operation = operation
        self.operands = []
    def add_operand(self,operand):
        self.operands.append(operand)
    def toString(self):
        operands = self.operands[0].toString()
        for operand in self.operands[1:]:
            operands += ","+operand.toString()
        return(f"{self.operation}({operands})")
    def setId(self,identifier):
        self.identifier = f'FUN:{identifier}'
    def getId(self):
        return self.identifier

class Calc:
    def __init__(self,id,label, function):
        self.identifier = id
        self.label = label
        self.function = function
    def toString(self):
        return f"CALC {self.identifier} {self.function.toString()}"

class Condition:
    def __init__(self, scope, identifier, label):
        self.scope = scope
        self.identifier = f"{scope}:{identifier}"
        self.label = label
        #Specific to synthetic conditions:
        self.premise = None
    def add_operation(self,operation):
        self.premise = Premise(operation)
    def add_expression(self, anExpression):
        self.premise.add_expression(anExpression)
    def toString(self):
        if self.label == None:
            return f"{self.identifier}"
        else:
            return f"{self.identifier} \"{self.label}\""
    def getId(self):
        return (self.identifier)

class Literal:
    def __init__(self,value,type):
        self.value = value
        self.type = type
    def toString(self):
        return self.getId()
    def getId(self):
            return(f'{self.value}')

class Message:
    def __init__(self, id, msgclass, audience, priority):
        self.id = id
        self.msgclass = msgclass
        self.audience = audience
        self.priority = priority
        self.texts = {}
    def add_text(self,language,text):
        self.texts[language] = text
    def print(self):
        print (f"MESSAGE {self.id} {self.msgclass} {self.audience} PRIO {self.priority}")
        for lang in self.texts:
            print(f"{self.texts[lang]}@{lang}")
        print(f"END MESSAGE {self.id}")

class Actions(object):

    def act_cds(self,input,start,end,elements):
        cds = CDS()
        for element in elements[0].elements:
            if isinstance(element,Target): cds.add_target(element)
            if isinstance(element,Message): cds.add_message(element)
        return cds

    def act_target(self,input,start,end,elements):
        target = Target(elements[0].text)
        for element in elements[1].elements:
            target.add_folder(element)
        return target

    def act_folder(self,input,start,end,elements):
        # FOLDER <0:identifier> <1:label?> <2:premise?> <3:(rule/folder)> END FOLDER <4:identifier>
        folder = Folder(elements[0].text, elements[1].text)

        for element in elements[3].elements:
            if isinstance(element,Folder): folder.add_folder(element)
            if isinstance(element,Rule): folder.add_rule(element)

        if isinstance(elements[2],Premise):
            folder.add_premise(elements[2])
        return folder

    def act_rule(self,input,start,end,elements):
        # rule => RULE <0:identifier> <1:label?> (WHEN <2:(RECOMMENDED/CONTRAINDICATED))? <3:premise> <4:action>
        if elements[2].text != '':
            trigger = elements[2].elements[0].text
        else:
            trigger = None
        identifier = elements[0].text
        label = '' if elements[1].text == '' else elements[1].elements[0].elements[0].text
        rule = Rule(identifier, label, trigger,elements[3],elements[4])
        return rule

    def act_synth(self,input, start,end,elements):
        # synth => SYNTH <0:identifier> <1:label?> IS <2:operation>
        # 2:operation => <0:(ANY OF/ALL OF)> <1:expression+>
        identifier = elements[0].text
        if identifier in Conditions['SYNTH']:
            synth = Conditions['SYNTH'][identifier]
        else:
            synth = Condition('SYNTH',identifier, elements[1].text)
            Conditions['SYNTH'][identifier] = synth
        synth.add_operation(elements[2].elements[0].text)
        for element in elements[2].elements[1].elements:
            synth.add_expression(element.elements[0])
        return synth

    def act_premise(self, input, start, end, elements):
        # premise => IF <0:(operation/expression)>
        # 0:operation =>  <0:(ANY OF/ALL OF)> <1:expression+>
        if isinstance(elements[0],Expression):
            premise = Premise(None)
            premise.add_expression(elements[0])
        else:
            premise = Premise(elements[0].elements[0].text)
            for expression in elements[0].elements[1].elements:
                premise.add_expression(expression.elements[0])
        return premise

    def act_action(self, input,start,end,elements):
        action = Action (elements[0].text)
        if elements[1].text != '':
            action.set_status(elements[1].elements[0].elements[0].text)
        if elements[2].text != '':
            age_param = elements[2].elements[0].elements[0]
            if type(age_param) == Literal:
                age_min= age_param
                age_max = None
            else:
                age_min = age_param.elements[0]
                age_max = age_param.elements[1]
            action.set_age(age_min,age_max  )
        if elements[3].text != '':
            delay_param=elements[3].elements[0].elements[0]
            if type(delay_param) == Literal:
                delay_min =delay_param
                delay_max = None
            else:
                delay_min = delay_param.elements[0]
                delay_max = delay_param.elements[1]
            action.set_delay(elements[3].elements[0].elements[1].identifier,delay_min,delay_max)
        if elements[4].text != '':
            for element in elements[4].elements[0].elements:
                action.add_message(element.elements[1].text)
        return action

    def act_function(self,input,start,end,elements):
        # funcall => <0:function> ( (<1:cond_or_function> ,)* <2:cond_or_function> )
        # 1:cond_or_function => <0:(condition/funcall)>
        # 2:cond_or_function => <0:(condition/funcall)>
        function = Function(elements[0].text)
        for operand in elements[1].elements:
            function.add_operand(operand.elements[0])
        function.add_operand(elements[2])
        function.identifier = function.toString()
        if function.identifier not in Functions:
            Functions[function.identifier] = function
        return Functions[function.identifier]

    def act_calc(self,input,start,end,elements):
        id = elements[0].text
        calc = Calc(id,elements[1].text, elements[2])
        Calcs[id] = calc
        return calc

    def act_condition(self,input,start,end,elements):
        scope = elements[0].text
        identifier = elements[1].text
        if elements[2].text!='':
            label = elements[2].elements[0].text
        else:
            label = None
        if identifier not in Conditions[scope]:
            Conditions[scope][identifier] = Condition(scope,identifier,label)
        return Conditions[scope][identifier]

    def add_comp_function(self,type,condition,operator,value1,value2):
        function = Function("COMP"+type)
        function.add_operand(condition)
        function.add_operand(Literal(operator,"string"))
        function.add_operand(value1)
        function.add_operand(value2)
        function.identifier = function.toString()
        if function.identifier not in Functions:
            Functions[function.identifier] = function
        return Functions[function.identifier]

    def act_expression(self,input,start,end,elements):
        # expression => <0:cond_or_func> <1:operator> <2:(interval/value)>
        condition = elements[0]
        operator = elements[1].text
        if type(elements[2]) == Literal:  # Simple value
            value1 = value2 = elements[2]
        else: # Interval
            value1 = elements[2].elements[0]
            value2 = elements[2].elements[1]
        if value1.type != "boolean":
            term = self.add_comp_function(value1.type,condition,operator,value1,value2)
            value = True
        else:
            term = condition
            value = value1.value
        id = f"{term.getId()}{value}"
        if id not in Expressions:
            Expressions[id] = Expression(term,'=',value)
        return Expressions[id]

    def act_number(self,input,start,end,elements):
        str=""
        for element in elements:
            str += element.text
        return Literal(eval(str),"number")

    def act_duration(self,input,start,end,elements):
        return Literal(elements[0].text+elements[1].text,"duration")

    def act_date(self,input,start,end,elements):
        return Literal(f"{elements[0].text}-{elements[1].text}-{elements[2].text}", "date")

    def act_string(self,input,start,end,elements):
        str = elements[0].text
        if str.lower() == 'true':
            val = True
        elif str.lower() == 'false':
            val = False
        else:
            return Literal(str,"string")
        return Literal(val,"boolean")

    def act_message(self,input,start,end,elements):
        # message => MESSAGE <0:identifier> <1:class> <2:audience> PRIO <3:prio> <4:localized message>+ END MESSAGE <5:identifier>
        # 4:localized message => <0:label> @ <1:language>
        message = Message(elements[0].text, elements[1].text, elements[2].text, int(elements[3].toString()))
        for element in elements[4].elements:
            message.add_text(element.elements[0].elements[1].text, element.elements[0].elements[0].elements[0].text)
        return message

def parse(data):
    myCDS =  grammar.parse(data,actions=Actions())

    for synth in Conditions['SYNTH']:
        Condition = Conditions['SYNTH'][synth]
        if Condition.premise is None:
            raise Exception(f"Synthetic condition {synth} not defined")
        myCDS.add_synth(Condition)
    for function in Functions:
        myCDS.add_function(Functions[function])
    for calc in Calcs:
        if Calcs[calc].function is None:
            raise Exception(f"Named calculation {calc} not defined")
        myCDS.add_calc(Calcs[calc])
    return myCDS
