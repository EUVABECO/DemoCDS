# This file was generated from grammar.peg
# See https://canopy.jcoglan.com/ for documentation

from collections import defaultdict
import re


class TreeNode(object):
    def __init__(self, text, offset, elements):
        self.text = text
        self.offset = offset
        self.elements = elements

    def __iter__(self):
        for el in self.elements:
            yield el


class TreeNode1(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode1, self).__init__(text, offset, elements)
        self.value = elements[1]


class TreeNode2(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode2, self).__init__(text, offset, elements)
        self.scope = elements[0]
        self.identifier = elements[1]


class TreeNode3(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode3, self).__init__(text, offset, elements)
        self.label = elements[0]


class TreeNode4(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode4, self).__init__(text, offset, elements)
        self.function = elements[0]
        self.cond_or_func_or_value = elements[2]


class TreeNode5(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode5, self).__init__(text, offset, elements)
        self.cond_or_func_or_value = elements[0]


class TreeNode6(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode6, self).__init__(text, offset, elements)
        self.identifier = elements[0]
        self.operation = elements[2]


class TreeNode7(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode7, self).__init__(text, offset, elements)
        self.label = elements[0]


class TreeNode8(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode8, self).__init__(text, offset, elements)
        self.identifier = elements[0]
        self.funcall = elements[2]


class TreeNode9(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode9, self).__init__(text, offset, elements)
        self.label = elements[0]


class TreeNode10(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode10, self).__init__(text, offset, elements)
        self.expression = elements[0]


class TreeNode11(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode11, self).__init__(text, offset, elements)
        self.cond_or_func_or_value = elements[0]
        self.operator = elements[1]


class TreeNode12(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode12, self).__init__(text, offset, elements)
        self.identifier = elements[0]


class TreeNode13(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode13, self).__init__(text, offset, elements)
        self.id1 = elements[0]
        self.identifier = elements[4]
        self.id2 = elements[4]


class TreeNode14(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode14, self).__init__(text, offset, elements)
        self.identifier = elements[5]
        self.premise = elements[3]
        self.set_action = elements[4]


class TreeNode15(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode15, self).__init__(text, offset, elements)
        self.label = elements[0]


class TreeNode16(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode16, self).__init__(text, offset, elements)
        self.action = elements[0]


class TreeNode17(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode17, self).__init__(text, offset, elements)
        self.set_status = elements[0]


class TreeNode18(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode18, self).__init__(text, offset, elements)
        self.age_forecast = elements[0]


class TreeNode19(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode19, self).__init__(text, offset, elements)
        self.delay_forecast = elements[0]


class TreeNode20(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode20, self).__init__(text, offset, elements)
        self.identifier = elements[1]


class TreeNode21(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode21, self).__init__(text, offset, elements)
        self.status = elements[0]


class TreeNode22(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode22, self).__init__(text, offset, elements)
        self.condition = elements[1]


class TreeNode23(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode23, self).__init__(text, offset, elements)
        self.identifier = elements[6]
        self.message_class = elements[1]
        self.message_audience = elements[2]
        self.value = elements[3]


class TreeNode24(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode24, self).__init__(text, offset, elements)
        self.localized_message = elements[0]


class TreeNode25(TreeNode):
    def __init__(self, text, offset, elements):
        super(TreeNode25, self).__init__(text, offset, elements)
        self.label = elements[0]
        self.language = elements[1]


FAILURE = object()


class Grammar(object):
    REGEX_1 = re.compile('^[^\\n]')
    REGEX_2 = re.compile('^[\\s\\n]')
    REGEX_3 = re.compile('^[a-zA-Z0-9_\\-\\+/\\.]')
    REGEX_4 = re.compile('^[0-9]')
    REGEX_5 = re.compile('^[0-9]')
    REGEX_6 = re.compile('^[0-9 "."]')
    REGEX_7 = re.compile('^[0-9]')
    REGEX_8 = re.compile('^[0-9]')
    REGEX_9 = re.compile('^[0-9]')
    REGEX_10 = re.compile('^[0-9]')
    REGEX_11 = re.compile('^[a-zA-Z0-9\\-/]')
    REGEX_12 = re.compile('^[a-zA-Z0-9\\-/]')
    REGEX_13 = re.compile('^[^\\"]')

    def _read_cds(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['cds'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        index2 = self._offset
        address1 = self._read_ws()
        if address1 is FAILURE:
            address1 = TreeNode(self._input[index2:index2], index2, [])
            self._offset = index2
        if address1 is not FAILURE:
            address2 = FAILURE
            index3, elements1, address3 = self._offset, [], None
            while True:
                index4 = self._offset
                address3 = self._read_synth()
                if address3 is FAILURE:
                    self._offset = index4
                    address3 = self._read_calc()
                    if address3 is FAILURE:
                        self._offset = index4
                        address3 = self._read_target()
                        if address3 is FAILURE:
                            self._offset = index4
                            address3 = self._read_message()
                            if address3 is FAILURE:
                                self._offset = index4
                if address3 is not FAILURE:
                    elements1.append(address3)
                else:
                    break
            if len(elements1) >= 1:
                address2 = TreeNode(self._input[index3:self._offset], index3, elements1)
                self._offset = self._offset
            else:
                address2 = FAILURE
            if address2 is not FAILURE:
                elements0.append(address2)
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = self._actions.act_cds(self._input, index1, self._offset, elements0)
            self._offset = self._offset
        self._cache['cds'][index0] = (address0, self._offset)
        return address0

    def _read_comment(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['comment'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        chunk0, max0 = None, self._offset + 1
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 == '#':
            address1 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
            self._offset = self._offset + 1
        else:
            address1 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::comment', '"#"'))
        if address1 is not FAILURE:
            elements0.append(address1)
            address2 = FAILURE
            index2, elements1, address3 = self._offset, [], None
            while True:
                chunk1, max1 = None, self._offset + 1
                if max1 <= self._input_size:
                    chunk1 = self._input[self._offset:max1]
                if chunk1 is not None and Grammar.REGEX_1.search(chunk1):
                    address3 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                    self._offset = self._offset + 1
                else:
                    address3 = FAILURE
                    if self._offset > self._failure:
                        self._failure = self._offset
                        self._expected = []
                    if self._offset == self._failure:
                        self._expected.append(('CDS::comment', '[^\\n]'))
                if address3 is not FAILURE:
                    elements1.append(address3)
                else:
                    break
            if len(elements1) >= 0:
                address2 = TreeNode(self._input[index2:self._offset], index2, elements1)
                self._offset = self._offset
            else:
                address2 = FAILURE
            if address2 is not FAILURE:
                elements0.append(address2)
                address4 = FAILURE
                chunk2, max2 = None, self._offset + 1
                if max2 <= self._input_size:
                    chunk2 = self._input[self._offset:max2]
                if chunk2 == '\n':
                    address4 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                    self._offset = self._offset + 1
                else:
                    address4 = FAILURE
                    if self._offset > self._failure:
                        self._failure = self._offset
                        self._expected = []
                    if self._offset == self._failure:
                        self._expected.append(('CDS::comment', '"\\n"'))
                if address4 is not FAILURE:
                    elements0.append(address4)
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = TreeNode(self._input[index1:self._offset], index1, elements0)
            self._offset = self._offset
        self._cache['comment'][index0] = (address0, self._offset)
        return address0

    def _read_ws(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['ws'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0, address1 = self._offset, [], None
        while True:
            index2 = self._offset
            address1 = self._read_comment()
            if address1 is FAILURE:
                self._offset = index2
                chunk0, max0 = None, self._offset + 1
                if max0 <= self._input_size:
                    chunk0 = self._input[self._offset:max0]
                if chunk0 is not None and Grammar.REGEX_2.search(chunk0):
                    address1 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                    self._offset = self._offset + 1
                else:
                    address1 = FAILURE
                    if self._offset > self._failure:
                        self._failure = self._offset
                        self._expected = []
                    if self._offset == self._failure:
                        self._expected.append(('CDS::ws', '[\\s\\n]'))
                if address1 is FAILURE:
                    self._offset = index2
            if address1 is not FAILURE:
                elements0.append(address1)
            else:
                break
        if len(elements0) >= 1:
            address0 = TreeNode(self._input[index1:self._offset], index1, elements0)
            self._offset = self._offset
        else:
            address0 = FAILURE
        self._cache['ws'][index0] = (address0, self._offset)
        return address0

    def _read_identifier(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['identifier'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0, address1 = self._offset, [], None
        while True:
            chunk0, max0 = None, self._offset + 1
            if max0 <= self._input_size:
                chunk0 = self._input[self._offset:max0]
            if chunk0 is not None and Grammar.REGEX_3.search(chunk0):
                address1 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                self._offset = self._offset + 1
            else:
                address1 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::identifier', '[a-zA-Z0-9_\\-\\+/\\.]'))
            if address1 is not FAILURE:
                elements0.append(address1)
            else:
                break
        if len(elements0) >= 1:
            address0 = TreeNode(self._input[index1:self._offset], index1, elements0)
            self._offset = self._offset
        else:
            address0 = FAILURE
        self._cache['identifier'][index0] = (address0, self._offset)
        return address0

    def _read_value(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['value'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1 = self._offset
        address0 = self._read_durationvalue()
        if address0 is FAILURE:
            self._offset = index1
            address0 = self._read_datevalue()
            if address0 is FAILURE:
                self._offset = index1
                address0 = self._read_numvalue()
                if address0 is FAILURE:
                    self._offset = index1
                    address0 = self._read_strvalue()
                    if address0 is FAILURE:
                        self._offset = index1
        self._cache['value'][index0] = (address0, self._offset)
        return address0

    def _read_numvalue(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['numvalue'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        index2, elements1, address2 = self._offset, [], None
        while True:
            chunk0, max0 = None, self._offset + 1
            if max0 <= self._input_size:
                chunk0 = self._input[self._offset:max0]
            if chunk0 is not None and Grammar.REGEX_4.search(chunk0):
                address2 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                self._offset = self._offset + 1
            else:
                address2 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::numvalue', '[0-9]'))
            if address2 is not FAILURE:
                elements1.append(address2)
            else:
                break
        if len(elements1) >= 1:
            address1 = TreeNode(self._input[index2:self._offset], index2, elements1)
            self._offset = self._offset
        else:
            address1 = FAILURE
        if address1 is not FAILURE:
            elements0.append(address1)
            address3 = FAILURE
            index3 = self._offset
            index4, elements2 = self._offset, []
            address4 = FAILURE
            chunk1, max1 = None, self._offset + 1
            if max1 <= self._input_size:
                chunk1 = self._input[self._offset:max1]
            if chunk1 == '.':
                address4 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                self._offset = self._offset + 1
            else:
                address4 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::numvalue', '"."'))
            if address4 is not FAILURE:
                elements2.append(address4)
                address5 = FAILURE
                index5, elements3, address6 = self._offset, [], None
                while True:
                    chunk2, max2 = None, self._offset + 1
                    if max2 <= self._input_size:
                        chunk2 = self._input[self._offset:max2]
                    if chunk2 is not None and Grammar.REGEX_5.search(chunk2):
                        address6 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                        self._offset = self._offset + 1
                    else:
                        address6 = FAILURE
                        if self._offset > self._failure:
                            self._failure = self._offset
                            self._expected = []
                        if self._offset == self._failure:
                            self._expected.append(('CDS::numvalue', '[0-9]'))
                    if address6 is not FAILURE:
                        elements3.append(address6)
                    else:
                        break
                if len(elements3) >= 1:
                    address5 = TreeNode(self._input[index5:self._offset], index5, elements3)
                    self._offset = self._offset
                else:
                    address5 = FAILURE
                if address5 is not FAILURE:
                    elements2.append(address5)
                else:
                    elements2 = None
                    self._offset = index4
            else:
                elements2 = None
                self._offset = index4
            if elements2 is None:
                address3 = FAILURE
            else:
                address3 = TreeNode(self._input[index4:self._offset], index4, elements2)
                self._offset = self._offset
            if address3 is FAILURE:
                address3 = TreeNode(self._input[index3:index3], index3, [])
                self._offset = index3
            if address3 is not FAILURE:
                elements0.append(address3)
                address7 = FAILURE
                index6 = self._offset
                chunk3, max3 = None, self._offset + 1
                if max3 <= self._input_size:
                    chunk3 = self._input[self._offset:max3]
                if chunk3 is not None and Grammar.REGEX_6.search(chunk3):
                    address7 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                    self._offset = self._offset + 1
                else:
                    address7 = FAILURE
                    if self._offset > self._failure:
                        self._failure = self._offset
                        self._expected = []
                    if self._offset == self._failure:
                        self._expected.append(('CDS::numvalue', '[0-9 "."]'))
                self._offset = index6
                if address7 is FAILURE:
                    address7 = TreeNode(self._input[self._offset:self._offset], self._offset, [])
                    self._offset = self._offset
                else:
                    address7 = FAILURE
                if address7 is not FAILURE:
                    elements0.append(address7)
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = self._actions.act_number(self._input, index1, self._offset, elements0)
            self._offset = self._offset
        self._cache['numvalue'][index0] = (address0, self._offset)
        return address0

    def _read_durationvalue(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['durationvalue'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        index2, elements1, address2 = self._offset, [], None
        while True:
            chunk0, max0 = None, self._offset + 1
            if max0 <= self._input_size:
                chunk0 = self._input[self._offset:max0]
            if chunk0 is not None and Grammar.REGEX_7.search(chunk0):
                address2 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                self._offset = self._offset + 1
            else:
                address2 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::durationvalue', '[0-9]'))
            if address2 is not FAILURE:
                elements1.append(address2)
            else:
                break
        if len(elements1) >= 1:
            address1 = TreeNode(self._input[index2:self._offset], index2, elements1)
            self._offset = self._offset
        else:
            address1 = FAILURE
        if address1 is not FAILURE:
            elements0.append(address1)
            address3 = FAILURE
            index3 = self._offset
            chunk1, max1 = None, self._offset + 1
            if max1 <= self._input_size:
                chunk1 = self._input[self._offset:max1]
            if chunk1 == 'd':
                address3 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                self._offset = self._offset + 1
            else:
                address3 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::durationvalue', '"d"'))
            if address3 is FAILURE:
                self._offset = index3
                chunk2, max2 = None, self._offset + 1
                if max2 <= self._input_size:
                    chunk2 = self._input[self._offset:max2]
                if chunk2 == 'w':
                    address3 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                    self._offset = self._offset + 1
                else:
                    address3 = FAILURE
                    if self._offset > self._failure:
                        self._failure = self._offset
                        self._expected = []
                    if self._offset == self._failure:
                        self._expected.append(('CDS::durationvalue', '"w"'))
                if address3 is FAILURE:
                    self._offset = index3
                    chunk3, max3 = None, self._offset + 1
                    if max3 <= self._input_size:
                        chunk3 = self._input[self._offset:max3]
                    if chunk3 == 'm':
                        address3 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                        self._offset = self._offset + 1
                    else:
                        address3 = FAILURE
                        if self._offset > self._failure:
                            self._failure = self._offset
                            self._expected = []
                        if self._offset == self._failure:
                            self._expected.append(('CDS::durationvalue', '"m"'))
                    if address3 is FAILURE:
                        self._offset = index3
                        chunk4, max4 = None, self._offset + 1
                        if max4 <= self._input_size:
                            chunk4 = self._input[self._offset:max4]
                        if chunk4 == 'y':
                            address3 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                            self._offset = self._offset + 1
                        else:
                            address3 = FAILURE
                            if self._offset > self._failure:
                                self._failure = self._offset
                                self._expected = []
                            if self._offset == self._failure:
                                self._expected.append(('CDS::durationvalue', '"y"'))
                        if address3 is FAILURE:
                            self._offset = index3
            if address3 is not FAILURE:
                elements0.append(address3)
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = self._actions.act_duration(self._input, index1, self._offset, elements0)
            self._offset = self._offset
        self._cache['durationvalue'][index0] = (address0, self._offset)
        return address0

    def _read_datevalue(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['datevalue'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        index2, elements1, address2 = self._offset, [], None
        while True:
            chunk0, max0 = None, self._offset + 1
            if max0 <= self._input_size:
                chunk0 = self._input[self._offset:max0]
            if chunk0 is not None and Grammar.REGEX_8.search(chunk0):
                address2 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                self._offset = self._offset + 1
            else:
                address2 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::datevalue', '[0-9]'))
            if address2 is not FAILURE:
                elements1.append(address2)
            else:
                break
        if len(elements1) >= 1:
            address1 = TreeNode(self._input[index2:self._offset], index2, elements1)
            self._offset = self._offset
        else:
            address1 = FAILURE
        if address1 is not FAILURE:
            elements0.append(address1)
            address3 = FAILURE
            chunk1, max1 = None, self._offset + 1
            if max1 <= self._input_size:
                chunk1 = self._input[self._offset:max1]
            if chunk1 == '-':
                address3 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                self._offset = self._offset + 1
            else:
                address3 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::datevalue', '"-"'))
            if address3 is not FAILURE:
                address4 = FAILURE
                index3, elements2, address5 = self._offset, [], None
                while True:
                    chunk2, max2 = None, self._offset + 1
                    if max2 <= self._input_size:
                        chunk2 = self._input[self._offset:max2]
                    if chunk2 is not None and Grammar.REGEX_9.search(chunk2):
                        address5 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                        self._offset = self._offset + 1
                    else:
                        address5 = FAILURE
                        if self._offset > self._failure:
                            self._failure = self._offset
                            self._expected = []
                        if self._offset == self._failure:
                            self._expected.append(('CDS::datevalue', '[0-9]'))
                    if address5 is not FAILURE:
                        elements2.append(address5)
                    else:
                        break
                if len(elements2) >= 1:
                    address4 = TreeNode(self._input[index3:self._offset], index3, elements2)
                    self._offset = self._offset
                else:
                    address4 = FAILURE
                if address4 is not FAILURE:
                    elements0.append(address4)
                    address6 = FAILURE
                    chunk3, max3 = None, self._offset + 1
                    if max3 <= self._input_size:
                        chunk3 = self._input[self._offset:max3]
                    if chunk3 == '-':
                        address6 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                        self._offset = self._offset + 1
                    else:
                        address6 = FAILURE
                        if self._offset > self._failure:
                            self._failure = self._offset
                            self._expected = []
                        if self._offset == self._failure:
                            self._expected.append(('CDS::datevalue', '"-"'))
                    if address6 is not FAILURE:
                        address7 = FAILURE
                        index4, elements3, address8 = self._offset, [], None
                        while True:
                            chunk4, max4 = None, self._offset + 1
                            if max4 <= self._input_size:
                                chunk4 = self._input[self._offset:max4]
                            if chunk4 is not None and Grammar.REGEX_10.search(chunk4):
                                address8 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                                self._offset = self._offset + 1
                            else:
                                address8 = FAILURE
                                if self._offset > self._failure:
                                    self._failure = self._offset
                                    self._expected = []
                                if self._offset == self._failure:
                                    self._expected.append(('CDS::datevalue', '[0-9]'))
                            if address8 is not FAILURE:
                                elements3.append(address8)
                            else:
                                break
                        if len(elements3) >= 1:
                            address7 = TreeNode(self._input[index4:self._offset], index4, elements3)
                            self._offset = self._offset
                        else:
                            address7 = FAILURE
                        if address7 is not FAILURE:
                            elements0.append(address7)
                        else:
                            elements0 = None
                            self._offset = index1
                    else:
                        elements0 = None
                        self._offset = index1
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = self._actions.act_date(self._input, index1, self._offset, elements0)
            self._offset = self._offset
        self._cache['datevalue'][index0] = (address0, self._offset)
        return address0

    def _read_strvalue(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['strvalue'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        index2, elements1, address2 = self._offset, [], None
        while True:
            chunk0, max0 = None, self._offset + 1
            if max0 <= self._input_size:
                chunk0 = self._input[self._offset:max0]
            if chunk0 is not None and Grammar.REGEX_11.search(chunk0):
                address2 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                self._offset = self._offset + 1
            else:
                address2 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::strvalue', '[a-zA-Z0-9\\-/]'))
            if address2 is not FAILURE:
                elements1.append(address2)
            else:
                break
        if len(elements1) >= 1:
            address1 = TreeNode(self._input[index2:self._offset], index2, elements1)
            self._offset = self._offset
        else:
            address1 = FAILURE
        if address1 is not FAILURE:
            elements0.append(address1)
            address3 = FAILURE
            index3 = self._offset
            chunk1, max1 = None, self._offset + 1
            if max1 <= self._input_size:
                chunk1 = self._input[self._offset:max1]
            if chunk1 is not None and Grammar.REGEX_12.search(chunk1):
                address3 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                self._offset = self._offset + 1
            else:
                address3 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::strvalue', '[a-zA-Z0-9\\-/]'))
            self._offset = index3
            if address3 is FAILURE:
                address3 = TreeNode(self._input[self._offset:self._offset], self._offset, [])
                self._offset = self._offset
            else:
                address3 = FAILURE
            if address3 is not FAILURE:
                elements0.append(address3)
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = self._actions.act_string(self._input, index1, self._offset, elements0)
            self._offset = self._offset
        self._cache['strvalue'][index0] = (address0, self._offset)
        return address0

    def _read_interval(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['interval'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        address1 = self._read_value()
        if address1 is not FAILURE:
            elements0.append(address1)
            address2 = FAILURE
            chunk0, max0 = None, self._offset + 2
            if max0 <= self._input_size:
                chunk0 = self._input[self._offset:max0]
            if chunk0 == '..':
                address2 = TreeNode(self._input[self._offset:self._offset + 2], self._offset, [])
                self._offset = self._offset + 2
            else:
                address2 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::interval', '".."'))
            if address2 is not FAILURE:
                address3 = FAILURE
                address3 = self._read_value()
                if address3 is not FAILURE:
                    elements0.append(address3)
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = TreeNode1(self._input[index1:self._offset], index1, elements0)
            self._offset = self._offset
        self._cache['interval'][index0] = (address0, self._offset)
        return address0

    def _read_label(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['label'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        chunk0, max0 = None, self._offset + 1
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 == '"':
            address1 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
            self._offset = self._offset + 1
        else:
            address1 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::label', '"\\""'))
        if address1 is not FAILURE:
            address2 = FAILURE
            index2, elements1, address3 = self._offset, [], None
            while True:
                chunk1, max1 = None, self._offset + 1
                if max1 <= self._input_size:
                    chunk1 = self._input[self._offset:max1]
                if chunk1 is not None and Grammar.REGEX_13.search(chunk1):
                    address3 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                    self._offset = self._offset + 1
                else:
                    address3 = FAILURE
                    if self._offset > self._failure:
                        self._failure = self._offset
                        self._expected = []
                    if self._offset == self._failure:
                        self._expected.append(('CDS::label', '[^\\"]'))
                if address3 is not FAILURE:
                    elements1.append(address3)
                else:
                    break
            if len(elements1) >= 0:
                address2 = TreeNode(self._input[index2:self._offset], index2, elements1)
                self._offset = self._offset
            else:
                address2 = FAILURE
            if address2 is not FAILURE:
                elements0.append(address2)
                address4 = FAILURE
                chunk2, max2 = None, self._offset + 1
                if max2 <= self._input_size:
                    chunk2 = self._input[self._offset:max2]
                if chunk2 == '"':
                    address4 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                    self._offset = self._offset + 1
                else:
                    address4 = FAILURE
                    if self._offset > self._failure:
                        self._failure = self._offset
                        self._expected = []
                    if self._offset == self._failure:
                        self._expected.append(('CDS::label', '"\\""'))
                if address4 is not FAILURE:
                    pass
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = TreeNode(self._input[index1:self._offset], index1, elements0)
            self._offset = self._offset
        self._cache['label'][index0] = (address0, self._offset)
        return address0

    def _read_condition(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['condition'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        address1 = self._read_scope()
        if address1 is not FAILURE:
            elements0.append(address1)
            address2 = FAILURE
            chunk0, max0 = None, self._offset + 1
            if max0 <= self._input_size:
                chunk0 = self._input[self._offset:max0]
            if chunk0 == ':':
                address2 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                self._offset = self._offset + 1
            else:
                address2 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::condition', '":"'))
            if address2 is not FAILURE:
                address3 = FAILURE
                address3 = self._read_identifier()
                if address3 is not FAILURE:
                    elements0.append(address3)
                    address4 = FAILURE
                    index2 = self._offset
                    index3, elements1 = self._offset, []
                    address5 = FAILURE
                    address5 = self._read_ws()
                    if address5 is not FAILURE:
                        address6 = FAILURE
                        address6 = self._read_label()
                        if address6 is not FAILURE:
                            elements1.append(address6)
                        else:
                            elements1 = None
                            self._offset = index3
                    else:
                        elements1 = None
                        self._offset = index3
                    if elements1 is None:
                        address4 = FAILURE
                    else:
                        address4 = TreeNode3(self._input[index3:self._offset], index3, elements1)
                        self._offset = self._offset
                    if address4 is FAILURE:
                        address4 = TreeNode(self._input[index2:index2], index2, [])
                        self._offset = index2
                    if address4 is not FAILURE:
                        elements0.append(address4)
                    else:
                        elements0 = None
                        self._offset = index1
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = self._actions.act_condition(self._input, index1, self._offset, elements0)
            self._offset = self._offset
        self._cache['condition'][index0] = (address0, self._offset)
        return address0

    def _read_scope(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['scope'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1 = self._offset
        chunk0, max0 = None, self._offset + 4
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 is not None and chunk0.lower() == 'BASE'.lower():
            address0 = TreeNode(self._input[self._offset:self._offset + 4], self._offset, [])
            self._offset = self._offset + 4
        else:
            address0 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::scope', '`BASE`'))
        if address0 is FAILURE:
            self._offset = index1
            chunk1, max1 = None, self._offset + 4
            if max1 <= self._input_size:
                chunk1 = self._input[self._offset:max1]
            if chunk1 is not None and chunk1.lower() == 'COND'.lower():
                address0 = TreeNode(self._input[self._offset:self._offset + 4], self._offset, [])
                self._offset = self._offset + 4
            else:
                address0 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::scope', '`COND`'))
            if address0 is FAILURE:
                self._offset = index1
                chunk2, max2 = None, self._offset + 5
                if max2 <= self._input_size:
                    chunk2 = self._input[self._offset:max2]
                if chunk2 is not None and chunk2.lower() == 'SYNTH'.lower():
                    address0 = TreeNode(self._input[self._offset:self._offset + 5], self._offset, [])
                    self._offset = self._offset + 5
                else:
                    address0 = FAILURE
                    if self._offset > self._failure:
                        self._failure = self._offset
                        self._expected = []
                    if self._offset == self._failure:
                        self._expected.append(('CDS::scope', '`SYNTH`'))
                if address0 is FAILURE:
                    self._offset = index1
                    chunk3, max3 = None, self._offset + 4
                    if max3 <= self._input_size:
                        chunk3 = self._input[self._offset:max3]
                    if chunk3 is not None and chunk3.lower() == 'CALC'.lower():
                        address0 = TreeNode(self._input[self._offset:self._offset + 4], self._offset, [])
                        self._offset = self._offset + 4
                    else:
                        address0 = FAILURE
                        if self._offset > self._failure:
                            self._failure = self._offset
                            self._expected = []
                        if self._offset == self._failure:
                            self._expected.append(('CDS::scope', '`CALC`'))
                    if address0 is FAILURE:
                        self._offset = index1
        self._cache['scope'][index0] = (address0, self._offset)
        return address0

    def _read_cond_or_func_or_value(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['cond_or_func_or_value'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1 = self._offset
        address0 = self._read_condition()
        if address0 is FAILURE:
            self._offset = index1
            address0 = self._read_funcall()
            if address0 is FAILURE:
                self._offset = index1
                address0 = self._read_value()
                if address0 is FAILURE:
                    self._offset = index1
        self._cache['cond_or_func_or_value'][index0] = (address0, self._offset)
        return address0

    def _read_funcall(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['funcall'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        address1 = self._read_function()
        if address1 is not FAILURE:
            elements0.append(address1)
            address2 = FAILURE
            index2 = self._offset
            address2 = self._read_ws()
            if address2 is FAILURE:
                address2 = TreeNode(self._input[index2:index2], index2, [])
                self._offset = index2
            if address2 is not FAILURE:
                address3 = FAILURE
                chunk0, max0 = None, self._offset + 1
                if max0 <= self._input_size:
                    chunk0 = self._input[self._offset:max0]
                if chunk0 is not None and chunk0.lower() == '('.lower():
                    address3 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                    self._offset = self._offset + 1
                else:
                    address3 = FAILURE
                    if self._offset > self._failure:
                        self._failure = self._offset
                        self._expected = []
                    if self._offset == self._failure:
                        self._expected.append(('CDS::funcall', '`(`'))
                if address3 is not FAILURE:
                    address4 = FAILURE
                    index3 = self._offset
                    address4 = self._read_ws()
                    if address4 is FAILURE:
                        address4 = TreeNode(self._input[index3:index3], index3, [])
                        self._offset = index3
                    if address4 is not FAILURE:
                        address5 = FAILURE
                        index4, elements1, address6 = self._offset, [], None
                        while True:
                            index5, elements2 = self._offset, []
                            address7 = FAILURE
                            address7 = self._read_cond_or_func_or_value()
                            if address7 is not FAILURE:
                                elements2.append(address7)
                                address8 = FAILURE
                                index6 = self._offset
                                address8 = self._read_ws()
                                if address8 is FAILURE:
                                    address8 = TreeNode(self._input[index6:index6], index6, [])
                                    self._offset = index6
                                if address8 is not FAILURE:
                                    address9 = FAILURE
                                    chunk1, max1 = None, self._offset + 1
                                    if max1 <= self._input_size:
                                        chunk1 = self._input[self._offset:max1]
                                    if chunk1 is not None and chunk1.lower() == ','.lower():
                                        address9 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                                        self._offset = self._offset + 1
                                    else:
                                        address9 = FAILURE
                                        if self._offset > self._failure:
                                            self._failure = self._offset
                                            self._expected = []
                                        if self._offset == self._failure:
                                            self._expected.append(('CDS::funcall', '`,`'))
                                    if address9 is not FAILURE:
                                        address10 = FAILURE
                                        index7 = self._offset
                                        address10 = self._read_ws()
                                        if address10 is FAILURE:
                                            address10 = TreeNode(self._input[index7:index7], index7, [])
                                            self._offset = index7
                                        if address10 is not FAILURE:
                                            pass
                                        else:
                                            elements2 = None
                                            self._offset = index5
                                    else:
                                        elements2 = None
                                        self._offset = index5
                                else:
                                    elements2 = None
                                    self._offset = index5
                            else:
                                elements2 = None
                                self._offset = index5
                            if elements2 is None:
                                address6 = FAILURE
                            else:
                                address6 = TreeNode5(self._input[index5:self._offset], index5, elements2)
                                self._offset = self._offset
                            if address6 is not FAILURE:
                                elements1.append(address6)
                            else:
                                break
                        if len(elements1) >= 0:
                            address5 = TreeNode(self._input[index4:self._offset], index4, elements1)
                            self._offset = self._offset
                        else:
                            address5 = FAILURE
                        if address5 is not FAILURE:
                            elements0.append(address5)
                            address11 = FAILURE
                            address11 = self._read_cond_or_func_or_value()
                            if address11 is not FAILURE:
                                elements0.append(address11)
                                address12 = FAILURE
                                index8 = self._offset
                                address12 = self._read_ws()
                                if address12 is FAILURE:
                                    address12 = TreeNode(self._input[index8:index8], index8, [])
                                    self._offset = index8
                                if address12 is not FAILURE:
                                    address13 = FAILURE
                                    chunk2, max2 = None, self._offset + 1
                                    if max2 <= self._input_size:
                                        chunk2 = self._input[self._offset:max2]
                                    if chunk2 is not None and chunk2.lower() == ')'.lower():
                                        address13 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                                        self._offset = self._offset + 1
                                    else:
                                        address13 = FAILURE
                                        if self._offset > self._failure:
                                            self._failure = self._offset
                                            self._expected = []
                                        if self._offset == self._failure:
                                            self._expected.append(('CDS::funcall', '`)`'))
                                    if address13 is not FAILURE:
                                        pass
                                    else:
                                        elements0 = None
                                        self._offset = index1
                                else:
                                    elements0 = None
                                    self._offset = index1
                            else:
                                elements0 = None
                                self._offset = index1
                        else:
                            elements0 = None
                            self._offset = index1
                    else:
                        elements0 = None
                        self._offset = index1
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = self._actions.act_function(self._input, index1, self._offset, elements0)
            self._offset = self._offset
        self._cache['funcall'][index0] = (address0, self._offset)
        return address0

    def _read_function(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['function'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1 = self._offset
        chunk0, max0 = None, self._offset + 8
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 is not None and chunk0.lower() == 'INTERVAL'.lower():
            address0 = TreeNode(self._input[self._offset:self._offset + 8], self._offset, [])
            self._offset = self._offset + 8
        else:
            address0 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::function', '`INTERVAL`'))
        if address0 is FAILURE:
            self._offset = index1
            chunk1, max1 = None, self._offset + 3
            if max1 <= self._input_size:
                chunk1 = self._input[self._offset:max1]
            if chunk1 is not None and chunk1.lower() == 'ADD'.lower():
                address0 = TreeNode(self._input[self._offset:self._offset + 3], self._offset, [])
                self._offset = self._offset + 3
            else:
                address0 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::function', '`ADD`'))
            if address0 is FAILURE:
                self._offset = index1
                chunk2, max2 = None, self._offset + 3
                if max2 <= self._input_size:
                    chunk2 = self._input[self._offset:max2]
                if chunk2 is not None and chunk2.lower() == 'SUB'.lower():
                    address0 = TreeNode(self._input[self._offset:self._offset + 3], self._offset, [])
                    self._offset = self._offset + 3
                else:
                    address0 = FAILURE
                    if self._offset > self._failure:
                        self._failure = self._offset
                        self._expected = []
                    if self._offset == self._failure:
                        self._expected.append(('CDS::function', '`SUB`'))
                if address0 is FAILURE:
                    self._offset = index1
                    chunk3, max3 = None, self._offset + 3
                    if max3 <= self._input_size:
                        chunk3 = self._input[self._offset:max3]
                    if chunk3 is not None and chunk3.lower() == 'MUL'.lower():
                        address0 = TreeNode(self._input[self._offset:self._offset + 3], self._offset, [])
                        self._offset = self._offset + 3
                    else:
                        address0 = FAILURE
                        if self._offset > self._failure:
                            self._failure = self._offset
                            self._expected = []
                        if self._offset == self._failure:
                            self._expected.append(('CDS::function', '`MUL`'))
                    if address0 is FAILURE:
                        self._offset = index1
                        chunk4, max4 = None, self._offset + 3
                        if max4 <= self._input_size:
                            chunk4 = self._input[self._offset:max4]
                        if chunk4 is not None and chunk4.lower() == 'DIV'.lower():
                            address0 = TreeNode(self._input[self._offset:self._offset + 3], self._offset, [])
                            self._offset = self._offset + 3
                        else:
                            address0 = FAILURE
                            if self._offset > self._failure:
                                self._failure = self._offset
                                self._expected = []
                            if self._offset == self._failure:
                                self._expected.append(('CDS::function', '`DIV`'))
                        if address0 is FAILURE:
                            self._offset = index1
                            chunk5, max5 = None, self._offset + 4
                            if max5 <= self._input_size:
                                chunk5 = self._input[self._offset:max5]
                            if chunk5 is not None and chunk5.lower() == 'HIST'.lower():
                                address0 = TreeNode(self._input[self._offset:self._offset + 4], self._offset, [])
                                self._offset = self._offset + 4
                            else:
                                address0 = FAILURE
                                if self._offset > self._failure:
                                    self._failure = self._offset
                                    self._expected = []
                                if self._offset == self._failure:
                                    self._expected.append(('CDS::function', '`HIST`'))
                            if address0 is FAILURE:
                                self._offset = index1
        self._cache['function'][index0] = (address0, self._offset)
        return address0

    def _read_synth(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['synth'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        chunk0, max0 = None, self._offset + 5
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 is not None and chunk0.lower() == 'SYNTH'.lower():
            address1 = TreeNode(self._input[self._offset:self._offset + 5], self._offset, [])
            self._offset = self._offset + 5
        else:
            address1 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::synth', '`SYNTH`'))
        if address1 is not FAILURE:
            address2 = FAILURE
            address2 = self._read_ws()
            if address2 is not FAILURE:
                address3 = FAILURE
                address3 = self._read_identifier()
                if address3 is not FAILURE:
                    elements0.append(address3)
                    address4 = FAILURE
                    address4 = self._read_ws()
                    if address4 is not FAILURE:
                        address5 = FAILURE
                        index2 = self._offset
                        index3, elements1 = self._offset, []
                        address6 = FAILURE
                        address6 = self._read_label()
                        if address6 is not FAILURE:
                            elements1.append(address6)
                            address7 = FAILURE
                            address7 = self._read_ws()
                            if address7 is not FAILURE:
                                pass
                            else:
                                elements1 = None
                                self._offset = index3
                        else:
                            elements1 = None
                            self._offset = index3
                        if elements1 is None:
                            address5 = FAILURE
                        else:
                            address5 = TreeNode7(self._input[index3:self._offset], index3, elements1)
                            self._offset = self._offset
                        if address5 is FAILURE:
                            address5 = TreeNode(self._input[index2:index2], index2, [])
                            self._offset = index2
                        if address5 is not FAILURE:
                            elements0.append(address5)
                            address8 = FAILURE
                            chunk1, max1 = None, self._offset + 2
                            if max1 <= self._input_size:
                                chunk1 = self._input[self._offset:max1]
                            if chunk1 is not None and chunk1.lower() == 'IS'.lower():
                                address8 = TreeNode(self._input[self._offset:self._offset + 2], self._offset, [])
                                self._offset = self._offset + 2
                            else:
                                address8 = FAILURE
                                if self._offset > self._failure:
                                    self._failure = self._offset
                                    self._expected = []
                                if self._offset == self._failure:
                                    self._expected.append(('CDS::synth', '`IS`'))
                            if address8 is not FAILURE:
                                address9 = FAILURE
                                address9 = self._read_ws()
                                if address9 is not FAILURE:
                                    address10 = FAILURE
                                    address10 = self._read_operation()
                                    if address10 is not FAILURE:
                                        elements0.append(address10)
                                        address11 = FAILURE
                                        address11 = self._read_ws()
                                        if address11 is not FAILURE:
                                            pass
                                        else:
                                            elements0 = None
                                            self._offset = index1
                                    else:
                                        elements0 = None
                                        self._offset = index1
                                else:
                                    elements0 = None
                                    self._offset = index1
                            else:
                                elements0 = None
                                self._offset = index1
                        else:
                            elements0 = None
                            self._offset = index1
                    else:
                        elements0 = None
                        self._offset = index1
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = self._actions.act_synth(self._input, index1, self._offset, elements0)
            self._offset = self._offset
        self._cache['synth'][index0] = (address0, self._offset)
        return address0

    def _read_calc(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['calc'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        chunk0, max0 = None, self._offset + 4
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 is not None and chunk0.lower() == 'CALC'.lower():
            address1 = TreeNode(self._input[self._offset:self._offset + 4], self._offset, [])
            self._offset = self._offset + 4
        else:
            address1 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::calc', '`CALC`'))
        if address1 is not FAILURE:
            address2 = FAILURE
            address2 = self._read_ws()
            if address2 is not FAILURE:
                address3 = FAILURE
                address3 = self._read_identifier()
                if address3 is not FAILURE:
                    elements0.append(address3)
                    address4 = FAILURE
                    address4 = self._read_ws()
                    if address4 is not FAILURE:
                        address5 = FAILURE
                        index2 = self._offset
                        index3, elements1 = self._offset, []
                        address6 = FAILURE
                        address6 = self._read_label()
                        if address6 is not FAILURE:
                            elements1.append(address6)
                            address7 = FAILURE
                            address7 = self._read_ws()
                            if address7 is not FAILURE:
                                pass
                            else:
                                elements1 = None
                                self._offset = index3
                        else:
                            elements1 = None
                            self._offset = index3
                        if elements1 is None:
                            address5 = FAILURE
                        else:
                            address5 = TreeNode9(self._input[index3:self._offset], index3, elements1)
                            self._offset = self._offset
                        if address5 is FAILURE:
                            address5 = TreeNode(self._input[index2:index2], index2, [])
                            self._offset = index2
                        if address5 is not FAILURE:
                            elements0.append(address5)
                            address8 = FAILURE
                            chunk1, max1 = None, self._offset + 2
                            if max1 <= self._input_size:
                                chunk1 = self._input[self._offset:max1]
                            if chunk1 is not None and chunk1.lower() == 'IS'.lower():
                                address8 = TreeNode(self._input[self._offset:self._offset + 2], self._offset, [])
                                self._offset = self._offset + 2
                            else:
                                address8 = FAILURE
                                if self._offset > self._failure:
                                    self._failure = self._offset
                                    self._expected = []
                                if self._offset == self._failure:
                                    self._expected.append(('CDS::calc', '`IS`'))
                            if address8 is not FAILURE:
                                address9 = FAILURE
                                address9 = self._read_ws()
                                if address9 is not FAILURE:
                                    address10 = FAILURE
                                    address10 = self._read_funcall()
                                    if address10 is not FAILURE:
                                        elements0.append(address10)
                                        address11 = FAILURE
                                        address11 = self._read_ws()
                                        if address11 is not FAILURE:
                                            pass
                                        else:
                                            elements0 = None
                                            self._offset = index1
                                    else:
                                        elements0 = None
                                        self._offset = index1
                                else:
                                    elements0 = None
                                    self._offset = index1
                            else:
                                elements0 = None
                                self._offset = index1
                        else:
                            elements0 = None
                            self._offset = index1
                    else:
                        elements0 = None
                        self._offset = index1
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = self._actions.act_calc(self._input, index1, self._offset, elements0)
            self._offset = self._offset
        self._cache['calc'][index0] = (address0, self._offset)
        return address0

    def _read_premise(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['premise'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        chunk0, max0 = None, self._offset + 2
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 is not None and chunk0.lower() == 'IF'.lower():
            address1 = TreeNode(self._input[self._offset:self._offset + 2], self._offset, [])
            self._offset = self._offset + 2
        else:
            address1 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::premise', '`IF`'))
        if address1 is not FAILURE:
            address2 = FAILURE
            address2 = self._read_ws()
            if address2 is not FAILURE:
                address3 = FAILURE
                index2 = self._offset
                address3 = self._read_operation()
                if address3 is FAILURE:
                    self._offset = index2
                    address3 = self._read_expression()
                    if address3 is FAILURE:
                        self._offset = index2
                if address3 is not FAILURE:
                    elements0.append(address3)
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = self._actions.act_premise(self._input, index1, self._offset, elements0)
            self._offset = self._offset
        self._cache['premise'][index0] = (address0, self._offset)
        return address0

    def _read_operation(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['operation'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        index2 = self._offset
        chunk0, max0 = None, self._offset + 6
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 is not None and chunk0.lower() == 'ANY OF'.lower():
            address1 = TreeNode(self._input[self._offset:self._offset + 6], self._offset, [])
            self._offset = self._offset + 6
        else:
            address1 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::operation', '`ANY OF`'))
        if address1 is FAILURE:
            self._offset = index2
            chunk1, max1 = None, self._offset + 6
            if max1 <= self._input_size:
                chunk1 = self._input[self._offset:max1]
            if chunk1 is not None and chunk1.lower() == 'ALL OF'.lower():
                address1 = TreeNode(self._input[self._offset:self._offset + 6], self._offset, [])
                self._offset = self._offset + 6
            else:
                address1 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::operation', '`ALL OF`'))
            if address1 is FAILURE:
                self._offset = index2
        if address1 is not FAILURE:
            elements0.append(address1)
            address2 = FAILURE
            index3, elements1, address3 = self._offset, [], None
            while True:
                index4, elements2 = self._offset, []
                address4 = FAILURE
                address4 = self._read_ws()
                if address4 is not FAILURE:
                    address5 = FAILURE
                    address5 = self._read_expression()
                    if address5 is not FAILURE:
                        elements2.append(address5)
                    else:
                        elements2 = None
                        self._offset = index4
                else:
                    elements2 = None
                    self._offset = index4
                if elements2 is None:
                    address3 = FAILURE
                else:
                    address3 = TreeNode10(self._input[index4:self._offset], index4, elements2)
                    self._offset = self._offset
                if address3 is not FAILURE:
                    elements1.append(address3)
                else:
                    break
            if len(elements1) >= 1:
                address2 = TreeNode(self._input[index3:self._offset], index3, elements1)
                self._offset = self._offset
            else:
                address2 = FAILURE
            if address2 is not FAILURE:
                elements0.append(address2)
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = TreeNode(self._input[index1:self._offset], index1, elements0)
            self._offset = self._offset
        self._cache['operation'][index0] = (address0, self._offset)
        return address0

    def _read_expression(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['expression'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        address1 = self._read_cond_or_func_or_value()
        if address1 is not FAILURE:
            elements0.append(address1)
            address2 = FAILURE
            index2 = self._offset
            address2 = self._read_ws()
            if address2 is FAILURE:
                address2 = TreeNode(self._input[index2:index2], index2, [])
                self._offset = index2
            if address2 is not FAILURE:
                address3 = FAILURE
                address3 = self._read_operator()
                if address3 is not FAILURE:
                    elements0.append(address3)
                    address4 = FAILURE
                    index3 = self._offset
                    address4 = self._read_ws()
                    if address4 is FAILURE:
                        address4 = TreeNode(self._input[index3:index3], index3, [])
                        self._offset = index3
                    if address4 is not FAILURE:
                        address5 = FAILURE
                        index4 = self._offset
                        address5 = self._read_interval()
                        if address5 is FAILURE:
                            self._offset = index4
                            address5 = self._read_value()
                            if address5 is FAILURE:
                                self._offset = index4
                        if address5 is not FAILURE:
                            elements0.append(address5)
                        else:
                            elements0 = None
                            self._offset = index1
                    else:
                        elements0 = None
                        self._offset = index1
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = self._actions.act_expression(self._input, index1, self._offset, elements0)
            self._offset = self._offset
        self._cache['expression'][index0] = (address0, self._offset)
        return address0

    def _read_operator(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['operator'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1 = self._offset
        chunk0, max0 = None, self._offset + 1
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 == '=':
            address0 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
            self._offset = self._offset + 1
        else:
            address0 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::operator', '"="'))
        if address0 is FAILURE:
            self._offset = index1
            chunk1, max1 = None, self._offset + 2
            if max1 <= self._input_size:
                chunk1 = self._input[self._offset:max1]
            if chunk1 == '!=':
                address0 = TreeNode(self._input[self._offset:self._offset + 2], self._offset, [])
                self._offset = self._offset + 2
            else:
                address0 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::operator', '"!="'))
            if address0 is FAILURE:
                self._offset = index1
                chunk2, max2 = None, self._offset + 2
                if max2 <= self._input_size:
                    chunk2 = self._input[self._offset:max2]
                if chunk2 == '>=':
                    address0 = TreeNode(self._input[self._offset:self._offset + 2], self._offset, [])
                    self._offset = self._offset + 2
                else:
                    address0 = FAILURE
                    if self._offset > self._failure:
                        self._failure = self._offset
                        self._expected = []
                    if self._offset == self._failure:
                        self._expected.append(('CDS::operator', '">="'))
                if address0 is FAILURE:
                    self._offset = index1
                    chunk3, max3 = None, self._offset + 2
                    if max3 <= self._input_size:
                        chunk3 = self._input[self._offset:max3]
                    if chunk3 == '<=':
                        address0 = TreeNode(self._input[self._offset:self._offset + 2], self._offset, [])
                        self._offset = self._offset + 2
                    else:
                        address0 = FAILURE
                        if self._offset > self._failure:
                            self._failure = self._offset
                            self._expected = []
                        if self._offset == self._failure:
                            self._expected.append(('CDS::operator', '"<="'))
                    if address0 is FAILURE:
                        self._offset = index1
                        chunk4, max4 = None, self._offset + 1
                        if max4 <= self._input_size:
                            chunk4 = self._input[self._offset:max4]
                        if chunk4 == '>':
                            address0 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                            self._offset = self._offset + 1
                        else:
                            address0 = FAILURE
                            if self._offset > self._failure:
                                self._failure = self._offset
                                self._expected = []
                            if self._offset == self._failure:
                                self._expected.append(('CDS::operator', '">"'))
                        if address0 is FAILURE:
                            self._offset = index1
                            chunk5, max5 = None, self._offset + 1
                            if max5 <= self._input_size:
                                chunk5 = self._input[self._offset:max5]
                            if chunk5 == '<':
                                address0 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                                self._offset = self._offset + 1
                            else:
                                address0 = FAILURE
                                if self._offset > self._failure:
                                    self._failure = self._offset
                                    self._expected = []
                                if self._offset == self._failure:
                                    self._expected.append(('CDS::operator', '"<"'))
                            if address0 is FAILURE:
                                self._offset = index1
                                chunk6, max6 = None, self._offset + 2
                                if max6 <= self._input_size:
                                    chunk6 = self._input[self._offset:max6]
                                if chunk6 == 'in':
                                    address0 = TreeNode(self._input[self._offset:self._offset + 2], self._offset, [])
                                    self._offset = self._offset + 2
                                else:
                                    address0 = FAILURE
                                    if self._offset > self._failure:
                                        self._failure = self._offset
                                        self._expected = []
                                    if self._offset == self._failure:
                                        self._expected.append(('CDS::operator', '"in"'))
                                if address0 is FAILURE:
                                    self._offset = index1
                                    chunk7, max7 = None, self._offset + 11
                                    if max7 <= self._input_size:
                                        chunk7 = self._input[self._offset:max7]
                                    if chunk7 == 'contains no':
                                        address0 = TreeNode(self._input[self._offset:self._offset + 11], self._offset, [])
                                        self._offset = self._offset + 11
                                    else:
                                        address0 = FAILURE
                                        if self._offset > self._failure:
                                            self._failure = self._offset
                                            self._expected = []
                                        if self._offset == self._failure:
                                            self._expected.append(('CDS::operator', '"contains no"'))
                                    if address0 is FAILURE:
                                        self._offset = index1
                                        chunk8, max8 = None, self._offset + 13
                                        if max8 <= self._input_size:
                                            chunk8 = self._input[self._offset:max8]
                                        if chunk8 == 'contains only':
                                            address0 = TreeNode(self._input[self._offset:self._offset + 13], self._offset, [])
                                            self._offset = self._offset + 13
                                        else:
                                            address0 = FAILURE
                                            if self._offset > self._failure:
                                                self._failure = self._offset
                                                self._expected = []
                                            if self._offset == self._failure:
                                                self._expected.append(('CDS::operator', '"contains only"'))
                                        if address0 is FAILURE:
                                            self._offset = index1
                                            chunk9, max9 = None, self._offset + 8
                                            if max9 <= self._input_size:
                                                chunk9 = self._input[self._offset:max9]
                                            if chunk9 == 'contains':
                                                address0 = TreeNode(self._input[self._offset:self._offset + 8], self._offset, [])
                                                self._offset = self._offset + 8
                                            else:
                                                address0 = FAILURE
                                                if self._offset > self._failure:
                                                    self._failure = self._offset
                                                    self._expected = []
                                                if self._offset == self._failure:
                                                    self._expected.append(('CDS::operator', '"contains"'))
                                            if address0 is FAILURE:
                                                self._offset = index1
        self._cache['operator'][index0] = (address0, self._offset)
        return address0

    def _read_target(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['target'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        chunk0, max0 = None, self._offset + 6
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 is not None and chunk0.lower() == 'TARGET'.lower():
            address1 = TreeNode(self._input[self._offset:self._offset + 6], self._offset, [])
            self._offset = self._offset + 6
        else:
            address1 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::target', '`TARGET`'))
        if address1 is not FAILURE:
            address2 = FAILURE
            address2 = self._read_ws()
            if address2 is not FAILURE:
                address3 = FAILURE
                address3 = self._read_identifier()
                if address3 is not FAILURE:
                    elements0.append(address3)
                    address4 = FAILURE
                    address4 = self._read_ws()
                    if address4 is not FAILURE:
                        address5 = FAILURE
                        index2, elements1, address6 = self._offset, [], None
                        while True:
                            address6 = self._read_folder()
                            if address6 is not FAILURE:
                                elements1.append(address6)
                            else:
                                break
                        if len(elements1) >= 1:
                            address5 = TreeNode(self._input[index2:self._offset], index2, elements1)
                            self._offset = self._offset
                        else:
                            address5 = FAILURE
                        if address5 is not FAILURE:
                            elements0.append(address5)
                            address7 = FAILURE
                            chunk1, max1 = None, self._offset + 10
                            if max1 <= self._input_size:
                                chunk1 = self._input[self._offset:max1]
                            if chunk1 == 'END TARGET':
                                address7 = TreeNode(self._input[self._offset:self._offset + 10], self._offset, [])
                                self._offset = self._offset + 10
                            else:
                                address7 = FAILURE
                                if self._offset > self._failure:
                                    self._failure = self._offset
                                    self._expected = []
                                if self._offset == self._failure:
                                    self._expected.append(('CDS::target', '\'END TARGET\''))
                            if address7 is not FAILURE:
                                address8 = FAILURE
                                address8 = self._read_ws()
                                if address8 is not FAILURE:
                                    pass
                                else:
                                    elements0 = None
                                    self._offset = index1
                            else:
                                elements0 = None
                                self._offset = index1
                        else:
                            elements0 = None
                            self._offset = index1
                    else:
                        elements0 = None
                        self._offset = index1
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = self._actions.act_target(self._input, index1, self._offset, elements0)
            self._offset = self._offset
        self._cache['target'][index0] = (address0, self._offset)
        return address0

    def _read_folder(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['folder'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        chunk0, max0 = None, self._offset + 6
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 is not None and chunk0.lower() == 'FOLDER'.lower():
            address1 = TreeNode(self._input[self._offset:self._offset + 6], self._offset, [])
            self._offset = self._offset + 6
        else:
            address1 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::folder', '`FOLDER`'))
        if address1 is not FAILURE:
            address2 = FAILURE
            address2 = self._read_ws()
            if address2 is not FAILURE:
                address3 = FAILURE
                address3 = self._read_identifier()
                if address3 is not FAILURE:
                    elements0.append(address3)
                    address4 = FAILURE
                    address4 = self._read_ws()
                    if address4 is not FAILURE:
                        address5 = FAILURE
                        index2 = self._offset
                        address5 = self._read_label()
                        if address5 is FAILURE:
                            address5 = TreeNode(self._input[index2:index2], index2, [])
                            self._offset = index2
                        if address5 is not FAILURE:
                            elements0.append(address5)
                            address6 = FAILURE
                            index3 = self._offset
                            address6 = self._read_ws()
                            if address6 is FAILURE:
                                address6 = TreeNode(self._input[index3:index3], index3, [])
                                self._offset = index3
                            if address6 is not FAILURE:
                                address7 = FAILURE
                                index4 = self._offset
                                address7 = self._read_premise()
                                if address7 is FAILURE:
                                    address7 = TreeNode(self._input[index4:index4], index4, [])
                                    self._offset = index4
                                if address7 is not FAILURE:
                                    elements0.append(address7)
                                    address8 = FAILURE
                                    index5 = self._offset
                                    address8 = self._read_ws()
                                    if address8 is FAILURE:
                                        address8 = TreeNode(self._input[index5:index5], index5, [])
                                        self._offset = index5
                                    if address8 is not FAILURE:
                                        address9 = FAILURE
                                        index6, elements1, address10 = self._offset, [], None
                                        while True:
                                            index7 = self._offset
                                            address10 = self._read_rule()
                                            if address10 is FAILURE:
                                                self._offset = index7
                                                address10 = self._read_folder()
                                                if address10 is FAILURE:
                                                    self._offset = index7
                                            if address10 is not FAILURE:
                                                elements1.append(address10)
                                            else:
                                                break
                                        if len(elements1) >= 0:
                                            address9 = TreeNode(self._input[index6:self._offset], index6, elements1)
                                            self._offset = self._offset
                                        else:
                                            address9 = FAILURE
                                        if address9 is not FAILURE:
                                            elements0.append(address9)
                                            address11 = FAILURE
                                            chunk1, max1 = None, self._offset + 10
                                            if max1 <= self._input_size:
                                                chunk1 = self._input[self._offset:max1]
                                            if chunk1 is not None and chunk1.lower() == 'END FOLDER'.lower():
                                                address11 = TreeNode(self._input[self._offset:self._offset + 10], self._offset, [])
                                                self._offset = self._offset + 10
                                            else:
                                                address11 = FAILURE
                                                if self._offset > self._failure:
                                                    self._failure = self._offset
                                                    self._expected = []
                                                if self._offset == self._failure:
                                                    self._expected.append(('CDS::folder', '`END FOLDER`'))
                                            if address11 is not FAILURE:
                                                address12 = FAILURE
                                                address12 = self._read_ws()
                                                if address12 is not FAILURE:
                                                    address13 = FAILURE
                                                    address13 = self._read_identifier()
                                                    if address13 is not FAILURE:
                                                        elements0.append(address13)
                                                        address14 = FAILURE
                                                        address14 = self._read_ws()
                                                        if address14 is not FAILURE:
                                                            pass
                                                        else:
                                                            elements0 = None
                                                            self._offset = index1
                                                    else:
                                                        elements0 = None
                                                        self._offset = index1
                                                else:
                                                    elements0 = None
                                                    self._offset = index1
                                            else:
                                                elements0 = None
                                                self._offset = index1
                                        else:
                                            elements0 = None
                                            self._offset = index1
                                    else:
                                        elements0 = None
                                        self._offset = index1
                                else:
                                    elements0 = None
                                    self._offset = index1
                            else:
                                elements0 = None
                                self._offset = index1
                        else:
                            elements0 = None
                            self._offset = index1
                    else:
                        elements0 = None
                        self._offset = index1
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = self._actions.act_folder(self._input, index1, self._offset, elements0)
            self._offset = self._offset
        self._cache['folder'][index0] = (address0, self._offset)
        return address0

    def _read_rule(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['rule'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        chunk0, max0 = None, self._offset + 4
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 == 'RULE':
            address1 = TreeNode(self._input[self._offset:self._offset + 4], self._offset, [])
            self._offset = self._offset + 4
        else:
            address1 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::rule', '"RULE"'))
        if address1 is not FAILURE:
            address2 = FAILURE
            address2 = self._read_ws()
            if address2 is not FAILURE:
                address3 = FAILURE
                address3 = self._read_identifier()
                if address3 is not FAILURE:
                    elements0.append(address3)
                    address4 = FAILURE
                    index2 = self._offset
                    address4 = self._read_ws()
                    if address4 is FAILURE:
                        address4 = TreeNode(self._input[index2:index2], index2, [])
                        self._offset = index2
                    if address4 is not FAILURE:
                        address5 = FAILURE
                        index3 = self._offset
                        index4, elements1 = self._offset, []
                        address6 = FAILURE
                        address6 = self._read_label()
                        if address6 is not FAILURE:
                            elements1.append(address6)
                            address7 = FAILURE
                            address7 = self._read_ws()
                            if address7 is not FAILURE:
                                pass
                            else:
                                elements1 = None
                                self._offset = index4
                        else:
                            elements1 = None
                            self._offset = index4
                        if elements1 is None:
                            address5 = FAILURE
                        else:
                            address5 = TreeNode15(self._input[index4:self._offset], index4, elements1)
                            self._offset = self._offset
                        if address5 is FAILURE:
                            address5 = TreeNode(self._input[index3:index3], index3, [])
                            self._offset = index3
                        if address5 is not FAILURE:
                            elements0.append(address5)
                            address8 = FAILURE
                            index5 = self._offset
                            index6, elements2 = self._offset, []
                            address9 = FAILURE
                            chunk1, max1 = None, self._offset + 4
                            if max1 <= self._input_size:
                                chunk1 = self._input[self._offset:max1]
                            if chunk1 is not None and chunk1.lower() == 'WHEN'.lower():
                                address9 = TreeNode(self._input[self._offset:self._offset + 4], self._offset, [])
                                self._offset = self._offset + 4
                            else:
                                address9 = FAILURE
                                if self._offset > self._failure:
                                    self._failure = self._offset
                                    self._expected = []
                                if self._offset == self._failure:
                                    self._expected.append(('CDS::rule', '`WHEN`'))
                            if address9 is not FAILURE:
                                address10 = FAILURE
                                address10 = self._read_ws()
                                if address10 is not FAILURE:
                                    address11 = FAILURE
                                    index7 = self._offset
                                    chunk2, max2 = None, self._offset + 11
                                    if max2 <= self._input_size:
                                        chunk2 = self._input[self._offset:max2]
                                    if chunk2 is not None and chunk2.lower() == 'RECOMMENDED'.lower():
                                        address11 = TreeNode(self._input[self._offset:self._offset + 11], self._offset, [])
                                        self._offset = self._offset + 11
                                    else:
                                        address11 = FAILURE
                                        if self._offset > self._failure:
                                            self._failure = self._offset
                                            self._expected = []
                                        if self._offset == self._failure:
                                            self._expected.append(('CDS::rule', '`RECOMMENDED`'))
                                    if address11 is FAILURE:
                                        self._offset = index7
                                        chunk3, max3 = None, self._offset + 15
                                        if max3 <= self._input_size:
                                            chunk3 = self._input[self._offset:max3]
                                        if chunk3 is not None and chunk3.lower() == 'CONTRAINDICATED'.lower():
                                            address11 = TreeNode(self._input[self._offset:self._offset + 15], self._offset, [])
                                            self._offset = self._offset + 15
                                        else:
                                            address11 = FAILURE
                                            if self._offset > self._failure:
                                                self._failure = self._offset
                                                self._expected = []
                                            if self._offset == self._failure:
                                                self._expected.append(('CDS::rule', '`CONTRAINDICATED`'))
                                        if address11 is FAILURE:
                                            self._offset = index7
                                    if address11 is not FAILURE:
                                        elements2.append(address11)
                                        address12 = FAILURE
                                        address12 = self._read_ws()
                                        if address12 is not FAILURE:
                                            pass
                                        else:
                                            elements2 = None
                                            self._offset = index6
                                    else:
                                        elements2 = None
                                        self._offset = index6
                                else:
                                    elements2 = None
                                    self._offset = index6
                            else:
                                elements2 = None
                                self._offset = index6
                            if elements2 is None:
                                address8 = FAILURE
                            else:
                                address8 = TreeNode(self._input[index6:self._offset], index6, elements2)
                                self._offset = self._offset
                            if address8 is FAILURE:
                                address8 = TreeNode(self._input[index5:index5], index5, [])
                                self._offset = index5
                            if address8 is not FAILURE:
                                elements0.append(address8)
                                address13 = FAILURE
                                address13 = self._read_premise()
                                if address13 is not FAILURE:
                                    elements0.append(address13)
                                    address14 = FAILURE
                                    address14 = self._read_ws()
                                    if address14 is not FAILURE:
                                        address15 = FAILURE
                                        address15 = self._read_set_action()
                                        if address15 is not FAILURE:
                                            elements0.append(address15)
                                            address16 = FAILURE
                                            chunk4, max4 = None, self._offset + 8
                                            if max4 <= self._input_size:
                                                chunk4 = self._input[self._offset:max4]
                                            if chunk4 == 'END RULE':
                                                address16 = TreeNode(self._input[self._offset:self._offset + 8], self._offset, [])
                                                self._offset = self._offset + 8
                                            else:
                                                address16 = FAILURE
                                                if self._offset > self._failure:
                                                    self._failure = self._offset
                                                    self._expected = []
                                                if self._offset == self._failure:
                                                    self._expected.append(('CDS::rule', '"END RULE"'))
                                            if address16 is not FAILURE:
                                                address17 = FAILURE
                                                address17 = self._read_ws()
                                                if address17 is not FAILURE:
                                                    address18 = FAILURE
                                                    address18 = self._read_identifier()
                                                    if address18 is not FAILURE:
                                                        elements0.append(address18)
                                                        address19 = FAILURE
                                                        address19 = self._read_ws()
                                                        if address19 is not FAILURE:
                                                            pass
                                                        else:
                                                            elements0 = None
                                                            self._offset = index1
                                                    else:
                                                        elements0 = None
                                                        self._offset = index1
                                                else:
                                                    elements0 = None
                                                    self._offset = index1
                                            else:
                                                elements0 = None
                                                self._offset = index1
                                        else:
                                            elements0 = None
                                            self._offset = index1
                                    else:
                                        elements0 = None
                                        self._offset = index1
                                else:
                                    elements0 = None
                                    self._offset = index1
                            else:
                                elements0 = None
                                self._offset = index1
                        else:
                            elements0 = None
                            self._offset = index1
                    else:
                        elements0 = None
                        self._offset = index1
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = self._actions.act_rule(self._input, index1, self._offset, elements0)
            self._offset = self._offset
        self._cache['rule'][index0] = (address0, self._offset)
        return address0

    def _read_trigger(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['trigger'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        chunk0, max0 = None, self._offset + 4
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 is not None and chunk0.lower() == 'WHEN'.lower():
            address1 = TreeNode(self._input[self._offset:self._offset + 4], self._offset, [])
            self._offset = self._offset + 4
        else:
            address1 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::trigger', '`WHEN`'))
        if address1 is not FAILURE:
            address2 = FAILURE
            address2 = self._read_ws()
            if address2 is not FAILURE:
                address3 = FAILURE
                index2 = self._offset
                chunk1, max1 = None, self._offset + 11
                if max1 <= self._input_size:
                    chunk1 = self._input[self._offset:max1]
                if chunk1 is not None and chunk1.lower() == 'RECOMMENDED'.lower():
                    address3 = TreeNode(self._input[self._offset:self._offset + 11], self._offset, [])
                    self._offset = self._offset + 11
                else:
                    address3 = FAILURE
                    if self._offset > self._failure:
                        self._failure = self._offset
                        self._expected = []
                    if self._offset == self._failure:
                        self._expected.append(('CDS::trigger', '`RECOMMENDED`'))
                if address3 is FAILURE:
                    self._offset = index2
                    chunk2, max2 = None, self._offset + 15
                    if max2 <= self._input_size:
                        chunk2 = self._input[self._offset:max2]
                    if chunk2 is not None and chunk2.lower() == 'CONTRAINDICATED'.lower():
                        address3 = TreeNode(self._input[self._offset:self._offset + 15], self._offset, [])
                        self._offset = self._offset + 15
                    else:
                        address3 = FAILURE
                        if self._offset > self._failure:
                            self._failure = self._offset
                            self._expected = []
                        if self._offset == self._failure:
                            self._expected.append(('CDS::trigger', '`CONTRAINDICATED`'))
                    if address3 is FAILURE:
                        self._offset = index2
                if address3 is not FAILURE:
                    elements0.append(address3)
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = TreeNode(self._input[index1:self._offset], index1, elements0)
            self._offset = self._offset
        self._cache['trigger'][index0] = (address0, self._offset)
        return address0

    def _read_set_action(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['set_action'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        chunk0, max0 = None, self._offset + 2
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 is not None and chunk0.lower() == 'DO'.lower():
            address1 = TreeNode(self._input[self._offset:self._offset + 2], self._offset, [])
            self._offset = self._offset + 2
        else:
            address1 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::set_action', '`DO`'))
        if address1 is not FAILURE:
            address2 = FAILURE
            address2 = self._read_ws()
            if address2 is not FAILURE:
                address3 = FAILURE
                address3 = self._read_action()
                if address3 is not FAILURE:
                    elements0.append(address3)
                    address4 = FAILURE
                    address4 = self._read_ws()
                    if address4 is not FAILURE:
                        address5 = FAILURE
                        index2 = self._offset
                        index3, elements1 = self._offset, []
                        address6 = FAILURE
                        address6 = self._read_set_status()
                        if address6 is not FAILURE:
                            elements1.append(address6)
                            address7 = FAILURE
                            address7 = self._read_ws()
                            if address7 is not FAILURE:
                                pass
                            else:
                                elements1 = None
                                self._offset = index3
                        else:
                            elements1 = None
                            self._offset = index3
                        if elements1 is None:
                            address5 = FAILURE
                        else:
                            address5 = TreeNode17(self._input[index3:self._offset], index3, elements1)
                            self._offset = self._offset
                        if address5 is FAILURE:
                            address5 = TreeNode(self._input[index2:index2], index2, [])
                            self._offset = index2
                        if address5 is not FAILURE:
                            elements0.append(address5)
                            address8 = FAILURE
                            index4 = self._offset
                            index5, elements2 = self._offset, []
                            address9 = FAILURE
                            address9 = self._read_age_forecast()
                            if address9 is not FAILURE:
                                elements2.append(address9)
                                address10 = FAILURE
                                address10 = self._read_ws()
                                if address10 is not FAILURE:
                                    pass
                                else:
                                    elements2 = None
                                    self._offset = index5
                            else:
                                elements2 = None
                                self._offset = index5
                            if elements2 is None:
                                address8 = FAILURE
                            else:
                                address8 = TreeNode18(self._input[index5:self._offset], index5, elements2)
                                self._offset = self._offset
                            if address8 is FAILURE:
                                address8 = TreeNode(self._input[index4:index4], index4, [])
                                self._offset = index4
                            if address8 is not FAILURE:
                                elements0.append(address8)
                                address11 = FAILURE
                                index6 = self._offset
                                index7, elements3 = self._offset, []
                                address12 = FAILURE
                                address12 = self._read_delay_forecast()
                                if address12 is not FAILURE:
                                    elements3.append(address12)
                                    address13 = FAILURE
                                    address13 = self._read_ws()
                                    if address13 is not FAILURE:
                                        pass
                                    else:
                                        elements3 = None
                                        self._offset = index7
                                else:
                                    elements3 = None
                                    self._offset = index7
                                if elements3 is None:
                                    address11 = FAILURE
                                else:
                                    address11 = TreeNode19(self._input[index7:self._offset], index7, elements3)
                                    self._offset = self._offset
                                if address11 is FAILURE:
                                    address11 = TreeNode(self._input[index6:index6], index6, [])
                                    self._offset = index6
                                if address11 is not FAILURE:
                                    elements0.append(address11)
                                    address14 = FAILURE
                                    index8 = self._offset
                                    address14 = self._read_messages()
                                    if address14 is FAILURE:
                                        address14 = TreeNode(self._input[index8:index8], index8, [])
                                        self._offset = index8
                                    if address14 is not FAILURE:
                                        elements0.append(address14)
                                    else:
                                        elements0 = None
                                        self._offset = index1
                                else:
                                    elements0 = None
                                    self._offset = index1
                            else:
                                elements0 = None
                                self._offset = index1
                        else:
                            elements0 = None
                            self._offset = index1
                    else:
                        elements0 = None
                        self._offset = index1
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = self._actions.act_action(self._input, index1, self._offset, elements0)
            self._offset = self._offset
        self._cache['set_action'][index0] = (address0, self._offset)
        return address0

    def _read_messages(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['messages'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        chunk0, max0 = None, self._offset + 8
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 is not None and chunk0.lower() == 'MESSAGES'.lower():
            address1 = TreeNode(self._input[self._offset:self._offset + 8], self._offset, [])
            self._offset = self._offset + 8
        else:
            address1 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::messages', '`MESSAGES`'))
        if address1 is not FAILURE:
            address2 = FAILURE
            address2 = self._read_ws()
            if address2 is not FAILURE:
                address3 = FAILURE
                index2, elements1, address4 = self._offset, [], None
                while True:
                    index3, elements2 = self._offset, []
                    address5 = FAILURE
                    index4 = self._offset
                    chunk1, max1 = None, self._offset + 8
                    if max1 <= self._input_size:
                        chunk1 = self._input[self._offset:max1]
                    if chunk1 is not None and chunk1.lower() == 'END RULE'.lower():
                        address5 = TreeNode(self._input[self._offset:self._offset + 8], self._offset, [])
                        self._offset = self._offset + 8
                    else:
                        address5 = FAILURE
                        if self._offset > self._failure:
                            self._failure = self._offset
                            self._expected = []
                        if self._offset == self._failure:
                            self._expected.append(('CDS::messages', '`END RULE`'))
                    self._offset = index4
                    if address5 is FAILURE:
                        address5 = TreeNode(self._input[self._offset:self._offset], self._offset, [])
                        self._offset = self._offset
                    else:
                        address5 = FAILURE
                    if address5 is not FAILURE:
                        elements2.append(address5)
                        address6 = FAILURE
                        address6 = self._read_identifier()
                        if address6 is not FAILURE:
                            elements2.append(address6)
                            address7 = FAILURE
                            address7 = self._read_ws()
                            if address7 is not FAILURE:
                                pass
                            else:
                                elements2 = None
                                self._offset = index3
                        else:
                            elements2 = None
                            self._offset = index3
                    else:
                        elements2 = None
                        self._offset = index3
                    if elements2 is None:
                        address4 = FAILURE
                    else:
                        address4 = TreeNode20(self._input[index3:self._offset], index3, elements2)
                        self._offset = self._offset
                    if address4 is not FAILURE:
                        elements1.append(address4)
                    else:
                        break
                if len(elements1) >= 0:
                    address3 = TreeNode(self._input[index2:self._offset], index2, elements1)
                    self._offset = self._offset
                else:
                    address3 = FAILURE
                if address3 is not FAILURE:
                    elements0.append(address3)
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = TreeNode(self._input[index1:self._offset], index1, elements0)
            self._offset = self._offset
        self._cache['messages'][index0] = (address0, self._offset)
        return address0

    def _read_action(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['action'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1 = self._offset
        chunk0, max0 = None, self._offset + 11
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 is not None and chunk0.lower() == 'Recommended'.lower():
            address0 = TreeNode(self._input[self._offset:self._offset + 11], self._offset, [])
            self._offset = self._offset + 11
        else:
            address0 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::action', '`Recommended`'))
        if address0 is FAILURE:
            self._offset = index1
            chunk1, max1 = None, self._offset + 7
            if max1 <= self._input_size:
                chunk1 = self._input[self._offset:max1]
            if chunk1 is not None and chunk1.lower() == 'Neutral'.lower():
                address0 = TreeNode(self._input[self._offset:self._offset + 7], self._offset, [])
                self._offset = self._offset + 7
            else:
                address0 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::action', '`Neutral`'))
            if address0 is FAILURE:
                self._offset = index1
                chunk2, max2 = None, self._offset + 9
                if max2 <= self._input_size:
                    chunk2 = self._input[self._offset:max2]
                if chunk2 is not None and chunk2.lower() == 'Exception'.lower():
                    address0 = TreeNode(self._input[self._offset:self._offset + 9], self._offset, [])
                    self._offset = self._offset + 9
                else:
                    address0 = FAILURE
                    if self._offset > self._failure:
                        self._failure = self._offset
                        self._expected = []
                    if self._offset == self._failure:
                        self._expected.append(('CDS::action', '`Exception`'))
                if address0 is FAILURE:
                    self._offset = index1
                    chunk3, max3 = None, self._offset + 15
                    if max3 <= self._input_size:
                        chunk3 = self._input[self._offset:max3]
                    if chunk3 is not None and chunk3.lower() == 'Contraindicated'.lower():
                        address0 = TreeNode(self._input[self._offset:self._offset + 15], self._offset, [])
                        self._offset = self._offset + 15
                    else:
                        address0 = FAILURE
                        if self._offset > self._failure:
                            self._failure = self._offset
                            self._expected = []
                        if self._offset == self._failure:
                            self._expected.append(('CDS::action', '`Contraindicated`'))
                    if address0 is FAILURE:
                        self._offset = index1
                        chunk4, max4 = None, self._offset + 9
                        if max4 <= self._input_size:
                            chunk4 = self._input[self._offset:max4]
                        if chunk4 is not None and chunk4.lower() == 'Suggested'.lower():
                            address0 = TreeNode(self._input[self._offset:self._offset + 9], self._offset, [])
                            self._offset = self._offset + 9
                        else:
                            address0 = FAILURE
                            if self._offset > self._failure:
                                self._failure = self._offset
                                self._expected = []
                            if self._offset == self._failure:
                                self._expected.append(('CDS::action', '`Suggested`'))
                        if address0 is FAILURE:
                            self._offset = index1
        self._cache['action'][index0] = (address0, self._offset)
        return address0

    def _read_set_status(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['set_status'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        chunk0, max0 = None, self._offset + 6
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 is not None and chunk0.lower() == 'STATUS'.lower():
            address1 = TreeNode(self._input[self._offset:self._offset + 6], self._offset, [])
            self._offset = self._offset + 6
        else:
            address1 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::set_status', '`STATUS`'))
        if address1 is not FAILURE:
            address2 = FAILURE
            address2 = self._read_ws()
            if address2 is not FAILURE:
                address3 = FAILURE
                address3 = self._read_status()
                if address3 is not FAILURE:
                    elements0.append(address3)
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = TreeNode21(self._input[index1:self._offset], index1, elements0)
            self._offset = self._offset
        self._cache['set_status'][index0] = (address0, self._offset)
        return address0

    def _read_status(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['status'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1 = self._offset
        chunk0, max0 = None, self._offset + 3
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 is not None and chunk0.lower() == 'DUE'.lower():
            address0 = TreeNode(self._input[self._offset:self._offset + 3], self._offset, [])
            self._offset = self._offset + 3
        else:
            address0 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::status', '`DUE`'))
        if address0 is FAILURE:
            self._offset = index1
            chunk1, max1 = None, self._offset + 7
            if max1 <= self._input_size:
                chunk1 = self._input[self._offset:max1]
            if chunk1 is not None and chunk1.lower() == 'OVERDUE'.lower():
                address0 = TreeNode(self._input[self._offset:self._offset + 7], self._offset, [])
                self._offset = self._offset + 7
            else:
                address0 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::status', '`OVERDUE`'))
            if address0 is FAILURE:
                self._offset = index1
                chunk2, max2 = None, self._offset + 15
                if max2 <= self._input_size:
                    chunk2 = self._input[self._offset:max2]
                if chunk2 is not None and chunk2.lower() == 'CONTRAINDICATED'.lower():
                    address0 = TreeNode(self._input[self._offset:self._offset + 15], self._offset, [])
                    self._offset = self._offset + 15
                else:
                    address0 = FAILURE
                    if self._offset > self._failure:
                        self._failure = self._offset
                        self._expected = []
                    if self._offset == self._failure:
                        self._expected.append(('CDS::status', '`CONTRAINDICATED`'))
                if address0 is FAILURE:
                    self._offset = index1
                    chunk3, max3 = None, self._offset + 9
                    if max3 <= self._input_size:
                        chunk3 = self._input[self._offset:max3]
                    if chunk3 is not None and chunk3.lower() == 'COMPLETED'.lower():
                        address0 = TreeNode(self._input[self._offset:self._offset + 9], self._offset, [])
                        self._offset = self._offset + 9
                    else:
                        address0 = FAILURE
                        if self._offset > self._failure:
                            self._failure = self._offset
                            self._expected = []
                        if self._offset == self._failure:
                            self._expected.append(('CDS::status', '`COMPLETED`'))
                    if address0 is FAILURE:
                        self._offset = index1
                        chunk4, max4 = None, self._offset + 7
                        if max4 <= self._input_size:
                            chunk4 = self._input[self._offset:max4]
                        if chunk4 is not None and chunk4.lower() == 'UNKNOWN'.lower():
                            address0 = TreeNode(self._input[self._offset:self._offset + 7], self._offset, [])
                            self._offset = self._offset + 7
                        else:
                            address0 = FAILURE
                            if self._offset > self._failure:
                                self._failure = self._offset
                                self._expected = []
                            if self._offset == self._failure:
                                self._expected.append(('CDS::status', '`UNKNOWN`'))
                        if address0 is FAILURE:
                            self._offset = index1
        self._cache['status'][index0] = (address0, self._offset)
        return address0

    def _read_age_forecast(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['age_forecast'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        chunk0, max0 = None, self._offset + 3
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 is not None and chunk0.lower() == 'AGE'.lower():
            address1 = TreeNode(self._input[self._offset:self._offset + 3], self._offset, [])
            self._offset = self._offset + 3
        else:
            address1 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::age_forecast', '`AGE`'))
        if address1 is not FAILURE:
            address2 = FAILURE
            address2 = self._read_ws()
            if address2 is not FAILURE:
                address3 = FAILURE
                index2 = self._offset
                address3 = self._read_interval()
                if address3 is FAILURE:
                    self._offset = index2
                    address3 = self._read_value()
                    if address3 is FAILURE:
                        self._offset = index2
                if address3 is not FAILURE:
                    elements0.append(address3)
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = TreeNode(self._input[index1:self._offset], index1, elements0)
            self._offset = self._offset
        self._cache['age_forecast'][index0] = (address0, self._offset)
        return address0

    def _read_delay_forecast(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['delay_forecast'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        chunk0, max0 = None, self._offset + 5
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 is not None and chunk0.lower() == 'DELAY'.lower():
            address1 = TreeNode(self._input[self._offset:self._offset + 5], self._offset, [])
            self._offset = self._offset + 5
        else:
            address1 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::delay_forecast', '`DELAY`'))
        if address1 is not FAILURE:
            address2 = FAILURE
            address2 = self._read_ws()
            if address2 is not FAILURE:
                address3 = FAILURE
                index2 = self._offset
                address3 = self._read_interval()
                if address3 is FAILURE:
                    self._offset = index2
                    address3 = self._read_value()
                    if address3 is FAILURE:
                        self._offset = index2
                if address3 is not FAILURE:
                    elements0.append(address3)
                    address4 = FAILURE
                    address4 = self._read_ws()
                    if address4 is not FAILURE:
                        address5 = FAILURE
                        chunk1, max1 = None, self._offset + 4
                        if max1 <= self._input_size:
                            chunk1 = self._input[self._offset:max1]
                        if chunk1 is not None and chunk1.lower() == 'FROM'.lower():
                            address5 = TreeNode(self._input[self._offset:self._offset + 4], self._offset, [])
                            self._offset = self._offset + 4
                        else:
                            address5 = FAILURE
                            if self._offset > self._failure:
                                self._failure = self._offset
                                self._expected = []
                            if self._offset == self._failure:
                                self._expected.append(('CDS::delay_forecast', '`FROM`'))
                        if address5 is not FAILURE:
                            address6 = FAILURE
                            address6 = self._read_ws()
                            if address6 is not FAILURE:
                                address7 = FAILURE
                                address7 = self._read_condition()
                                if address7 is not FAILURE:
                                    elements0.append(address7)
                                else:
                                    elements0 = None
                                    self._offset = index1
                            else:
                                elements0 = None
                                self._offset = index1
                        else:
                            elements0 = None
                            self._offset = index1
                    else:
                        elements0 = None
                        self._offset = index1
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = TreeNode22(self._input[index1:self._offset], index1, elements0)
            self._offset = self._offset
        self._cache['delay_forecast'][index0] = (address0, self._offset)
        return address0

    def _read_message(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['message'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        chunk0, max0 = None, self._offset + 7
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 is not None and chunk0.lower() == 'MESSAGE'.lower():
            address1 = TreeNode(self._input[self._offset:self._offset + 7], self._offset, [])
            self._offset = self._offset + 7
        else:
            address1 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::message', '`MESSAGE`'))
        if address1 is not FAILURE:
            address2 = FAILURE
            address2 = self._read_ws()
            if address2 is not FAILURE:
                address3 = FAILURE
                address3 = self._read_identifier()
                if address3 is not FAILURE:
                    elements0.append(address3)
                    address4 = FAILURE
                    address4 = self._read_ws()
                    if address4 is not FAILURE:
                        address5 = FAILURE
                        address5 = self._read_message_class()
                        if address5 is not FAILURE:
                            elements0.append(address5)
                            address6 = FAILURE
                            address6 = self._read_ws()
                            if address6 is not FAILURE:
                                address7 = FAILURE
                                address7 = self._read_message_audience()
                                if address7 is not FAILURE:
                                    elements0.append(address7)
                                    address8 = FAILURE
                                    address8 = self._read_ws()
                                    if address8 is not FAILURE:
                                        address9 = FAILURE
                                        chunk1, max1 = None, self._offset + 4
                                        if max1 <= self._input_size:
                                            chunk1 = self._input[self._offset:max1]
                                        if chunk1 == 'PRIO':
                                            address9 = TreeNode(self._input[self._offset:self._offset + 4], self._offset, [])
                                            self._offset = self._offset + 4
                                        else:
                                            address9 = FAILURE
                                            if self._offset > self._failure:
                                                self._failure = self._offset
                                                self._expected = []
                                            if self._offset == self._failure:
                                                self._expected.append(('CDS::message', '\'PRIO\''))
                                        if address9 is not FAILURE:
                                            address10 = FAILURE
                                            address10 = self._read_ws()
                                            if address10 is not FAILURE:
                                                address11 = FAILURE
                                                address11 = self._read_value()
                                                if address11 is not FAILURE:
                                                    elements0.append(address11)
                                                    address12 = FAILURE
                                                    address12 = self._read_ws()
                                                    if address12 is not FAILURE:
                                                        address13 = FAILURE
                                                        index2, elements1, address14 = self._offset, [], None
                                                        while True:
                                                            index3, elements2 = self._offset, []
                                                            address15 = FAILURE
                                                            address15 = self._read_localized_message()
                                                            if address15 is not FAILURE:
                                                                elements2.append(address15)
                                                                address16 = FAILURE
                                                                address16 = self._read_ws()
                                                                if address16 is not FAILURE:
                                                                    pass
                                                                else:
                                                                    elements2 = None
                                                                    self._offset = index3
                                                            else:
                                                                elements2 = None
                                                                self._offset = index3
                                                            if elements2 is None:
                                                                address14 = FAILURE
                                                            else:
                                                                address14 = TreeNode24(self._input[index3:self._offset], index3, elements2)
                                                                self._offset = self._offset
                                                            if address14 is not FAILURE:
                                                                elements1.append(address14)
                                                            else:
                                                                break
                                                        if len(elements1) >= 1:
                                                            address13 = TreeNode(self._input[index2:self._offset], index2, elements1)
                                                            self._offset = self._offset
                                                        else:
                                                            address13 = FAILURE
                                                        if address13 is not FAILURE:
                                                            elements0.append(address13)
                                                            address17 = FAILURE
                                                            chunk2, max2 = None, self._offset + 11
                                                            if max2 <= self._input_size:
                                                                chunk2 = self._input[self._offset:max2]
                                                            if chunk2 is not None and chunk2.lower() == 'END MESSAGE'.lower():
                                                                address17 = TreeNode(self._input[self._offset:self._offset + 11], self._offset, [])
                                                                self._offset = self._offset + 11
                                                            else:
                                                                address17 = FAILURE
                                                                if self._offset > self._failure:
                                                                    self._failure = self._offset
                                                                    self._expected = []
                                                                if self._offset == self._failure:
                                                                    self._expected.append(('CDS::message', '`END MESSAGE`'))
                                                            if address17 is not FAILURE:
                                                                elements0.append(address17)
                                                                address18 = FAILURE
                                                                address18 = self._read_ws()
                                                                if address18 is not FAILURE:
                                                                    address19 = FAILURE
                                                                    address19 = self._read_identifier()
                                                                    if address19 is not FAILURE:
                                                                        elements0.append(address19)
                                                                        address20 = FAILURE
                                                                        address20 = self._read_ws()
                                                                        if address20 is not FAILURE:
                                                                            pass
                                                                        else:
                                                                            elements0 = None
                                                                            self._offset = index1
                                                                    else:
                                                                        elements0 = None
                                                                        self._offset = index1
                                                                else:
                                                                    elements0 = None
                                                                    self._offset = index1
                                                            else:
                                                                elements0 = None
                                                                self._offset = index1
                                                        else:
                                                            elements0 = None
                                                            self._offset = index1
                                                    else:
                                                        elements0 = None
                                                        self._offset = index1
                                                else:
                                                    elements0 = None
                                                    self._offset = index1
                                            else:
                                                elements0 = None
                                                self._offset = index1
                                        else:
                                            elements0 = None
                                            self._offset = index1
                                    else:
                                        elements0 = None
                                        self._offset = index1
                                else:
                                    elements0 = None
                                    self._offset = index1
                            else:
                                elements0 = None
                                self._offset = index1
                        else:
                            elements0 = None
                            self._offset = index1
                    else:
                        elements0 = None
                        self._offset = index1
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = self._actions.act_message(self._input, index1, self._offset, elements0)
            self._offset = self._offset
        self._cache['message'][index0] = (address0, self._offset)
        return address0

    def _read_localized_message(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['localized_message'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1, elements0 = self._offset, []
        address1 = FAILURE
        address1 = self._read_label()
        if address1 is not FAILURE:
            elements0.append(address1)
            address2 = FAILURE
            chunk0, max0 = None, self._offset + 1
            if max0 <= self._input_size:
                chunk0 = self._input[self._offset:max0]
            if chunk0 == '@':
                address2 = TreeNode(self._input[self._offset:self._offset + 1], self._offset, [])
                self._offset = self._offset + 1
            else:
                address2 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::localized_message', '"@"'))
            if address2 is not FAILURE:
                address3 = FAILURE
                address3 = self._read_language()
                if address3 is not FAILURE:
                    elements0.append(address3)
                else:
                    elements0 = None
                    self._offset = index1
            else:
                elements0 = None
                self._offset = index1
        else:
            elements0 = None
            self._offset = index1
        if elements0 is None:
            address0 = FAILURE
        else:
            address0 = TreeNode25(self._input[index1:self._offset], index1, elements0)
            self._offset = self._offset
        self._cache['localized_message'][index0] = (address0, self._offset)
        return address0

    def _read_message_class(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['message_class'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1 = self._offset
        chunk0, max0 = None, self._offset + 5
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 is not None and chunk0.lower() == 'ALERT'.lower():
            address0 = TreeNode(self._input[self._offset:self._offset + 5], self._offset, [])
            self._offset = self._offset + 5
        else:
            address0 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::message_class', '`ALERT`'))
        if address0 is FAILURE:
            self._offset = index1
            chunk1, max1 = None, self._offset + 7
            if max1 <= self._input_size:
                chunk1 = self._input[self._offset:max1]
            if chunk1 is not None and chunk1.lower() == 'SUMMARY'.lower():
                address0 = TreeNode(self._input[self._offset:self._offset + 7], self._offset, [])
                self._offset = self._offset + 7
            else:
                address0 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::message_class', '`SUMMARY`'))
            if address0 is FAILURE:
                self._offset = index1
                chunk2, max2 = None, self._offset + 13
                if max2 <= self._input_size:
                    chunk2 = self._input[self._offset:max2]
                if chunk2 is not None and chunk2.lower() == 'JUSTIFICATION'.lower():
                    address0 = TreeNode(self._input[self._offset:self._offset + 13], self._offset, [])
                    self._offset = self._offset + 13
                else:
                    address0 = FAILURE
                    if self._offset > self._failure:
                        self._failure = self._offset
                        self._expected = []
                    if self._offset == self._failure:
                        self._expected.append(('CDS::message_class', '`JUSTIFICATION`'))
                if address0 is FAILURE:
                    self._offset = index1
                    chunk3, max3 = None, self._offset + 8
                    if max3 <= self._input_size:
                        chunk3 = self._input[self._offset:max3]
                    if chunk3 is not None and chunk3.lower() == 'COMMENTS'.lower():
                        address0 = TreeNode(self._input[self._offset:self._offset + 8], self._offset, [])
                        self._offset = self._offset + 8
                    else:
                        address0 = FAILURE
                        if self._offset > self._failure:
                            self._failure = self._offset
                            self._expected = []
                        if self._offset == self._failure:
                            self._expected.append(('CDS::message_class', '`COMMENTS`'))
                    if address0 is FAILURE:
                        self._offset = index1
                        chunk4, max4 = None, self._offset + 7
                        if max4 <= self._input_size:
                            chunk4 = self._input[self._offset:max4]
                        if chunk4 is not None and chunk4.lower() == 'DETAILS'.lower():
                            address0 = TreeNode(self._input[self._offset:self._offset + 7], self._offset, [])
                            self._offset = self._offset + 7
                        else:
                            address0 = FAILURE
                            if self._offset > self._failure:
                                self._failure = self._offset
                                self._expected = []
                            if self._offset == self._failure:
                                self._expected.append(('CDS::message_class', '`DETAILS`'))
                        if address0 is FAILURE:
                            self._offset = index1
                            chunk5, max5 = None, self._offset + 5
                            if max5 <= self._input_size:
                                chunk5 = self._input[self._offset:max5]
                            if chunk5 is not None and chunk5.lower() == 'OTHER'.lower():
                                address0 = TreeNode(self._input[self._offset:self._offset + 5], self._offset, [])
                                self._offset = self._offset + 5
                            else:
                                address0 = FAILURE
                                if self._offset > self._failure:
                                    self._failure = self._offset
                                    self._expected = []
                                if self._offset == self._failure:
                                    self._expected.append(('CDS::message_class', '`OTHER`'))
                            if address0 is FAILURE:
                                self._offset = index1
        self._cache['message_class'][index0] = (address0, self._offset)
        return address0

    def _read_message_audience(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['message_audience'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        index1 = self._offset
        chunk0, max0 = None, self._offset + 3
        if max0 <= self._input_size:
            chunk0 = self._input[self._offset:max0]
        if chunk0 is not None and chunk0.lower() == 'ANY'.lower():
            address0 = TreeNode(self._input[self._offset:self._offset + 3], self._offset, [])
            self._offset = self._offset + 3
        else:
            address0 = FAILURE
            if self._offset > self._failure:
                self._failure = self._offset
                self._expected = []
            if self._offset == self._failure:
                self._expected.append(('CDS::message_audience', '`ANY`'))
        if address0 is FAILURE:
            self._offset = index1
            chunk1, max1 = None, self._offset + 3
            if max1 <= self._input_size:
                chunk1 = self._input[self._offset:max1]
            if chunk1 is not None and chunk1.lower() == 'PRO'.lower():
                address0 = TreeNode(self._input[self._offset:self._offset + 3], self._offset, [])
                self._offset = self._offset + 3
            else:
                address0 = FAILURE
                if self._offset > self._failure:
                    self._failure = self._offset
                    self._expected = []
                if self._offset == self._failure:
                    self._expected.append(('CDS::message_audience', '`PRO`'))
            if address0 is FAILURE:
                self._offset = index1
                chunk2, max2 = None, self._offset + 7
                if max2 <= self._input_size:
                    chunk2 = self._input[self._offset:max2]
                if chunk2 is not None and chunk2.lower() == 'PATIENT'.lower():
                    address0 = TreeNode(self._input[self._offset:self._offset + 7], self._offset, [])
                    self._offset = self._offset + 7
                else:
                    address0 = FAILURE
                    if self._offset > self._failure:
                        self._failure = self._offset
                        self._expected = []
                    if self._offset == self._failure:
                        self._expected.append(('CDS::message_audience', '`PATIENT`'))
                if address0 is FAILURE:
                    self._offset = index1
        self._cache['message_audience'][index0] = (address0, self._offset)
        return address0

    def _read_language(self):
        address0, index0 = FAILURE, self._offset
        cached = self._cache['language'].get(index0)
        if cached:
            self._offset = cached[1]
            return cached[0]
        address0 = self._read_identifier()
        self._cache['language'][index0] = (address0, self._offset)
        return address0


class Parser(Grammar):
    def __init__(self, input, actions, types):
        self._input = input
        self._input_size = len(input)
        self._actions = actions
        self._types = types
        self._offset = 0
        self._cache = defaultdict(dict)
        self._failure = 0
        self._expected = []

    def parse(self):
        tree = self._read_cds()
        if tree is not FAILURE and self._offset == self._input_size:
            return tree
        if not self._expected:
            self._failure = self._offset
            self._expected.append(('CDS', '<EOF>'))
        raise ParseError(format_error(self._input, self._failure, self._expected))


class ParseError(SyntaxError):
    pass


def parse(input, actions=None, types=None):
    parser = Parser(input, actions, types)
    return parser.parse()

def format_error(input, offset, expected):
    lines = input.split('\n')
    line_no, position = 0, 0

    while position <= offset:
        position += len(lines[line_no]) + 1
        line_no += 1

    line = lines[line_no - 1]
    message = 'Line ' + str(line_no) + ': expected one of:\n\n'

    for pair in expected:
        message += '    - ' + pair[1] + ' from ' + pair[0] + '\n'

    number = str(line_no)
    while len(number) < 6:
        number = ' ' + number

    message += '\n' + number + ' | ' + line + '\n'
    message += ' ' * (len(line) + 10 + offset - position)
    return message + '^'
