import csv,argparse,json
from collections import defaultdict
def evaluate(rows):
 groups=defaultdict(lambda:[0,0])
 for r in rows:
  g=r['group'];groups[g][1]+=1;groups[g][0]+=str(r['selected']).strip().lower() in {'1','yes','true'}
 rates={g:round(n/d,4) for g,(n,d) in groups.items() if d}
 return {'selection_rates':rates,'demographic_parity_gap':round(max(rates.values())-min(rates.values()),4) if rates else 0}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('csv_file');a=p.parse_args()
 with open(a.csv_file,newline='',encoding='utf-8') as f:print(json.dumps(evaluate(list(csv.DictReader(f))),indent=2))
