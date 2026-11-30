def read_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Enter an integer.")
 
 
def write(path, n):       
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"{'Number':>3}{'Square':>10}{'Cube':>10}\n")      
        for i in range(1, n+1):
            square = i**2
            cube = i**3
            f.write(f"{i:>3}{square:>10}{cube:>10}\n")


def read(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print("File not found")
    
path = "Python/13/demo/13.3.txt"           
n = read_int("Enter the number: ")  
write(path, n)
print(read(path)) 