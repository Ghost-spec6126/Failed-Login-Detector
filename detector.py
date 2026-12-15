from datetime import datetime, timedelta
import sqlite3
fails = {}
with open("auth.log") as log:
    for line in log:
        sections = line.split()
        if sections[2] =="FAILED":
            time = datetime.strptime(sections[0] + " " + sections[1], "%Y-%m-%d %H:%M:%S")
            ip = sections[4].replace("ip=", "")
            if ip not in fails:
                fails[ip] = []
            fails[ip].append(time)
Limit = 4
Window =  timedelta(minutes=5)

db = sqlite3.connect("alerts.db")
db.execute("CREATE TABLE IF NOT EXISTS alerts (ip TEXT, attempts INTEGER)")
db.execute("DELETE FROM alerts") 

for ip, times in fails.items():
    if len(times) >= Limit:
        print(ip,":", "Password Failed",len(times),"time(s). No, attempts left.")
    else:
        tries = Limit - len(times)
        print(ip,":","Failed", len(times), "time(s)", tries, "attempts left.")

for ip, times in fails.items():
    biggest_window = 0
    big_group = []
    for t in times:
        count = 0
        for other in times:
            if t - timedelta(minutes=5) <= other <= t:
                    count += 1
        if count > biggest_window:
           biggest_window = count
    if biggest_window >= Limit:
        print("ALERT:", ip, biggest_window)
        db.execute("INSERT INTO alerts VALUES (?, ?)", (ip, biggest_window))

db.commit()                                      
print(db.execute("SELECT * FROM alerts").fetchall())   
db.close()    
