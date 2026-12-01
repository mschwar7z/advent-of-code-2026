with open("inputData.txt") as f:
    data = f.read()

lines = data.splitlines()
nums = [int(line) for line in lines]
print(nums)

frequency_map = dict()

while  

