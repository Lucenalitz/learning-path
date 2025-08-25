import os

Source = "Test.txt"
Destination = "C:\\Users\\luigi\\OneDrive\\Área de Trabalho\\Test.txt"

try:
    if os.path.exists(Destination):
        print("There is already a file there")
    else:
        os.replace(Source,Destination)
        print("The file was moved")
except FileNotFoundError:
    print("Source "+ "was not found")