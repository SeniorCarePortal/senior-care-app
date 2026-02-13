from datetime import datetime
senior_name=input("name:")
blood_sugar=int(input("sugar:"))
blood_pressure=int(input("pressure:"))
now=datetime.now().strftime("%H%M")
f=open(F"{senior_name}.txt","a")
f.write(f"time:{now}|sugar:{blood_sugar}|pressure:{blood_pressure}\n")
f.close()
