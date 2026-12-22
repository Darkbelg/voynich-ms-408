"""Supply the independent readers with geometry only and the ordinary colour ink."""
from ..completion.packet import packet
from ..model import table
from .test import HERE
ranges=[(1,62),(63,155),(166,186)]
for i,(l,r) in enumerate(ranges):
    folder=HERE/f'set{i}'
    folder.mkdir(exist_ok=True)
    tasks=[{'ink':int(t['ink'])} for t in table(HERE.parent/'bowls/selection.tsv')
           if l<=int(t['scan'])<=r and int(t['scan'])!=146]
    packet(tasks,folder,per_target=1)
