file = "Python/13/demo/text.txt"

def read(file):
    try:
        with open(file, "r", encoding="utf-8") as f:
            count = 0
            words = 0
            characters = 0
            for line in f:  
                line = line.rstrip()             
                count += 1
                words += len(line.split())
                for char in line:
                    if not char.isspace():
                        characters += 1
            return count, words, characters
    except FileNotFoundError:
        print("File not found")
    except ValueError:
        print("It is not a text")
        
result = read(file)
if result is not None:
    count, words, characters = result
    print(f"Lines num: {count}, words num: {words}, characters num: {characters}")
else:
    print("Could not process the file.")