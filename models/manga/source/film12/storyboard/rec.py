import sys,os,io,contextlib; sys.path[:0]=['/root/w/bw','/home/user/thewonderfultownofcranberryhills/models/tools']
import record_line as R; from board import B,WHO
i=int(sys.argv[1]); L=[l for b in B for l in b[2]][i::3]; d=f'/root/w/bw/a{i}'; os.makedirs(d+'/film',exist_ok=True)
for n,w,t,_ in L:
    sys.argv=['x',d,n,t,'--character',WHO[w],'--assets','/root/w/dl/kokoro','--redo']; R.main()
