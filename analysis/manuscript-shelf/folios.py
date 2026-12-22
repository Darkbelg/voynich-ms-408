"""Optional manuscript-specific descriptions and foliation from OPenn."""
from acquire import penn,run,PENN
def tei(x):
    coll,name=penn(x)
    return (name+'/record.xml',f'{PENN}/Data/{coll}/{name}/data/{name}_TEI.xml',175,0)
if __name__=='__main__':run([tei(x) for x in ('135','159','131','ljs419')],2)
