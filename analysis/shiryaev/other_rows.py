from conditional import conditioned
from measure import data,save,segments

if __name__=='__main__':
    source=data()
    save('other-rows',(r for p in ['book','join','clear'] for r in conditioned(segments(source,p),p,exclude_row=True)))
