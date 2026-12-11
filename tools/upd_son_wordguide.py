# Cập nhật sơn theo "Hướng dẫn thi công sơn cho công nhân" (Word, 11/11/2026) - ưu tiên hơn Excel
import json
d=json.load(open('spools.json'));it=d['items']
CS={'LNG':'RAL 9016','NG':'RAL 9016','FG':'RAL 9016','D':'RAL 9016','NI':'RAL 7038','IA':'RAL 5012','PA':'RAL 5012','GW':'RAL 4008','DI':'RAL 8002'}
log={'fg6014':[], 'imt_trim':[], 'dash':[], 'fill':[]}
for k,v in it.items():
    inox='316' in v[3]
    if len(v)==17:
        if v[15]=='CS-MT' and v[4]=='FG' and v[14]=='RAL 6014': v[14]='RAL 9016'; log['fg6014'].append(k)
        elif v[15]=='I-MT' and v[4]=='TRIM' and v[14]=='RAL 9016': v[14]="As per maker's"; log['imt_trim'].append(k)
        elif v[15]=='-' and v[16]=='Y' and v[4]=='NG':
            if v[10].startswith('Không sơn'): v[16]='N'
            else: v[15]='TBC-OK'; v[14]='RAL 9010'
            log['dash'].append(k)
    else:
        v+= ['','']  # zone, ưu tiên: không có trong Excel -> để trống
        painted=not v[10].startswith('Không sơn')
        if inox:
            if painted: v+= ['RAL 7004' if v[4]=='NI' else 'RAL 9010','TBC-OK','Y']
            else: v+=['-','-','N']
        else:
            if v[4]=='PW': v+=["As per maker's",'I-MT','Y']
            else: v+=[CS[v[4]],'CS-MT','Y']
        log['fill'].append(k)
json.dump(d,open('spools.json','w'),ensure_ascii=False,separators=(',',':'))
print({a:len(b) for a,b in log.items()})
print(log['fg6014'],log['imt_trim'],log['dash'])
