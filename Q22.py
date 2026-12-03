"""Assignment 3 - Question 22: Demonstrate the difference between raw strings and normal strings."""

normal_str = "C:\\new_folder\\test_file.txt"
interpreted_str = "Line1\nLine2\tTabbed"
raw_str = r"Line1\nLine2\tTabbed"
raw_path = r"C:\new_folder\test_file.txt"

print("Normal string with \\n and \\t:")
print(interpreted_str)
print("\nRaw string (r'...') treats backslashes literally:")
print(raw_str)
print("\nNormal escaped path:", normal_str)
print("Raw path:", raw_path)
