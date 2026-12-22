from search import *
@torch.inference_mode()
def feature(net,mat,boxes):
    g=prepare(mat,3)
    raw,features=net(torch.from_numpy(np.pad(g,((0,-g.shape[0]%4),(0,-g.shape[1]%4))))[None,None])
    pos=((boxes[:,:2]+boxes[:,2:])/2-1.5)/6
    height,width=features.shape[2:]
    pos=pos/[width-1,height-1]*2-1
    return F.grid_sample(features,torch.Tensor(pos)[None,None],align_corners=True)[0,:,0].T.numpy()
if __name__=='__main__':
    net=model(HERE/'locator.pt')
    out={}
    for n in (3,4):
        items=[f for p in sorted((REVIEW/'pages').glob(f'{n:03}-*.json')) for f in json.loads(p.read_text())['forms']]
        z=feature(net,image(n),np.array([f[2] for f in items]))
        out.update({f[0]:row for f,row in zip(items,z)})
    np.savez_compressed(HERE/'features.npz',ids=np.array(list(out)),z=np.stack(list(out.values())))
