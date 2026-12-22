from PIL import Image
for i in range(12,16):
    im=Image.open(f'originals/c{i:03}.jpg')
    print(i,im.size)
    for k,bbox in (("t",(410,30,1100,214)),("b",(130,1360,1480,1710))):
        im.crop(bbox).resize(((bbox[2]-bbox[0])*2,(bbox[3]-bbox[1])*2)).save(f"derived/{k}{i}.png")
for i,b in enumerate([(14,430,1450,680,1510),(15,1090,1365,1260,1420),(15,315,1410,520,1460),(12,390,1450,650,1514),(14,900,1510,1370,1575),(13,500,1510,940,1570),(15,170,1475,460,1520),(12,237,1450,436,1510),(13,942,1470,1190,1520),(15,664,1370,960,1430),(12,450,1488,747,1535),(12,932,1410,1255,1466),(15,840,1450,1120,1500),(12,241,1390,594,1435),(12,420,1425,672,1470),(14,390,1495,658,1540)]):
    n,x,y,z,w=b
    im=Image.open(f'originals/c{n:03}.jpg')
    im=im.crop((x,y,z,w)).resize(((z-x)*5,(w-y)*5))
    im.save(f"derived/review{i}.jpg",quality=100)
for i,b in [(9,(130,535,550,1270)),(12,(240,1390,1440,1540)),(13,(140,1440,1270,1620)),(14,(210,1440,1420,1600)),(15,(175,1360,1290,1520))]:
    Image.open(f'originals/c{i:03}.jpg').crop(b).save(f"derived/body{i}.jpg",quality=100)
for i in [5,6,7,8,16]:
    im=Image.open(f'originals/c{i:03}.jpg')
    if i<9: im.thumbnail((720,1000))
    else: im=im.crop((180,1350,1400,1530))
    im.save(f"derived/check{i}.jpg",quality=95)
