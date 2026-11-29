import os, hashlib, secrets, hmac
from fastapi import Depends, HTTPException, Header
from typing import Literal
from contextlib import asynccontextmanager
import psycopg
from psycopg.types.json import Jsonb
from fastapi import FastAPI
from pydantic import BaseModel, Field

class Reading(BaseModel):
    text: str = Field(min_length=1, max_length=100, pattern=r'^(BP [0-9]{2,3}/[0-9]{2,3} mmHg|Glucose [0-9]{2,3} mg/dL)$')
    at: int = Field(gt=0, le=4102444800000)

class Reminder(BaseModel):
    text: str = Field(min_length=1, max_length=120)
    at: int = Field(gt=0, le=4102444800000)
    done: bool = False

class Medicine(BaseModel):
    name: str = Field(min_length=1,max_length=100)
    time: str = Field(pattern=r"^(?:[01][0-9]|2[0-3]):[0-5][0-9]$")

class State(BaseModel):
    records: list[Reading] = Field(default_factory=list, max_length=1000)
    reminders: list[Reminder] = Field(default_factory=list, max_length=1000)
    consent: bool = False
    medicines: list[Medicine] = Field(default_factory=list, max_length=100)


def connect():
    return psycopg.connect(os.environ['DATABASE_URL'], connect_timeout=5)

@asynccontextmanager
async def lifespan(app):
    with connect() as db:
        db.execute('CREATE TABLE IF NOT EXISTS demo_state (id integer PRIMARY KEY CHECK (id = 1), payload jsonb NOT NULL)')
        db.execute("CREATE TABLE IF NOT EXISTS accounts (id text PRIMARY KEY, email text UNIQUE NOT NULL, password text NOT NULL, role text NOT NULL)")
        db.execute("CREATE TABLE IF NOT EXISTS sessions (token text PRIMARY KEY, account text REFERENCES accounts(id) ON DELETE CASCADE, expires timestamptz NOT NULL)")
        db.execute("CREATE TABLE IF NOT EXISTS patient_state (id text PRIMARY KEY REFERENCES accounts(id), payload jsonb NOT NULL)")
        db.execute("CREATE TABLE IF NOT EXISTS sharing (patient text REFERENCES accounts(id), caregiver text REFERENCES accounts(id), PRIMARY KEY(patient, caregiver))")
    yield

app = FastAPI(title='BoloCare local demo', lifespan=lifespan, docs_url='/api/docs', openapi_url='/api/openapi.json')

@app.get('/api/health')
def health():
    with connect() as db:
        db.execute('SELECT 1')
    return {'status': 'ok'}

class Credentials(BaseModel):
    email: str = Field(min_length=3,max_length=254)
    password: str = Field(min_length=12,max_length=128)
    role: Literal['patient','caregiver'] = 'patient'

class Share(BaseModel):
    email: str = Field(min_length=3,max_length=254)


def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()

def password_hash(password, salt):
    return hashlib.scrypt(password.encode(), salt=bytes.fromhex(salt), n=16384, r=8, p=1).hex()

def identity(authorization: str = Header(default='')):
    if not authorization.startswith('Bearer '):
        raise HTTPException(401, 'Sign in required')
    with connect() as db:
        row=db.execute('SELECT a.id,a.role FROM sessions s JOIN accounts a ON a.id=s.account WHERE s.token=%s AND s.expires>now()', (digest(authorization[7:]),)).fetchone()
    if not row: raise HTTPException(401,'Session expired')
    return row

def patient(user=Depends(identity)):
    if user[1]!='patient': raise HTTPException(403,'Patient only')
    return user[0]

@app.post('/api/register',status_code=201)
def register(c: Credentials):
    salt=secrets.token_hex(16)
    with connect() as db:
        row=db.execute('INSERT INTO accounts VALUES (%s,%s,%s,%s) ON CONFLICT(email) DO NOTHING RETURNING id',(secrets.token_hex(16),c.email.strip().lower(),salt+':'+password_hash(c.password,salt),c.role)).fetchone()
        if not row: raise HTTPException(409,'Account exists')
    return {'ok':True}

@app.post('/api/login')
def login(c: Credentials):
    with connect() as db:
        row=db.execute('SELECT id,password,role FROM accounts WHERE email=%s',(c.email.strip().lower(),)).fetchone()
        if not row: raise HTTPException(401,'Invalid credentials')
        salt,stored=row[1].split(':')
        if not hmac.compare_digest(stored,password_hash(c.password,salt)): raise HTTPException(401,'Invalid credentials')
        token=secrets.token_urlsafe(32)
        db.execute("INSERT INTO sessions VALUES (%s,%s,now()+interval '8 hours')",(digest(token),row[0]))
    return {'token':token,'role':row[2]}

@app.post('/api/logout')
def logout(authorization: str=Header(default=''), user=Depends(identity)):
    with connect() as db: db.execute('DELETE FROM sessions WHERE token=%s',(digest(authorization[7:]),))
    return {'ok':True}

@app.get('/api/state',response_model=State)
def get_state(uid=Depends(patient)):
    with connect() as db:
        row=db.execute('SELECT payload FROM patient_state WHERE id=%s',(uid,)).fetchone()
    return row[0] if row else State()

@app.put('/api/state',response_model=State)
def put_state(state: State,uid=Depends(patient)):
    with connect() as db:
        db.execute('INSERT INTO patient_state VALUES (%s,%s) ON CONFLICT(id) DO UPDATE SET payload=EXCLUDED.payload',(uid,Jsonb(state.model_dump())))
        if not state.consent: db.execute('DELETE FROM sharing WHERE patient=%s',(uid,))
    return state

@app.post('/api/share')
def share(data: Share,uid=Depends(patient)):
    with connect() as db:
        row=db.execute('SELECT payload FROM patient_state WHERE id=%s FOR UPDATE',(uid,)).fetchone()
        if not row or not row[0].get('consent'): raise HTTPException(403,'Enable consent first')
        target=db.execute("SELECT id FROM accounts WHERE email=%s AND role='caregiver'",(data.email.strip().lower(),)).fetchone()
        if not target: raise HTTPException(404,'Caregiver not found')
        db.execute('INSERT INTO sharing VALUES (%s,%s) ON CONFLICT DO NOTHING',(uid,target[0]))
    return {'ok':True}

@app.get('/api/shared')
def shared(user=Depends(identity)):
    if user[1]!='caregiver': raise HTTPException(403,'Caregiver only')
    with connect() as db:
        rows=db.execute("SELECT a.email,p.payload FROM sharing s JOIN accounts a ON a.id=s.patient JOIN patient_state p ON p.id=s.patient WHERE s.caregiver=%s AND p.payload->>'consent'='true'",(user[0],)).fetchall()
    return [{'patient':email,'records':payload.get('records',[]),'reminders':payload.get('reminders',[])} for email,payload in rows]
