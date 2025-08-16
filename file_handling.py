# File Handling & Exception Handling Assignment

def read_and_modify_file():
    filename = input("Enter the filename to read: ")
    try:
        with open(filename, "r") as file:
            content = file.read()
        
        modified_content = content.upper()
        
        with open("modified_" + filename, "w") as new_file:
            new_file.write(modified_content)
        
        print("File has been modified and saved as", "modified_" + filename)
    
    except FileNotFoundError:
        print("Error: The file does not exist.")
    except Exception as e:
        print("An error occurred:", e)

if __name__ == "__main__":
    read_and_modify_file()
