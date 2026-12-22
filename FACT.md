# Fact sheet (excluded from DataHub sync)
Monthly peak 82.39% (1990-03); 12-month peak 6,821.31% (1990-04), first above 1,000% 1989-01. Doubling time at the March 1990 pace 35.8 days. June, July, August 1994: 47.43, 6.84, 1.86%. 12-month: 4,922.60% (1994-06), 33.03% (1995-06), 4.82% (2026-11). December 1986: 11.65% in the month. Prices since December 1979: x1.016e12. Since June 1994: x9.02; December 1993 to June 1994: x8.57. 12-month inflation above 10% since December 1996: 2002-11 to 2003-11 (peak 17.24, 2003-05), 2015-11 to 2016-02 (10.71, 2016-01), 2021-09 to 2022-07 (12.13, 2022-04). Low 1.65% (1998-12). One real = 1000 x 1000 x 1 x 1000 x 2750 = 2.75e12 cruzeiros of 1980; cruzeiro real 1993-08-01 to 1994-06-30, 11 months; five new currencies 1986-02-28 to 1994-07-01.
Checked by hand on 2026-12-22: index against IBGE SIDRA table 1737, variable 2266 (https://apisidra.ibge.gov.br/values/t/1737/n1/all/v/2266/p/all?formato=json): all 563 months within 0.033%.
Licence check on 2026-12-22: 4,260 of the 4,261 datasets in the central bank's catalogue are marked odc-odbl (CKAN package_search, license_id facet); series 433 and 13522 have no entry of their own.

```
python3 - <<'E'
import csv,math,json
r=list(csv.DictReader(open('data/monthly.csv')));m={x['date']:float(x['monthly_change']) for x in r};a={x['date']:float(x['annual_change']) for x in r if x['annual_change']};i={x['date']:float(x['index']) for x in r}
L=max(m);print('latest',L,m[L],a[L]);print('monthly max',max(m,key=m.get),max(m.values()),'12m max',max(a,key=a.get),max(a.values()))
base=i['1980-01']/(1+m['1980-01']/100);print('rise since Dec 1979 x%.4g'%(i[L]/base));print('doubling days Mar 1990 %.1f'%(math.log(2)/math.log(1+m['1990-03']/100)*31))
print('Jun-Aug 1994',m['1994-06'],m['1994-07'],m['1994-08'],'12m Jun94/Jun95',a['1994-06'],a['1995-06'],'Dec86',m['1986-12'])
print('since Jun 1994 x%.2f'%(i[L]/i['1994-06']),'Feb-Jun 1994 x%.2f'%(i['1994-06']/i['1994-02']),'Jan-Jun x%.2f'%(i['1994-06']/i['1993-12']))
s=[d for d in sorted(a) if d>'1996-11' and a[d]>10];print('12m>10 since Dec 1996',s);
for y in('2002','2015','2021'):
    k=[d for d in s if 0<=int(d[:4])-int(y)<=1];p=max(k,key=a.get);print(p,a[p])
print('12m low',min(a,key=a.get),min(a.values()))
print('12m>1000 first',min(d for d in a if a[d]>1000))
E
```
