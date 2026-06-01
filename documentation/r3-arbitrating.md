# RunCDS - Arbitrating

Arbitration is first done among the base rules, that determine the status.

Ii is a priority based process on:
  +  the recommended action,
  + the vaccination status,
  + the administration dates
  
The order of precedence between the actions is:
`Neutral < Recommended < Contraindicated < Exception`

The order of precedence between the statuses is:
`UNKNOWN < DUE < COMPLETE`

If the action is `Recommended`, the earliest and latest vaccination dates are computed with two methods:
  + Age based
  + Delay based, the delay being based upon a previous date condition (last dose received, start of pregnancy, etc.)

The final recommended dates will be set with the highest value for the earliest date for all activated rules, and the lowest value for the latest date.

The messages from the activated rules are accumulated in a list, that is cleared if the previously selected action was superseded by a higher priority one (typically, all messages bound to a recommendation will be discarded if a contraindication rule is triggered).

After all base rules have been processed, the action is determined, and a second run among conditional rules will allow to enrich further the list of messages.
