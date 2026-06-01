import json
from nuva import nuva_utils

g = nuva_utils.nuva_core_graph()
Vaccines = nuva_utils.nuva_get_vaccines(g,'en',withValences=True)
with open("Vaccines.json","w", encoding = "utf-8") as outfile:
    json.dump(Vaccines,outfile, indent=4)

