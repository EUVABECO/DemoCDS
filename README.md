# Demo CDS

This is a principle demonstrator for a vaccination clinical decision support system.
It consists of:
+ A [grammar](documentation/grammar.md) for expressing the decision support rules.
+ A [generation tool](documentation/b0-BuildCDS.md) that converts the grammatical expression to a decision tree.
+ A [runner](documentation/r0-RunCDS.md) that applies the decision tree to patient profiles.

It lacks many controls on syntax or vocabularies, its purpose is only to demonstrate:
+ The expressivity of the proposed grammar for complex decision processes.
+ The efficiency in the processing of the compiled rule set.
