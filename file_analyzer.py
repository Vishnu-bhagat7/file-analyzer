filename  = input("Enter file name: ")

try:
    with open(filename, "r") as file:
        text = file.read()
    
    #counts
    num_lines = text.count("\n") + 1 if text else 0
    words = text.split()
    num_words = len(words)
    num_chars = len(text)

    print("\nFile analysis:")
    print(f"Lines: {num_lines}")
    print(f"Words: {num_words}")
    print(f"Characters: {num_chars}")

except FileNotFoundError:
    print("File not found. Please check the file name and try again.")
    