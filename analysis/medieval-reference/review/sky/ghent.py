"""Reviewed line layer alongside the unchanged independent readings."""
from pathlib import Path
import re
def read(name):return Path('readers/check-'+name+'.md').read_text().split('\x60\x60\x60text\n')[1].split('\x60\x60\x60')[0].strip().splitlines()
a=[l.split(maxsplit=3)[-1] for l in read('12r')]
b=[l.split(maxsplit=1)[-1] for l in read('ghent-left')]
c=[l.split(maxsplit=1)[-1] for l in read('ghent-right')]
assert [len(x) for x in (a,b,c)]==[25,17,14]
A="""¶ Dixerunt [ptho(lome)us?] et hermes q(uod) lune loc(us) in hora qua infundit(ur)[. ?]
sp(er)ma (est) g(ra)d(us) ascen(de)ntis natiuitatis et in g(ra)du ascen(de)ntis hora infusionis sp(er)matis erat luna
in natiuitate. et q(ua)n(do) orbes perfecti fuerint debet esse in g(ra)du ascen(de)ntis in natiuitate ac
si diceret q(uod) ascen(de)ns infusionis sp(er)matis (est) ascendens natiuitatis cum circuli p(er)f(e)cti fu(er)int
Et cum sic fuerit erit mora nati in matris uentre media que constat ex 273. diebus
et si luna in gradu occidentis fuerit sciem(us) q(uod) circuli p(er)fecti non sunt et erit mora minor
que constat ex 258. dieb(us). et si fuerit ab oriente in occidente(m) sup(er) terram erit minus q(uam)
mora media et pl(us) q(uam) minor et si fu(er)it ab oriente in occidens sub terra erit pl(us) q(uam) mora
media. et si fuerit luna minus per [unu(m)?] gradum occidentis erit mora maior que
constat ex 288. diebus. et erit ibi maior dubitatio. si enim in uno g(ra)du errauerim(us)
erit error 30. dierum et dixebim(us) quo(modo) emendandum sit hoc totu(m) ¶ Aspice lunam [in?] h(ora)
natiuitatis et si fuerit sup(er) terra(m) in loco qui est ab occidente in oriente aspice gradus
quos inuenieris ab occidente vsq(ue) ad gradum lune et duplica eos et diuide per [24?]. que
sunt hore diei et quot exierint erunt dies et quot remanseri(n)t indiuisibiles hore eru(n)t
adde istos dies et istas horas more minori. et q(uo)d collatu(m) fuerit erit mora minue ha(n)c
mora(m) ex hora natiuitatis et caue tibi a bissexto. et q(uo)d ex ea remanserit equa lunam
et vbi tunc ea(m) inueneris erit ascendens natiuitatis ¶ Et si luna sub terra fuerit
[ue(nie)ns?] ab oriente in occidente(m) accipe quanti fuerint a gradu ascendentis vsq(ue) ad luna(m)
ex gradib(us) et minutis et op(er)are sicut superius iussim(us) et adde medie more et totum
minue ex hora natiuitatis et cum eo quod remanserit equa luna(m) et grad(us) vbi eam
inueneris erit ascendens natiuitatis ¶ Dixit magister abraham [ythedent?] q(uod) grad(us)
ascendens hora infusionis sp(er)matis non ex toto erit loc(us) lune in natiuitate Sed vel ip(s)e
erit vel ei(us) opposit(us) et similiter erit de ascen(de)nte natiuitatis idest non erit ex toto locus
lune in spermatis infusione. sed vel ipse erit vel eius opposit(us) et hoc expertus fuit
multociens""".splitlines()
B="""Sequitur hic practica trutine hermetis et hoc exemplificando in natiuitate cui(us)dam serue dei .M M. nate anno d(omi)ni .1471.
7. die decembris cu(m)[?] 14. horas 42. minutas et 24. (secund)is. post ei(us) meridiem s(e)c(un)d(u)m temp(us) estimatu(m). dicentas[?]. locus lune nati=
uitate est ipse g(radus). ascendens de circulo hora casus sp(er)matis in matrice(m) et locus lune hora casus sp(er)matis (est) g(radus). ascendens ho(ra)
natiuitatis. Capta ergo distancia g(radus). lune in figura estimata a g(radu) occidentis si sit in sup(er)iori emisperio uel a g(radu) orientis si
sit in emisperio inferiori intrabis cum predictis g(radibus). distantie in tabula(m) sup(er)scriptam et ex o(pposi)to eor(un)dem uel i(m)mediat[e?] sup(er)
eos reperientur dies rep(rese)ntantes moram nati in utero matris quia[?] determinate inuenitur dies conceptionis retroce(dendo)
a die estimata ad temp(us) rep(er)tum . Inuento igitur die conceptio(n)is p(er) distantiam g(radus). lune a g(radu) occ(ide)ntis in figura sumata
