import csv

file = "Python/13/demo/students.csv"

def read(file):
    students = {}
    try:
        with open(file, encoding="utf-8") as f:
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
                return None, None
            average = sum(students.values()) / len(students)      
            return students, average
    except FileNotFoundError:
        return None, None
        
students, average = read(file)
if students is not None:
    print(f"dictionary: {students}, average score: {average}")
else:
    print("CSV file is wrong/doesn`t exist")

assert students == {"Shevchenko": 92, "Koval": 74, "Bondar": 92, "Tkach": 58}
assert average == 79
assert students == {}