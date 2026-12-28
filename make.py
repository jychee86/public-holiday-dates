# Makes holidays.json from the open-source "holidays" library (MIT), with our own corrections and names.
import sys,re,json,datetime
import holidays
from holidays.constants import PUBLIC,OPTIONAL
OUT=sys.argv[1];TODAY=sys.argv[2] if len(sys.argv)>2 else datetime.date.today().isoformat()
YEARS=range(2026,int(TODAY[:4])+11)
# The last year for which Malaysia's official list is in the library. Later years are early estimates.
OK=2027
while OK+1 in YEARS and not any('Eid al-Fitr' in v and 'estimated' in v for v in holidays.country_holidays('MY',subdiv='KUL',years=OK+1,language='en_US').values()):OK+=1
MY='JHR KDH KTN KUL LBN MLK NSN PHG PJY PLS PNG PRK SBH SGR SWK TRG'.split();AU='ACT NSW NT QLD SA TAS VIC WA'.split()
N={ # library name: English, Chinese
"New Year's Day":("New Year’s Day","元旦"),"Good Friday":("Good Friday","耶稣受难日"),"Christmas Day":("Christmas Day","圣诞节"),"Christmas Eve":("Christmas Eve","平安夜"),"Boxing Day":("Boxing Day","节礼日"),"Labor Day":("Labour Day","劳动节"),"Labour Day":("Labour Day","劳动节"),"National Day":("National Day","国庆日"),
"Easter Monday":("Easter Monday","复活节星期一"),"Easter Saturday":("Easter Saturday","复活节星期六"),"Easter Sunday":("Easter Sunday","复活节")}
P={'MY':{"Thaipusam":("Thaipusam","大宝森节"),"Federal Territory Day":("Federal Territory Day","联邦直辖区日"),"Chinese New Year":("Chinese New Year","农历新年"),"Chinese New Year (Second Day)":("Chinese New Year, second day","农历新年（初二）"),"Nuzul Al-Quran Day":("Nuzul Al-Quran","可兰经降世日"),
"Eid al-Fitr":("Hari Raya Puasa","开斋节"),"Eid al-Fitr (Second Day)":("Hari Raya Puasa, second day","开斋节（次日）"),"Eid al-Fitr (Third Day)":("Hari Raya Puasa, third day","开斋节（第三天）"),"Eid al-Fitr (additional holiday)":("Hari Raya Puasa, extra holiday","开斋节额外假期"),
"Eid al-Adha":("Hari Raya Haji","哈芝节"),"Eid al-Adha (Second Day)":("Hari Raya Haji, second day","哈芝节（次日）"),"Day of Arafah":("Day of Arafah","阿拉法日"),"Vesak Day":("Wesak Day","卫塞节"),"Islamic New Year":("Awal Muharram","回历新年"),"Birthday of HM Yang di-Pertuan Agong":("Yang di-Pertuan Agong’s Birthday","国家元首华诞"),
"Prophet Muhammad's Birthday":("Prophet Muhammad’s Birthday","先知穆罕默德诞辰"),"Malaysia Day":("Malaysia Day","马来西亚日"),"Diwali":("Deepavali","屠妖节"),"Isra' and Mi'raj":("Israk and Mikraj","登霄节"),"Beginning of Ramadan":("Awal Ramadan","斋戒月首日"),"Pesta Kaamatan":("Kaamatan Festival","丰收节"),"Dayak Festival Day":("Gawai Dayak","达雅节"),
"George Town Heritage Day":("George Town World Heritage Day","乔治市入遗纪念日"),"Declaration of Independence Day":("Declaration of Independence Day","独立宣布纪念日"),"Sarawak Independence Day":("Sarawak Independence Day","砂拉越独立日"),"The Sultan of Johor Hol":("Hari Hol of the late Sultan Iskandar","柔佛先王忌辰纪念日"),"The Sultan of Pahang Hol":("Hari Hol of the late Sultan Ahmad Shah","彭亨先王忌辰纪念日"),
"Anniversary of the Installation of the Sultan of Terengganu":("Sultan of Terengganu’s Installation Day","登嘉楼苏丹登基纪念日"),"Birthday of The Sultan of Kedah":("Sultan of Kedah’s Birthday","吉打苏丹华诞"),"Birthday of The Sultan of Selangor":("Sultan of Selangor’s Birthday","雪兰莪苏丹华诞"),"Birthday of the Sultan of Johor":("Sultan of Johor’s Birthday","柔佛苏丹华诞"),"Birthday of the Sultan of Kelantan":("Sultan of Kelantan’s Birthday","吉兰丹苏丹华诞"),
"Birthday of the Sultan of Negeri Sembilan":("Yang di-Pertuan Besar of Negeri Sembilan’s Birthday","森美兰严端华诞"),"Birthday of the Sultan of Pahang":("Sultan of Pahang’s Birthday","彭亨苏丹华诞"),"Birthday of the Sultan of Perak":("Sultan of Perak’s Birthday","霹雳苏丹华诞"),"Birthday of the Sultan of Terengganu":("Sultan of Terengganu’s Birthday","登嘉楼苏丹华诞"),"Birthday of the Raja of Perlis":("Raja of Perlis’s Birthday","玻璃市拉惹华诞"),
"Birthday of the Governor of Malacca":("Governor of Melaka’s Birthday","马六甲州元首华诞"),"Birthday of the Governor of Penang":("Governor of Penang’s Birthday","槟州元首华诞"),"Birthday of the Governor of Sabah":("Governor of Sabah’s Birthday","沙巴州元首华诞"),"Birthday of the Governor of Sarawak":("Governor of Sarawak’s Birthday","砂拉越州元首华诞")},
'SG':{"Chinese New Year":("Chinese New Year","农历新年"),"Eid al-Fitr":("Hari Raya Puasa","开斋节"),"Eid al-Adha":("Hari Raya Haji","哈芝节"),"Vesak Day":("Vesak Day","卫塞节"),"Diwali":("Deepavali","屠妖节")},
'HK':{'The day following Tomb-Sweeping Day':('Day after Ching Ming Festival', '清明节翌日'),'The day following Easter Monday':('Day after Easter Monday', '复活节星期一翌日'),"The day following the Buddha's Birthday":('Day after the Birthday of the Buddha', '佛诞翌日'),'The day following Double Ninth Festival':('Day after Chung Yeung Festival', '重阳节翌日'),'The day following Dragon Boat Festival':('Day after Tuen Ng Festival', '端午节翌日'),'The day following National Day':('Day after National Day', '国庆日翌日'),'The day following Hong Kong S.A.R. Establishment Day':('Day after HKSAR Establishment Day', '香港特别行政区成立纪念日翌日'),'The day following Labor Day':('Day after Labour Day', '劳动节翌日'),'The second weekday after Christmas Day':('Second weekday after Christmas', '圣诞节后第二个工作日'),"The day following New Year's Day":('Day after New Year’s Day', '元旦翌日'),"Chinese New Year":("Lunar New Year’s Day","农历年初一"),"The second day of Chinese New Year":("Second day of Lunar New Year","农历年初二"),"The third day of Chinese New Year":("Third day of Lunar New Year","农历年初三"),"The fourth day of Chinese New Year":("Fourth day of Lunar New Year","农历年初四"),"Tomb-Sweeping Day":("Ching Ming Festival","清明节"),"The Buddha's Birthday":("Birthday of the Buddha","佛诞"),"Dragon Boat Festival":("Tuen Ng Festival","端午节"),"Hong Kong S.A.R. Establishment Day":("HKSAR Establishment Day","香港特别行政区成立纪念日"),
"The Day following Mid-Autumn Festival":("Day after Mid-Autumn Festival","中秋节翌日"),"The Second Day following Mid-Autumn Festival":("Second day after Mid-Autumn Festival","中秋节后第二日"),"Double Ninth Festival":("Chung Yeung Festival","重阳节"),"The day following Good Friday":("Day after Good Friday","耶稣受难日翌日"),"The first weekday after Christmas Day":("First weekday after Christmas","圣诞节后首个工作日")},
'TW':{"Founding Day of the Republic of China":("Founding Day / New Year’s Day","开国纪念日（元旦）"),"Chinese New Year's Eve":("Lunar New Year’s Eve","农历除夕"),"Chinese New Year":("Lunar New Year","春节"),"Peace Memorial Day":("Peace Memorial Day","和平纪念日"),"Children's Day":("Children’s Day","儿童节"),"Tomb-Sweeping Day":("Tomb-Sweeping Day","清明节"),"Dragon Boat Festival":("Dragon Boat Festival","端午节"),"Mid-Autumn Festival":("Mid-Autumn Festival","中秋节"),"Confucius' Birthday":("Teachers’ Day","教师节"),"Taiwan Restoration and Guningtou Victory Memorial Day":("Taiwan Restoration Day","台湾光复节"),"Constitution Day":("Constitution Day","行宪纪念日")},
'CN':{"Chinese New Year's Eve":("Lunar New Year’s Eve","农历除夕"),"Chinese New Year (Spring Festival)":("Spring Festival","春节"),"Tomb-Sweeping Day":("Qingming Festival","清明节"),"Dragon Boat Festival":("Dragon Boat Festival","端午节"),"Mid-Autumn Festival":("Mid-Autumn Festival","中秋节"),"National Day":("National Day","国庆节")},
'AU':{"Australia Day":("Australia Day","澳大利亚日"),"ANZAC Day":("Anzac Day","澳新军团日"),"King's Birthday":("King’s Birthday","英王诞辰"),"Canberra Day":("Canberra Day","堪培拉日"),"Reconciliation Day":("Reconciliation Day","和解日"),"May Day":("May Day","五一节"),"Picnic Day":("Picnic Day","野餐日"),"Adelaide Cup Day":("Adelaide Cup Day","阿德莱德杯赛马日"),"Proclamation Day":("Proclamation Day","宣言日"),"Eight Hours Day":("Eight Hours Day","八小时工作日"),"Friday before the AFL Grand Final":("Friday before the AFL Grand Final","澳式足球总决赛前的星期五"),"Melbourne Cup Day":("Melbourne Cup Day","墨尔本杯赛马日"),"Western Australia Day":("Western Australia Day","西澳日")}}
# The library is a month out for Deepavali in 2028 and 2036. These follow published almanacs for the southern date.
DEEP={2028:(10,17),2029:(11,5),2030:(10,26),2031:(11,13),2032:(11,2),2033:(10,22),2034:(11,9),2035:(10,30),2036:(10,18)}
MOON=('Deepavali','Hari Raya','Ramadan','Muharram','Prophet','Israk','Nuzul','Arafah','Thaipusam','Wesak','Vesak')
names=[];seen={};unknown=set()
def idx(en,zh):
    k=(en,zh)
    if k not in seen:seen[k]=len(names);names.append([en,zh])
    return seen[k]
def ours(c,y,src):
    # Use the almanac date while the year is an estimate, or when the library is weeks away from it.
    if y not in DEEP:return False
    lib=[d for d,v in src.items() if v.startswith('Diwali') and 'observed' not in v]
    return y>OK or not lib or abs((lib[0]-datetime.date(y,*DEEP[y])).days)>5
def region(c,sub,y):
    kw={'subdiv':sub} if sub else {}
    if c=='HK':kw['categories']=(OPTIONAL,) # this is Hong Kong's general holiday list
    rows={}
    src=dict(sorted(holidays.country_holidays(c,years=y,language='en_US',**kw).items()))
    last=None
    for d,v in src.items():
        if d.year!=y:continue
        for raw in v.split('; '):
            est='estimated' in raw;rep='observed' in raw
            base=re.sub(r' \((observed|estimated|observed, estimated)\)','',raw)
            if base.startswith('Day off'):
                near=min((x for x in src if not src[x].startswith('Day off')),key=lambda x:abs((x-d).days))
                base=re.sub(r' \((observed|estimated|observed, estimated)\)','',src[near].split('; ')[0]);rep=False
            if c=='CN':rep=False
            pair=P[c].get(base) or N.get(base)
            if not pair:unknown.add(c+': '+base);pair=(base,base) # still shown, in English, until a Chinese name is added
            en,zh=pair
            if en=='Deepavali' and ours(c,y,src):continue
            if c=='TW' and base=="Chinese New Year's Eve" and src.get(d+datetime.timedelta(1),'').startswith("Chinese New Year's Eve"):en,zh='Day before Lunar New Year’s Eve','小年夜'
            if c=='AU' and sub=='TAS' and en=='Easter Sunday':continue
            moon=en.startswith(MOON) or any(m in en for m in MOON)
            maybe=est or 'AFL' in en or (y>OK and moon) or (c=='MY' and y<=OK and en.startswith(('Deepavali','Hari Raya','Awal Ramadan'))) or (c=='MY' and rep)
            rows.setdefault(d,[]).append((idx(en,zh),rep,maybe))
    if c in('MY','SG') and ours(c,y,src) and sub!='SWK':
        d=datetime.date(y,*DEEP[y]);rows.setdefault(d,[]).append((idx('Deepavali','屠妖节'),False,True))
        # replacement day: Sunday moves to Monday; Kelantan and Terengganu move Saturday to Sunday; Kedah none
        if (d.weekday()==5 and sub in('KTN','TRG')) or (d.weekday()==6 and sub not in('KDH','KTN','TRG')):rows.setdefault(d+datetime.timedelta(1),[]).append((idx('Deepavali','屠妖节'),True,True))
    if c=='AU' and sub=='ACT' and y==2027:rows.setdefault(datetime.date(2027,4,25),[]).append((idx('Anzac Day','澳新军团日'),False,False))
    out=[]
    for d in sorted(rows):
        done=set()
        for i,r,m in rows[d]:
            if (i,r) in done:continue
            done.add((i,r));out.append(d.strftime('%m%d')+'.'+str(i)+('r' if r else '')+('~' if m else ''))
    return ','.join(out)
p={}
for c,subs in (('MY',MY),('SG',['']),('HK',['']),('TW',['']),('CN',['']),('AU',AU)):
    for s in subs:p[c+('-'+s if s else '')]={str(y):region(c,s,y) for y in YEARS}
data={'v':TODAY,'ok':OK,'from':YEARS[0],'to':YEARS[-1],'n':names,'p':p}
if unknown:data['unknown']=sorted(unknown)
open(OUT,'w',encoding='utf-8').write(json.dumps(data,ensure_ascii=False,separators=(',',':')))
print(len(json.dumps(data,ensure_ascii=False)),'chars',len(names),'names',holidays.__version__)
