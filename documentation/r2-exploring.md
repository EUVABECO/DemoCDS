# RunCDS - Exploring
The logical tree has been elaborated by the [BuildCDS process](b0-BuildCDS.md) in order to start by the expressions that have the most impact on the acceptance or the rejection of rules.

The RunCDS process will explore recursively the tree by evaluation for each node condition if it is True or False, and according to the result:
  + Note the rules attached to the node and value of decision to as activated. Two lists of activated rules are elaborated, one for basic rules that determine the action, and one for conditional rules that will complement the messages.
  + Recurse down to the True or False branch of the tree.
  
In many cases, the node condition will be an evaluation function, either the [HIST function](grammar.md#the-hist-function) or a comparison function from the [binarization process](b1-parsing.md#Binarizing). These functions are implemented into the RunCDS program.

To enhance the performance, all intermediate evaluation results are cached. If they have been encountered previously in the condition for one node, the obtained value will be reused.
