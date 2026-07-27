with open("log.txt", "a") as file:
    file.write("Deployment started\n")
    file.write("Build successful\n")
    file.write("Deployment completed\n")

print("File written successfully.")

with open("log.txt", "r") as file:
    content = file.read()

print("\n---File Content---")
print(content)

print("---Line by line---")
with open("log.txt", "r") as file:
    for line in file:
        print("log entry: ",line.strip())
