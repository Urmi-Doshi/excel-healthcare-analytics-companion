"""MegaStar V2.0: deterministic fictional educational data; Python 3 standard library only."""
from pathlib import Path
import csv, random, datetime as dt, collections as C, statistics, json
P=Path(__file__).resolve().parent; R=random.Random(20261210); D=dt.date
START=D(2025,1,1); END=D(2025,12,31); ASOF=D(2026,1,31)
def day(n=365): return START+dt.timedelta(days=R.randrange(n))
def money(x): return round(x,2)
def ident(p,n,w=5): return f'{p}{n:0{w}d}'
def row(**kw): return kw
def write(path,rows):
    assert rows, path
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def idx(rows,key): return {r[key]:r for r in rows}
fac=[row(Facility_ID=ident('F',i,3),Facility_Name=f'MegaStar Site {i:02}',Facility_Type='Hospital' if i<=15 else 'Ambulatory',Region=['North','South','East','West'][(i-1)%4],Licensed_Beds=R.randint(40,250) if i<=15 else 0) for i in range(1,51)]
prov=[row(Provider_ID=ident('P',i,3),Provider_Name=f'MegaStar Provider {i:03}',Specialty=R.choice(['Primary Care','Internal Medicine','Cardiology','Endocrinology','Other']),Facility_ID=R.choice(fac)['Facility_ID'],Active_Flag=1) for i in range(1,251)]
mem=[row(Member_ID=ident('M',i),Age_2025=R.randint(18,90),Plan=R.choice(['Commercial','Medicaid','Medicare Advantage']),Region=R.choice(['North','South','East','West']),PCP_ID=R.choice(prov)['Provider_ID'],Diabetes_Flag=int(R.random()<.23),CHF_Flag=int(R.random()<.09)) for i in range(1,5001)]
M=idx(mem,'Member_ID'); F=idx(fac,'Facility_ID'); PR=idx(prov,'Provider_ID')
el=[row(Member_ID=m['Member_ID'],Month=D(2025,k,1),Plan=m['Plan'],Member_Month=1) for m in mem for k in range(1,13)]
enc=[]
for i in range(1,5001):
    m=R.choice(mem); a=day(350); los=R.randint(1,12); enc.append(row(Encounter_ID=ident('E',i),Member_ID=m['Member_ID'],Facility_ID=R.choice(fac[:15])['Facility_ID'],Admission_Date=a,Discharge_Date=a+dt.timedelta(days=los),Discharge_Status=R.choice(['Home','Home','Post-acute']),Planned_Flag=int(R.random()<.12)))
# force some known subsequent unplanned admissions, and avoid overlapping stays for same member
for i in range(0,200,2):
    a=enc[i]; b=enc[i+1]; a['Admission_Date']=day(290); a['Discharge_Date']=a['Admission_Date']+dt.timedelta(days=4); b['Member_ID']=a['Member_ID']; b['Admission_Date']=a['Discharge_Date']+dt.timedelta(days=R.randint(2,25)); b['Discharge_Date']=b['Admission_Date']+dt.timedelta(days=3); b['Planned_Flag']=0
by=C.defaultdict(list)
for e in enc: by[e['Member_ID']].append(e)
for events in by.values():
    events.sort(key=lambda x:(x['Admission_Date'],x['Encounter_ID'])); last=None
    for e in events:
        if last and e['Admission_Date']<=last:
            los=(e['Discharge_Date']-e['Admission_Date']).days; e['Admission_Date']=last+dt.timedelta(days=1); e['Discharge_Date']=e['Admission_Date']+dt.timedelta(days=los)
        last=e['Discharge_Date']
assert all(e['Discharge_Date']<=END for e in enc)
claims=[]; denied_ids=set(R.sample(range(1,50001),3000)); reasons=['Eligibility','Missing information','Authorization','Coding']
for i in range(1,50001):
    e=enc[i-1] if i<=len(enc) else None; m=M[e['Member_ID']] if e else R.choice(mem); svc=e['Admission_Date'] if e else day(); typ='Inpatient' if e else R.choice(['Outpatient','Professional','ED','Post-acute']); allowed=money(R.uniform(2500,28000) if e else R.uniform(80,1600)*(1.5 if svc.month>=10 else 1)); billed=money(allowed*R.uniform(1.15,1.9)); expected=money(allowed*.85); denied=i in denied_ids; paid=0.0 if denied else money(expected*(.85 if R.random()<.035 else 1)); provider=R.choice(prov)
    claims.append(row(Claim_ID=ident('C',i,6),Member_ID=m['Member_ID'],Provider_ID=provider['Provider_ID'],Facility_ID=e['Facility_ID'] if e else provider['Facility_ID'],Encounter_ID=e['Encounter_ID'] if e else '',Service_Date=svc,Service_Type=typ,Billed_Amount=billed,Allowed_Amount=allowed,Expected_Payment=expected,Paid_Amount=paid,Claim_Status='Denied' if denied else 'Paid'))
den=[row(Denial_ID=ident('DN',i),Claim_ID=c['Claim_ID'],Denial_Date=min(c['Service_Date']+dt.timedelta(days=15),ASOF),Denial_Reason=R.choice(reasons),Open_Flag=int(R.random()<.65)) for i,c in enumerate((c for c in claims if c['Claim_Status']=='Denied'),1)]
# Pharmacy: 4 fills per member, intentionally overlapping for PDC teaching.
rx=[]
for m in mem:
    for k in range(4):
        rx.append(row(Rx_ID=ident('RX',len(rx)+1,6),Member_ID=m['Member_ID'],Drug_Class='Demo chronic therapy',Fill_Date=START+dt.timedelta(days=k*85+R.randint(0,22)),Days_Supply=R.choice([30,60,90]),Paid_Amount=money(R.uniform(15,250))))
app=[]
for i in range(1,10001):
    m=R.choice(mem); app.append(row(Appointment_ID=ident('A',i),Member_ID=m['Member_ID'],Provider_ID=m['PCP_ID'],Appointment_Date=day(),Status=R.choices(['Completed','No-show','Cancelled'],[76,16,8])[0],Wait_Days=R.randint(0,45)))
quality=[]
for m in mem:
    for measure in ['DEMO_PREVENTIVE','DEMO_CHRONIC']:
        eligible=1 if measure=='DEMO_PREVENTIVE' else m['Diabetes_Flag']; excluded=int(eligible and R.random()<.04); complete=int(eligible and not excluded and R.random()<.72)
        quality.append(row(Member_ID=m['Member_ID'],Provider_ID=m['PCP_ID'],Measure_ID=measure,Measure_Year=2025,Eligible_Flag=eligible,Excluded_Flag=excluded,Numerator_Flag=complete))
risk=[row(Member_ID=m['Member_ID'],Model_Year=2025,Base_Weight=.5,Diabetes_Weight=.25*m['Diabetes_Flag'],CHF_Weight=.45*m['CHF_Flag']) for m in mem]
exp=[row(Survey_ID=ident('S',i),Member_ID=(m:=R.choice(mem))['Member_ID'],Provider_ID=m['PCP_ID'],Survey_Date=day(),Rating=R.randint(1,5)) for i in range(1,2001)]
fin=[]
for year in [2023,2024,2025]:
    for mo in range(1,13):
        med=money(sum(c['Paid_Amount'] for c in claims if c['Service_Date'].month==mo)) if year==2025 else money(R.uniform(1.6e6,2.3e6)*(1 if year==2023 else 1.08)); pharmacy=money(sum(x['Paid_Amount'] for x in rx if x['Fill_Date'].month==mo)) if year==2025 else money(R.uniform(130000,220000)); fin.append(row(Month=D(year,mo,1),Member_Months=5000 if year==2025 else (4600 if year==2023 else 4800),Medical_Paid=med,Pharmacy_Paid=pharmacy,Premium=money((med+pharmacy)/R.uniform(.75,.9)),Budget_Medical=money(med*R.uniform(.90,1.08)),Demo_IBNR=money(med*.08)))
ref=[row(Code_Type='Measure',Code='DEMO_PREVENTIVE',Description='Fictional preventive care proxy; not HEDIS'),row(Code_Type='Measure',Code='DEMO_CHRONIC',Description='Fictional chronic care proxy; not HEDIS'),row(Code_Type='Benchmark',Code='READMIT_DEMO',Description='Illustrative 30-day unplanned return; not CMS'),row(Code_Type='Risk',Code='DEMO_RISK',Description='Illustrative additive weights; not CMS-HCC'),row(Code_Type='Finance',Code='DEMO_MLR',Description='Paid costs divided by premium; not regulatory MLR')]
data={'Members':mem,'Eligibility':el,'Providers':prov,'Facilities':fac,'Medical_Claims':claims,'Pharmacy_Claims':rx,'Encounters':enc,'Appointments':app,'Quality':quality,'Risk':risk,'Denials':den,'Finance':fin,'Experience':exp,'Reference':ref}
# Linked beginner cohort. Keep complete histories, all provider/facility dimensions.
ids={m['Member_ID'] for m in mem[:100]}; cids={c['Claim_ID'] for c in claims if c['Member_ID'] in ids}
practice={k:([r for r in v if r['Member_ID'] in ids] if 'Member_ID' in v[0] else [r for r in v if r['Claim_ID'] in cids] if k=='Denials' else v) for k,v in data.items()}
# Finance is enterprise scope, not cohort; keep distinct in guide.
def raw(d):
    p=[dict(x) for x in d['Providers']]; p[0]['Provider_Name']='  '+p[0]['Provider_Name'].upper()+'  '; p[1]['Specialty']=''; p.append(dict(p[2]));
    c=[dict(x) for x in d['Medical_Claims']]; c[0]['Provider_ID']='P_BAD'; c[1]['Service_Date']=''; c.append(dict(c[2])); return {'Providers_Raw':p,'Claims_Raw':c}
for scope,d in [('data',data),('practice',practice)]:
    for k,v in (d|raw(d)).items(): write(P/scope/(k+'.csv'),v)
# Control totals independently computed from canonical Python records.
def controls(d):
    m=d['Members']; e=d['Eligibility']; c=d['Medical_Claims']; a=d['Appointments']; q=d['Quality']; en=d['Encounters']; dnm=sum(x['Eligible_Flag']-x['Excluded_Flag'] for x in q); n=sum(x['Numerator_Flag'] for x in q); mm=sum(x['Member_Month'] for x in e); paid=money(sum(x['Paid_Amount'] for x in c)); cohort=C.defaultdict(list)
    for x in en: cohort[x['Member_ID']].append(x)
    for v in cohort.values(): v.sort(key=lambda x:x['Admission_Date'])
    eligible=[x for x in en if x['Discharge_Date']<=END-dt.timedelta(days=30)]
    readmit=sum(any(0<(y['Admission_Date']-x['Discharge_Date']).days<=30 and y['Planned_Flag']==0 for y in cohort[x['Member_ID']]) for x in eligible)
    out=[('Members',len(m)),('Member months',mm),('Medical claim rows',len(c)),('Billed amount',money(sum(x['Billed_Amount'] for x in c))),('Allowed amount',money(sum(x['Allowed_Amount'] for x in c))),('Paid amount',paid),('Medical paid PMPM',round(paid/mm,6)),('Denied claims',len(d['Denials'])),('Denial rate',round(len(d['Denials'])/len(c),8)),('Encounters',len(en)),('Mean LOS days',round(statistics.mean((x['Discharge_Date']-x['Admission_Date']).days for x in en),6)),('Readmission index discharges',len(eligible)),('Index discharges with unplanned return',readmit),('Educational readmission rate',round(readmit/len(eligible),8)),('Scheduled noncancelled appointments',sum(x['Status']!='Cancelled' for x in a)),('No-shows',sum(x['Status']=='No-show' for x in a)),('Quality denominator',dnm),('Quality numerator',n),('Educational quality rate',round(n/dnm,8)),('Pharmacy paid',money(sum(x['Paid_Amount'] for x in d['Pharmacy_Claims']))),('Mean demo risk',round(statistics.mean(x['Base_Weight']+x['Diabetes_Weight']+x['CHF_Weight'] for x in d['Risk']),6))]
    return out
checks=[]
def chk(name,ok): checks.append(row(Check=name,Status='PASS' if ok else 'FAIL')); assert ok,name
for scope,d in [('Full',data),('Practice',practice)]:
    for k,key in [('Members','Member_ID'),('Providers','Provider_ID'),('Facilities','Facility_ID'),('Medical_Claims','Claim_ID'),('Pharmacy_Claims','Rx_ID'),('Encounters','Encounter_ID'),('Appointments','Appointment_ID'),('Denials','Denial_ID'),('Experience','Survey_ID'),('Risk','Member_ID'),('Finance','Month')]: chk(scope+' unique '+k,len({x[key] for x in d[k]})==len(d[k]))
    for k,keys in [('Eligibility',('Member_ID','Month')),('Quality',('Member_ID','Measure_ID','Measure_Year'))]: chk(scope+' unique '+k,len({tuple(x[a] for a in keys) for x in d[k]})==len(d[k]))
    for k,v in d.items():
        for field,parent,pk in [('Member_ID','Members','Member_ID'),('Provider_ID','Providers','Provider_ID'),('PCP_ID','Providers','Provider_ID'),('Facility_ID','Facilities','Facility_ID'),('Claim_ID','Medical_Claims','Claim_ID'),('Encounter_ID','Encounters','Encounter_ID')]:
            if field in v[0] and k!=parent:
                keys={x[pk] for x in d[parent]}; chk(scope+' '+k+'.'+field+' foreign key',all(x[field] in keys or (field=='Encounter_ID' and x[field]=='') for x in v))
    chk(scope+' payment bounds',all(0<=x['Paid_Amount']<=x['Expected_Payment']<=x['Allowed_Amount']<=x['Billed_Amount'] for x in d['Medical_Claims']))
    chk(scope+' denied claim exact coverage',{x['Claim_ID'] for x in d['Denials']}=={x['Claim_ID'] for x in d['Medical_Claims'] if x['Claim_Status']=='Denied'})
    chk(scope+' quality flags',all(0<=x['Numerator_Flag']<=x['Eligible_Flag']-x['Excluded_Flag'] for x in d['Quality']))
    elig={(x['Member_ID'],x['Month'].month) for x in d['Eligibility']}; chk(scope+' service month eligibility',all((x['Member_ID'],x['Service_Date'].month) in elig and x['Service_Date'].year==2025 for x in d['Medical_Claims']))
    chk(scope+' encounter dates',all(START<=x['Admission_Date']<x['Discharge_Date']<=END for x in d['Encounters']))
    rr=raw(d); chk(scope+' raw provider duplicate',len(rr['Providers_Raw'])==len(d['Providers'])+1 and len({x['Provider_ID'] for x in rr['Providers_Raw']})==len(d['Providers'])); chk(scope+' raw claim duplicate',len(rr['Claims_Raw'])==len(d['Medical_Claims'])+1 and len({x['Claim_ID'] for x in rr['Claims_Raw']})==len(d['Medical_Claims'])); chk(scope+' raw planted exceptions',sum(x['Provider_ID']=='P_BAD' for x in rr['Claims_Raw'])==1 and sum(x['Service_Date']=='' for x in rr['Claims_Raw'])==1 and sum(x['Specialty']=='' for x in rr['Providers_Raw'])==1)
for f in fin[-12:]: chk('Finance reconciles '+str(f['Month']),f['Medical_Paid']==money(sum(x['Paid_Amount'] for x in claims if x['Service_Date'].month==f['Month'].month)) and f['Pharmacy_Paid']==money(sum(x['Paid_Amount'] for x in rx if x['Fill_Date'].month==f['Month'].month)))
write(P/'validation_checks.csv',checks)
write(P/'control_totals.csv',[row(Metric=a,Full=b,Practice=c) for (a,b),(_,c) in zip(controls(data),controls(practice))])
write(P/'record_counts.csv',[row(Dataset=k,Full=len(v),Practice=len(practice[k])) for k,v in data.items()]+[row(Dataset=k,Full=len(v),Practice=len(raw(practice)[k])) for k,v in raw(data).items()])
# Split clean claims into monthly files for Chapter 7.
(P/'monthly_claims').mkdir(exist_ok=True)
for mo in range(1,13): write(P/'monthly_claims'/f'claims_2025_{mo:02}.csv',[c for c in claims if c['Service_Date'].month==mo])
print(len(checks), 'checks passed'); print([(k,len(v),len(practice[k])) for k,v in data.items()]); print(controls(data))
