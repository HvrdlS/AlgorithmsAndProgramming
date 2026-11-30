inputs = ["hello", "3.14", "42"]
prompt = ("Enter the number: ")

def read_int(prompt, inputs):
    if len(inputs) == 0:
        print("No inputs provided")
        return 
        
    for selected_input in inputs:
        print(f"{prompt}{selected_input}")
        try:
            print(int(selected_input))
            print("Input is integer")
            return int(selected_input)
        except ValueError:
            print("Input is not integer")   
    
    print("All inputs are not integer")    
    
read_int(prompt,inputs)