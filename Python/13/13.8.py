import csv, json

csv_file = "Python/13/demo/students.csv"
json_file = "Python/13/demo/students_json.json"

def read(csv_file):
    students = {}
    try:
        with open(csv_file, encoding="utf-8") as f:
            for row in csv.reader(f, delimiter=";"):
                if len(row) < 2:
                    continue
                surname = row[0]
                try:
                    score = int(row[1])
                except ValueError:
                    continue
                students[surname] = score  
                
            if not students: 
                return None       
            return students
    except FileNotFoundError:
        return None
        
def write(json_file,data):
    try:
        if data != None:
            with open(json_file, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
                return True
        return False
    except FileNotFoundError:
        return None
        
def check(json_file, data_csv):
    if data_csv == None:
        return False
    try:
        with open(json_file, encoding="utf-8") as f:
            data_json = json.load(f)
            
        return data_csv == data_json
    except json.JSONDecodeError:
        return False
    except FileNotFoundError:
        return False

data_csv = read(csv_file) 
if write(json_file, data_csv):
    print(f"Is data the same: {check(json_file, data_csv)}")
else: 
    print("Couldn`t record the JSON")

assert data_csv == {"Shevchenko": 92, "Koval": 74, "Bondar": 92, "Tkach": 58}
assert check(json_file, data_csv)
assert data_csv == {}