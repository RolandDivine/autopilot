import sys,os,time
sys.path.insert(0,'/home/claude/film')
import shots as K, scene as S, bpy, random
# usage: render.py out_dir spp W H which frames|step
out,spp,W,H,which,step=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5],sys.argv[6]
for name,n,fn in K.SH:
    if which!='all' and name not in which.split(','):continue
    fr=list(range(n)) if step=='all' else list(range(0,n,int(step[1:]))) if step[0]=='e' else ([n//4,n*3//4] if step=='two' else [n//2])
    if step=='meta':fr=[0]
    fr=[f for f in fr if step=='meta' or not os.path.exists(f'{out}/{name}_{f:04d}.exr')]
    if not fr:continue
    os.environ['PD']='1' if name in('s04','s05','s06','s07','s08','s18') else '0';S.reset();S._m.clear();random.seed(1);t=time.time();fn(n);S.linear();S.setup(spp,W,H);print(name,'built',round(time.time()-t,1),flush=True)
    os.makedirs(out,exist_ok=True)
    if step=='meta':pass
    import json
    cam=bpy.context.scene.camera;car=next((o for o in bpy.data.objects if o.name=='car'),None);M={}
    if step in('all','meta'):
        for f in range(-1,n+1):
            bpy.context.scene.frame_set(f);M[f]=dict(cam=[list(r) for r in cam.matrix_world],lens=cam.data.lens,car=[list(r) for r in car.matrix_world] if car else None)
        json.dump(M,open(f'{out}/{name}.json','w'))
    if step=='meta':continue
    for f in fr:
        t=time.time();s=bpy.context.scene;s.frame_set(f);s.render.filepath=f'{out}/tmp_{name}.exr';bpy.ops.render.render(write_still=True);os.replace(f'{out}/tmp_{name}.exr',f'{out}/{name}_{f:04d}.exr');print(name,f,round(time.time()-t,1),flush=True)
