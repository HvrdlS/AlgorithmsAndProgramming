file = "Python/13/demo/broken.txt"

def read(file):
    try:
        with open(file, "r", encoding="utf-8") as f:
            text = (f.read()).split()
            broken_indeces = []
            num_sum = 0
            for i in range(len(text)):
                try:
                    num_sum += float(text[i])
                except ValueError:
                    broken_indeces.append(i)
            return num_sum, broken_indeces
    except FileNotFoundError:
        print("File not found")
        
num_sum, broken_indices = read(file)
print(f"Sum: {num_sum}, broken indices: {broken_indices}")