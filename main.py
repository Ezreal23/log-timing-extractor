from glob import*
from re import*
for f in glob('/input/*.in'):
 open('/output/'+f[7:-3]+'.out','w').write(str(sum(map(int,findall(rb'took=(\d{1,30})ms',open(f,'rb').read())))))
