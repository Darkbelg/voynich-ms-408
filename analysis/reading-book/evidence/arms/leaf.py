"""Re-use both original gap readings on the two leaf tips on f93v."""
from .compare import DIR,HERE,table,write
def derive():
    folder=HERE/'isolation/lateprose'
    loc={int(t['ink']):list(map(int,t['box'].split())) for t in table(folder/'locations.tsv')}
    sites=[dict(scan=168,row=9,left=i,right=i+1) for i in [168028005,168028008]]
    intervals=[]
    for site in sites:
        a,b=loc[site['left']],loc[site['right']]
        intervals.append(dict(site,x=(a[2]+b[0])//2,y=(a[1]+a[3]+b[1]+b[3])//4,
                      left_center=(a[0]+a[2])//2,right_center=(b[0]+b[2])//2))
    write(DIR/'leaf.tsv',intervals)
    for k,j in zip('ab','12'):
        obs={int(t['ink']):t for t in table(folder/(j+'.tsv'))}
        entries=[]
        for site in sites:
            t=obs[site['left']]
            assert t['gap']=='clear' and 'leaf' in t['observation']
            entries.append(dict(site,gap='wide',px=t['px'],evidence=t['observation']))
        write(DIR/('leaf'+k+'.tsv'),entries)
if __name__=='__main__':derive()
