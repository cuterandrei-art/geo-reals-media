import sys
QQ=[float(x) for x in sys.argv[2].split(',')]; OO=sys.argv[3]
sys.argv=['x',sys.argv[1],'/dev/null']
src=open('ep_render.py').read().replace("if __name__ == '__main__':\n    main()","")
exec(compile(src,'ep_render.py','exec'))
fs=[render(t) for t in QQ]
im=np.concatenate([np.concatenate(fs[:2],1),np.concatenate(fs[2:],1)],0) if not V else np.concatenate(fs,1)
cv2.imwrite(OO,cv2.cvtColor(cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2BGR))
