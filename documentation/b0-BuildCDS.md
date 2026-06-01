# BuildCDS
The BuildCDS process builds the decision tree based upon the text files containing the rules.

It consists in the following stages:
  - [Parsing the source files](b1-parsing.md) 
  - While parsing, [binarizing the expressions](b1-parsing.md#binarizing)
  - [Flattening the premises](b2-flattening.md)
  - [Building the decision tree](b3-building.md)
  
The resulting tree is exported as a JSON file with the following structure:
```
.
├── targets
├── filters
├── functions
├── calcs
├── tree
└── messages
```

[See working example](../CDSRules.json)

