import glob,re
i=glob.glob('/input/*')[0]
open(f'/output/{i[7:-2]}out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(i).read())))))
