exec(open('../read.py').read().split("if len(sys.argv)")[0].replace("../../../../../","../../../../../../"))
note(f'\n## {n} context ../{n}.jpg (0,0,{w},{h})')
for i,b in enumerate(sys.argv[2:]):
 box=tuple(map(int,b.split(',')))
 path=f'{n}-{i}.png'
 d=im.crop(box);d.save(path)
 note(f'\n{path} {box}')
 if i>=2:d=d.transpose(Image.Transpose.ROTATE_90);d.thumbnail((1550,400))
 else:d.thumbnail((1700,800))
 d.save(path+'small.png')
