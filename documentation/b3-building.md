# Building the decision tree

At this stage, all the boolean terms used for decision are identified, and for each term the lisr of expanded rules that require this boolean to be true (required by list) or false (excluded by) are identified.

The first step is to sort the boolean terms based upon the number of associated rules, positively or negatively, in order to start the tree with the most impactful terms.

Each node is the decision tree has the following structure:
```
.
├── desc - A textual description of the boolean term
├── True - The branch that will be taken if the term is True
│   ├── rules - The rules that will be triggered if the node is reached
│   └── children - The next nodes in the chains
└── False - The branch that will be taken if the term is False
    ├── rules - The rules that will be triggered if the node is reached
    └── children - The next nodes in the chains

```

Originally, expanded rules are all backlinked to the root node of the decision tree.

Then processing the boolean terms sequentially, we :
- consider each rule that requires the given term
- create a new node for the given term under the current node referencing this rule
- move down the rule from its former node to the True branch of the new node

The repeat the process for the rules that are excluded by the given term, moving them to the False branch.

By the end of the process, we have a comprehensive decision tree.

It is complemented with:
  - the list of target diseases
  - the list of filters to be applied to the history of administered vaccines for the HIST function.
  - the list of functions to be computed in order to elaborate the boolean terms, with their arguments
  - the list of named computed values
  - the actions to be performed when a given rule is triggered