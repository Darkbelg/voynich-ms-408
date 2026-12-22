import sys
a=sys.argv[1]
s=open('build.py').read().replace('A.tsv',a+'.tsv').replace('A.md',a+'.md').replace("'s1A'","'s1"+a+"'").replace('01, A,','01, '+a+',').replace('Left to right inspection only','Inspection follows stated geometry only').replace('Scope only rows below the first, figures and their own internal writing excluded.','No numeric gaps in this pass.').replace("open('raw')","open('raw"+a+"')")
exec(s)
