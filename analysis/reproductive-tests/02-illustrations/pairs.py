from overview import *
base='../../figures/green-history/originals/'
def m(i):
 return 'originals/g74.%03dr.jpg'%i if i<8 else 'originals/m%dr.jpg'%i if i<12 else base+'icaimages/7/g74.012r.jpg'
def v(i):
 return base+'valencia-%dr.jpg'%i if i<7 or i==13 else 'originals/v%dr.jpg'%i
order=[10,4,8,2,12,5,11,3,9]
order2=[5,12,10,4,13,9,3,11,6]
if __name__=='__main__':
 sheet('X',[(chr(65+i),m(k)) for i,k in enumerate(order)],3,410,540)
 sheet('Y',[(str(i+1),v(k)) for i,k in enumerate(order2)],3,410,540)
