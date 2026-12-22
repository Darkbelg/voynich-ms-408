from PIL import Image
im=Image.open('derived/4r.png')
for k,(x,y) in enumerate([(2580,2490),(720,2540),(2200,2540),(660,3180),(3370,3090),(1740,3710),(2890,3610),(3410,3770),(1280,4050),(550,1870)]):
 im.crop((x,y,min(x+1740,5000),y+740)).save(f'derived/detail{k}.png')
