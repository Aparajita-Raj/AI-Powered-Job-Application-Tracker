from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from pathlib import Path
import sqlite3, re
app=FastAPI(title="CareerPilot")
Path("data").mkdir(exist_ok=True)
app.mount("/static",StaticFiles(directory="app/static"),name="static")
def db():
    c=sqlite3.connect("data/jobs.db"); c.row_factory=sqlite3.Row; return c
with db() as c:
    c.execute("""CREATE TABLE IF NOT EXISTS jobs(id INTEGER PRIMARY KEY,company TEXT NOT NULL,role TEXT NOT NULL,location TEXT,url TEXT,status TEXT,applied_date TEXT,notes TEXT,jd TEXT)""")
class Job(BaseModel):
    company:str; role:str; location:str=""; url:str=""; status:str="Saved"; applied_date:str=""; notes:str=""; jd:str=""
@app.get("/")
def home(): return HTMLResponse(Path("app/static/index.html").read_text())
@app.get("/api/jobs")
def jobs():
    with db() as c: return [dict(x) for x in c.execute("SELECT * FROM jobs ORDER BY id DESC")]
@app.post("/api/jobs")
def add(j:Job):
    with db() as c:
        cur=c.execute("INSERT INTO jobs(company,role,location,url,status,applied_date,notes,jd) VALUES(?,?,?,?,?,?,?,?,?)".replace("?,?,?,?,?,?,?,?,?","?,?,?,?,?,?,?,?"),(j.company,j.role,j.location,j.url,j.status,j.applied_date,j.notes,j.jd))
        return {"id":cur.lastrowid}
@app.patch("/api/jobs/{i}")
def update(i:int,p:dict):
    fields={k:v for k,v in p.items() if k in {"status","notes","applied_date"}}
    if not fields: raise HTTPException(400,"No supported fields")
    with db() as c:
        q=c.execute("UPDATE jobs SET "+",".join(k+"=?" for k in fields)+" WHERE id=?",(*fields.values(),i))
        if not q.rowcount: raise HTTPException(404,"Not found")
    return {"ok":True}
@app.delete("/api/jobs/{i}")
def delete(i:int):
    with db() as c:
        if not c.execute("DELETE FROM jobs WHERE id=?",(i,)).rowcount: raise HTTPException(404,"Not found")
    return {"ok":True}
def terms(s):
    stop={"the","and","for","with","you","our","are","this","that","from","will","your","job","role","work","years","year","experience"}
    return {x for x in re.findall(r"[a-zA-Z][a-zA-Z0-9+#.]{1,}",s.lower()) if len(x)>2 and x not in stop}
@app.post("/api/match")
def match(p:dict):
    a,b=p.get("resume",""),p.get("jd","")
    if not a.strip() or not b.strip(): raise HTTPException(400,"Paste both resume and job description")
    r,j=terms(a),terms(b); common=sorted(r&j); missing=sorted(j-r)
    return {"score":round(100*len(common)/max(1,len(j))),"matched":common[:50],"missing":missing[:50],"note":"Local keyword-overlap baseline, not a validated ATS score or LLM result."}
