"""Exploratory controls prompted by the observed difference after two frequent endings."""
from test import pairs, test, save
data=list(pairs('book'))
results=[test('book',data,{3,4},control,999) for control in ['first','boundary','bothlengths+boundary','ends','gap']]
save('matched.tsv',results)
