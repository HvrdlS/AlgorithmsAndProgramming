file = "Python/13/demo/numbers.txt"

def read(file):
    try:
        with open(file, "r", encoding="utf-8") as f:
            nums = [int(x) for x in f.read().split()]
            num_sum = sum(nums)
            num_min = min(nums)
            num_max = max(nums)
            num_count = len(nums)
            return num_sum, num_min, num_max, num_count
    except FileNotFoundError:
        print("File not found")
    except ValueError:
        print("It is not a number")
        
result = read(file)
if result is not None:
    total, minimum, maximum, count = result
    print(f"Sum: {total}, min: {minimum}, max: {maximum}, count: {count}")
else:
    print("Could not process the file.")