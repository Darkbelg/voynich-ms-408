"""Follow up all leading guesses with >=10 matches and at least 80% support."""
from ..completion.packet import packet
from ..model import table
from .test import HERE
for name,late in [('early',False),('late',True)]:
    folder=HERE/name
    folder.mkdir(exist_ok=True)
    tasks=[{'ink':int(r['ink'])} for r in table(HERE/'leads.tsv')
           if int(r['count'])>=10 and int(r['count'])*5>=4*int(r['total']) and (int(r['scan'])>=159)==late]
    packet(tasks,folder)
