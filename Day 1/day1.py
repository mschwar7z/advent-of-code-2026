import heapq

with open("Input Data/inputDataDay1.txt") as f:
    data = f.read()

lines = data.splitlines()
nums = [int(line) for line in lines]

frequency_map = dict()
i = 0
while len(nums) > 0:
    num = nums[i]
    if num in frequency_map:
        frequency_map[num]+=1
    else:
        frequency_map[num] = 1
    nums = nums[i+1:]

# best = max(frequency_map, key=frequency_map.get) is good if I just want the max, but I want the top 3, so pivoting to use a heapq

top3 = heapq.nlargest(3, frequency_map, key=frequency_map.get)
best, second, third = top3
bottom3 = heapq.nsmallest(3, frequency_map, key=frequency_map.get)
worst, secondWorst, thirdWorst = bottom3

answerTop = best*second*third
answerBottom = worst*secondWorst*thirdWorst

print(f"The top three multiplied together is {answerTop}")
print(f"The bottom three multiplied together is {answerBottom}")

