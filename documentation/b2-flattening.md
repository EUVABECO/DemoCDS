# Flattening the premises

The process of flattening consists in replacing the tree structure of the parsed tree into parallel sequences of boolean conditions, each triggering a given rule.

It consists in two phases:
+ propagation and normalization of premises across the folders and rules structure
+ expansion of the rules for alternative sequences of conditions

## Normalized premise
A normalized premise consists of a OR set of AND sets of boolean conditions, negated or not.

For example, if A, B, C, D and E are booleans, (A and not B) or (C and D and not E) would be such a normalized premise.

## Propagation
Starting with the synthetic conditions, then navigating down through the folders, the premises are expanded with three procedures that combine normalized premises: merge_premises_and, merge_premises_or and negate_premises.

### merge_premises_and
`(A1 OR B1) AND (A2 OR B2)` 
gives `(A1 AND A2) OR (A1 AND B2) OR (B1 AND A2) OR (B1 AND B2)`
### merge_premises_or
`(A1 OR B1) OR (A2 OR B2)` gives `(A1 OR B1 OR A2 OR B2)`
###  negate_premises
`!((A1 AND A2) OR (B1 AND B2))` gives 
`(!A1 AND !B1) OR (!A1 AND !B2) OR (!A2 AND !B1) OR (!A2 AND !B2)`

When the propagation reaches down the level of a rule, then the normalized premise is associated with the rule.

## Expansion of the rules
The rule is then expanded in as many references as they are alternative sequences of booleans that would trigger the rule.

For each of these references:
  - if a boolean term appears without negation, the expanded rule identifier is registered in a list of rules that require this boolean to be true (required by)
  - if a boolean term appears with a negation, the expanded rule identifier is registered in a list of rules that require the boolean to be false (excluded by)
  
This makes them ready for the [building of the decision tree](b3-building.md)

  
