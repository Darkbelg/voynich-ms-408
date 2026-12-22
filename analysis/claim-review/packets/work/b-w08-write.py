H="n "+" ".join(f"VQ{i}" for i in list(range(1,19))+list(range(20,26)))
R={
"W035":("overlap closed nothing swelln2? h b0 none none notshown none sym? none bulging neck h none spike absent h notop runson high? none one","spired bulbous finial or vessel behind scalloped edging"),
"W093":("overlap open nothing tiers3? ring+feet3 b6+decor none plant? wall body sym none straight none wider none none absent closed mid ownline mid none one","banded stacked cylinder, open top, on feet"),
"W024":("joined lid? nothing organic none b0? none plant notshown none asym continues bulging none nofoot none none absent runson mid ownline high none alike","two flower heads with dotted centres on stalks"),
"W082":("free lid nothing tiers3? ring+stemfoot b6+decor none none notshown none sym none straight none equal? insiderim knob absent closed notop ownline mid none one","tiered ornate cup on stem with pointed finial"),
"W013":("free open nothing tiers2 ring b3+decor none none wall+level body sym none straight none? wider none none absent closed wide ownline mid none one","open two-part cylindrical jar with green contents"),
"W071":("free lid nothing cyl stemfoot b1+plain none none notshown none sym none straight none equal overhang cross present closed notop ownline high battlement+roof one","metal lidded box on stem, tower-like with cross"),
"W002":("free lid nothing swelln2 h b1+plain none none notshown none sym none bulging neck h insiderim? knob? absent closed? notop ownline mid none one","pear-shaped flask with round stopper or inverted flask"),
"W060":("joined open? plant organic none b0 none plant notshown none asym continues+cutface? bulging none nofoot none none absent h wide nosection nosection none alike?","bundle of thick hatched roots with round ends"),
"W118":("joined open? plant organic roots b0 none plant notshown none asym continues+cutface? straight? none nofoot none none absent runson wide nosection nosection none alike?","branched rootstock with round stubs and trailing roots"),
"W049":("free open nothing tiers3? ring+feet3 b6+decor none none wall multi2 sym none straight none wider? none none absent closed mid ownline mid none one","stacked banded cylinders, open top, three feet"),
"W107":("free open? nothing tiers3 ring b3+decor none none notshown? none sym none straight none wider none none absent closed wide ownline mid none one","three-stage blue and plain cylindrical jar"),
"W038":("free open nothing cyl ring b6+decor none none wall none sym none straight shoulder inside none none absent closed wide runson low none one","glazed cylindrical pottery jar with painted bands"),
"W096":("free lid nothing swell1 stemfoot b1+plain pierced+cords? none notshown none sym none bulging none inside overhang? knob present closed notop ownline mid opening+battlement?+roof one","gilt globular hinged cup with turret on stem"),
}
with open("readers/objects/b-w08.tsv","w") as f:
    f.write("\t".join(H.split()+["what"])+"\n")
    for n,(c,w) in R.items():
        c=c.split(); assert len(c)==24,(n,len(c)); assert len(w.split())<=8,n
        f.write("\t".join([n]+c+[w])+"\n")
