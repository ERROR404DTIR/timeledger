#!/usr/bin/env python3
"""Local project time tracker backed by SQLite."""
import argparse, sqlite3
from datetime import datetime, timezone

def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")

def init_db(conn):
    conn.execute("CREATE TABLE IF NOT EXISTS sessions(id INTEGER PRIMARY KEY, project TEXT NOT NULL, started TEXT NOT NULL, ended TEXT)")
    conn.commit()

def start_session(conn, project, started=None):
    project=project.strip()
    if not project: raise ValueError("project name cannot be empty")
    if conn.execute("SELECT 1 FROM sessions WHERE ended IS NULL").fetchone(): raise ValueError("a session is already running")
    cur=conn.execute("INSERT INTO sessions(project,started) VALUES(?,?)",(project,started or now_iso()))
    conn.commit()
    return cur.lastrowid

def stop_session(conn, ended=None):
    row=conn.execute("SELECT id,started FROM sessions WHERE ended IS NULL ORDER BY id DESC LIMIT 1").fetchone()
    if not row: raise ValueError("no active session")
    finish=ended or now_iso()
    start=datetime.fromisoformat(row[1]); end=datetime.fromisoformat(finish)
    if end < start: raise ValueError("end time cannot be before start time")
    conn.execute("UPDATE sessions SET ended=? WHERE id=?",(finish,row[0])); conn.commit()
    return (end-start).total_seconds()

def totals(conn, at=None):
    at=at or now_iso()
    rows=conn.execute("SELECT project,started,COALESCE(ended,?) FROM sessions ORDER BY project,started",(at,)).fetchall()
    result={}
    for project,start,end in rows:
        seconds=(datetime.fromisoformat(end)-datetime.fromisoformat(start)).total_seconds()
        result[project]=result.get(project,0)+max(0,seconds)
    return {k:round(v,1) for k,v in sorted(result.items())}

def main():
    p=argparse.ArgumentParser(description="Track local project time in SQLite.")
    p.add_argument("--db",default="timeledger.db")
    sub=p.add_subparsers(dest="cmd",required=True)
    s=sub.add_parser("start"); s.add_argument("project")
    sub.add_parser("stop"); sub.add_parser("status"); sub.add_parser("report")
    a=p.parse_args()
    with sqlite3.connect(a.db) as conn:
        init_db(conn)
        if a.cmd=="start":
            sid=start_session(conn,a.project); print(f"Started session {sid}: {a.project}")
        elif a.cmd=="stop":
            seconds=stop_session(conn); print(f"Stopped after {int(seconds//3600):02}:{int(seconds%3600//60):02}:{int(seconds%60):02}")
        elif a.cmd=="status":
            row=conn.execute("SELECT project,started FROM sessions WHERE ended IS NULL").fetchone()
            print(f"Running: {row[0]} since {row[1]}" if row else "No active session")
        else:
            for project,seconds in totals(conn).items(): print(f"{project}: {seconds/3600:.2f} h")
if __name__=="__main__": main()
