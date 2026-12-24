import csv, random, json, time
start=time.time()
with open("config.json") as f: config=json.load(f)
categories=["Food","Travel","Shopping","Salary","Bills","Health",None]
types=["Income","Expense"]
with open(config["input_file"],"w",newline="") as f:
    w=csv.writer(f)
    w.writerow(["id","amount","category","type","date","user_id"])
    for i in range(1, config["record_count"]+1):
        amount=random.choice([random.randint(100,50000),None,-500])
        w.writerow([i,amount,random.choice(categories),random.choice(types),"2026-12-01",random.randint(1,100)])
print(f"Generated {config['record_count']} messy records in {time.time()-start:.2f}s")
