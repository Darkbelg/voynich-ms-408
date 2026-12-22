from PIL import Image
im = Image.open('../../images/011_5r_1006084.tif')
im.crop((350,425,1510,845)).save('next.png')
im.thumbnail((790,1080))
im.save('next-context.png')
