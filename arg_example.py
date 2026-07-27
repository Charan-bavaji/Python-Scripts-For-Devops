import sys

# sys.argv is a list - first item is the script name itself
print("All arguments:", sys.argv)

# Check if user passed any arguments
if len(sys.argv) < 2:
    print("Usage: python args_example.py <your_name> <tool>")
else:
    name = sys.argv[1]
    tool = sys.argv[3] if len(sys.argv) > 3 else "not specified"
    print(f"Hello {name}, you're learning {tool}")
    