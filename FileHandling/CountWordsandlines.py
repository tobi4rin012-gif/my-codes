with open("samplepara.txt", "r") as file:
    content = file.read()
    words = content.split()
    lines = content.splitlines()
    print("words in the file:",len(words))
    print("lines in the file:",len(lines))