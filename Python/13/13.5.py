file = "Python/13/demo/numbers.txt"
writepath = "Python/13/demo/numbers_sorted.txt"

def read(file):
    try:
        with open(file, "r", encoding="utf-8") as f:
            nums = [int(x) for x in f.read().split()]
            return nums
    except FileNotFoundError:
        print("File not found")
    except ValueError:
        print("It is not a number")
        
def sort(nums):
    n = len(nums)
    for i in range(n - 1):
        mi = i
        for j in range(i + 1, n):
            if nums[j] < nums[mi]:
                mi = j
        if mi != i:
            nums[i], nums[mi] = nums[mi], nums[i]
    return nums

def create(nums, writepath):
    try:
        with open(writepath, "x", encoding="utf-8") as f:
            f.write(f"{nums}")
    except FileExistsError:
        print("File already exists")
    

nums = read(file)
if nums is not None:
    create(sort(nums), writepath)
else: print("Read file containts wrong data")