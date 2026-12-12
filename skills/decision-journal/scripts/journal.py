"""Explicit personal decision log. One immutable JSON file per event. No automatic import."""
import datetime as dt
import hashlib
import json
import os
import re
import sys
import tempfile
from pathlib import Path

def private_root():
    return Path.home()/'Documents'/'Codex'/'Дневник решений'

SCOPES = {'trading', 'business', 'personal', 'student'}
ORIGINAL = {'decision','reason','expected','criterion','alternatives','constraints','check_on','source','retrospective'}
FOLLOWUP = {'observed','action_detail','outcome','evidence','correction','next_step','source'}
COMMON = {'action','scope','subject','id','confirmed','date'}


def date(value):
    if not isinstance(value, str) or not re.fullmatch(r'\d{4}-\d\d-\d\d',value):
        raise ValueError('Use YYYY-MM-DD')
    return dt.date.fromisoformat(value).isoformat()


def identifier(s):
    if not isinstance(s,str) or not re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9_-]{0,62}',s):
        raise ValueError('Use a short neutral id, not a path or name')
    return s.lower()


def normal(item):
    return json.dumps(item,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()


def fingerprint(item):
    return hashlib.sha256(normal(item)).hexdigest()


def safe_path(root,*parts):
    p=root
    for part in ('',*parts):
        p=p/part
        if p.is_symlink() or p.resolve()!=p.absolute():
            raise ValueError('Unexpected storage location')
    return p


def check_payload(q):
    create=q['action']=='record'
    permitted=ORIGINAL if create else FOLLOWUP
    if set(q)-COMMON-permitted:
        raise ValueError('Unexpected fields or attempt to change the original')
    values={}
    for k in permitted.intersection(q):
        v=q[k]
        if k=='retrospective':
            if type(v) is not bool:raise ValueError('retrospective: true or false')
        elif not isinstance(v,str) or not v.strip() or len(v)>12000:
            raise ValueError('Missing or too long text')
        if k=='check_on':date(v)
        values[k]=v
    if create and not values.get('decision'):raise ValueError('Decision required')
    if not create and not (set(values)-{'source'}):raise ValueError('No new observation')
    return values


def read_event(file,scope,owner,ident,op):
    if file.is_symlink() or file.stat().st_size>1000000:raise ValueError('Check record')
    obj=json.loads(file.read_text(encoding='utf-8'))
    if not isinstance(obj,dict):raise ValueError('Invalid event')
    check=obj.pop('digest')
    if fingerprint(obj)!=check or (obj['id'],obj['scope'],obj.get('subject'),obj['action'])!=(ident,scope,owner,op):
        raise ValueError('Unexpected record or changed file')
    date(obj['date'])
    if op=='review' and file.name!='review-'+fingerprint({k:v for k,v in obj.items() if k!='saved_at'})+'.json':raise ValueError('Wrong review id')
    return obj


def timeline(folder,scope,owner,ident):
    d=safe_path(folder,'item-'+identifier(ident))
    src=read_event(safe_path(d,'decision.json'),scope,owner,ident,'record')
    events=[read_event(f,scope,owner,ident,'review') for f in d.glob('review-*.json')]
    return dict(original=src,reviews=sorted(events,key=lambda e:(e['date'],e['saved_at'])))


def persist(file,event):
    data=normal(dict(event,digest=fingerprint(event)))
    file.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(dir=file.parent)
    try:
        with os.fdopen(fd,'wb') as f:
            f.write(data);f.flush();os.fsync(f.fileno())
        os.link(tmp,file)
    finally:
        Path(tmp).unlink(missing_ok=True)
    if file.read_bytes()!=data:raise ValueError('Could not verify save')


def dispatch(q):
    root=private_root()
    if not isinstance(q,dict):raise ValueError('JSON object required')
    op=q['action']
    scope=q['scope']
    if scope not in SCOPES:raise ValueError('Unknown scope')
    subject=identifier(q.get('subject')) if scope=='student' else None
    if not subject and 'subject' in q:raise ValueError('Only student scope supports subject')
    folder=safe_path(root,scope,*(['person-'+subject] if subject else []))
    if op in ('list','show','compare'):
        arg={'list':{'since','until','limit','offset'},'show':{'id'},'compare':{'ids'}}[op]
        if set(q)-{'scope','action','subject'}-arg:raise ValueError('Unknown filter')
        if op=='show':return timeline(folder,scope,subject,q['id'])
        if op=='compare':
            keys=q['ids']
            if not isinstance(keys,list) or len(keys)!=2 or identifier(keys[0])==identifier(keys[1]):raise ValueError('Two distinct ids required')
            return [timeline(folder,scope,subject,i) for i in keys]
        start,end=date(q.get('since','0001-01-01')),date(q.get('until','9999-12-31'))
        limit,offset=q.get('limit',20),q.get('offset',0)
        if start>end or type(limit)!=int or not 1<=limit<=100 or type(offset)!=int or offset<0:
            raise ValueError('Check range')
        rows=[];skipped=0
        for d in folder.glob('item-*'):
            try:
                entry=timeline(folder,scope,subject,d.name[5:])
                e=entry['original']
                if start<=e['date']<=end:
                    rows.append(dict(id=e['id'],date=e['date'],decision=e['decision'][:150],reviews=len(entry['reviews'])))
            except (ValueError,TypeError,KeyError,OSError):
                skipped+=1
        rows.sort(key=lambda t:(t['date'],t['id']),reverse=True)
        return dict(total=len(rows),items=rows[offset:offset+limit],skipped=skipped,next_offset=offset+limit if offset+limit<len(rows) else None)
    if op not in ('record','review') or q.get('confirmed') is not True:
        raise ValueError('Explicit save request required')
    event=dict(action=op,scope=scope,subject=subject,id=identifier(q['id']),date=date(q['date']),**check_payload(q))
    d=safe_path(folder,'item-'+event['id'])
    if op=='review':
        original=read_event(safe_path(d,'decision.json'),scope,subject,event['id'],'record')
        if event['date']<original['date']:raise ValueError('Review predates decision')
    # Timestamp independent deduplication: constrain event names to a content key.
    key=fingerprint(event)
    dest=safe_path(d,'decision.json' if op=='record' else 'review-'+key+'.json')
    try:
        persist(dest,{**event,'saved_at':dt.datetime.now(dt.timezone.utc).isoformat()})
    except FileExistsError:
        old=read_event(dest,scope,subject,event['id'],op)
        old.pop('saved_at')
        if old!=event:raise ValueError('Original is immutable; choose a different id or use review')
        return dict(id=event['id'],saved=False,status='duplicate')
    return dict(id=event['id'],saved=True,status=op)


if __name__=='__main__':
    os.umask(0o077)
    def unique(pairs):
        if len(dict(pairs))!=len(pairs):raise ValueError('Duplicate field')
        return dict(pairs)
    try:
        print(json.dumps(dispatch(json.load(sys.stdin,object_pairs_hook=unique)),ensure_ascii=False))
    except (ValueError,KeyError,OSError,TypeError) as e:
        print(json.dumps({'error':str(e) if type(e) is ValueError else 'Check record, scope and input'}),file=sys.stderr)
        sys.exit(2)
