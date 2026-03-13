from file_analyzer import detect_file_type
from diff_tool import compare_files

file = input("Enter file path: ")
file = file.strip().strip('"')

result = detect_file_type(file)
print("File type:", result)

file1 = input("File 1: ")
file1 = file1.strip().strip('"')

file2 = input("File 2: ")
file2 = file2.strip().strip('"')

compare_files(file1, file2)