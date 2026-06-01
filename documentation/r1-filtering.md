# RunCDS - Filtering
The filters on the vaccination history are listed into the JSON file elaborated by the [build process](b0-BuildCDS.md).

These are generally top-level valences in the NUVA valence tree, corresponding to the most general valence against a given disease.

Administered vaccines are typically described in NUVA with more precise valences. It is necessary to have a list of all valences, explicit or inferred. These lists are elaborated upfront for all vaccines by an independent process, [UpdateVaccines.py](../UpdateVaccines.py), that fetches the information from the NUVA GitHub repository and populates the [Vaccines.json](../Vaccines.json) file.

The filtering process thus consists in:
  + sorting the vaccination history extracted from a [test profile](r4-profiles.md) by administration date.
  + establishing for each needed filter a list of the positions in the vaccination history where the vaccine contains, explicitly or implicitly, the filter valence.
 
 These lists will be used afterwards by the implementation of the [HIST function](grammar.md#the-hist-function).