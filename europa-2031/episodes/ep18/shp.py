# python3 shp.py out.jpg PART 0.1,0.5,...   frames of one TikTok part with its hook and end card
import sys
out,pn,fr_=sys.argv[1:4]
sys.argv=['x','v','/dev/null','--part',pn]
exec(compile(open('ep_render.py').read().replace("if __name__ == '__main__':\n    main()",""),'ep','exec'))
a,b=PARTS[PART][:2]; print('part',pn,round(b-a,1)); fs=[cv2.resize(render(a+float(f)*(b-a)),None,fx=.36,fy=.36,interpolation=cv2.INTER_AREA) for f in fr_.split(',')]
cv2.imwrite(out,cv2.cvtColor(np.concatenate(fs,1),cv2.COLOR_RGB2BGR),[1,86])
