"""Run against a disposable running demo; creates fictional accounts."""
import json, urllib.request, urllib.error, uuid
BASE='http://localhost:8080/api/'
def call(path, method='GET', data=None, token=None, expected=200):
    headers={'Content-Type':'application/json'}
    if token: headers['Authorization']='Bearer '+token
    req=urllib.request.Request(BASE+path, data=None if data is None else json.dumps(data).encode(),headers=headers,method=method)
    try:
        with urllib.request.urlopen(req,timeout=10) as r: status=r.status; result=json.load(r)
    except urllib.error.HTTPError as e: status=e.code; result=json.load(e)
    assert status==expected,(path,status,result)
    return result
assert call('health')['status']=='ok'
call('state',expected=401)
def account(role):
    data={'email':uuid.uuid4().hex+'@example.invalid','password':'fictional-test-password','role':role}
    call('register','POST',data,expected=201)
    return data['email'],call('login','POST',data)['token']
_,patient=account('patient'); email,caregiver=account('caregiver')
call('state',token=caregiver,expected=403)
s=call('state',token=patient); s['consent']=True
saved=call('state','PUT',s,patient); assert saved['revision']==s['revision']+1
call('state','PUT',s,patient,409)
call('share','POST',{'email':email},patient)
assert len(call('shared',token=caregiver))==1
saved['consent']=False; call('state','PUT',saved,patient)
assert call('shared',token=caregiver)==[]
call('logout','POST',token=patient); call('state',token=patient,expected=401)
print('Smoke tests passed')
_,other=account('patient')
assert call('state',token=other)['records']==[]
call('audit',token=caregiver,expected=403)
assert call('audit',token=other)==[]
print('Additional isolation checks passed')
