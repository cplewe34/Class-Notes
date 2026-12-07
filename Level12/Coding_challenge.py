output_1 = []
output_2 = []
numbers = [3, 8 ,12, 4, 7]

for i in range(0, len(numbers)-1):
    for j in range(i+1, len(numbers)):
        if numbers[i] + numbers[j] == 11:
            output_1.append(numbers[i])
            output_2.append(numbers[j])
        else:
            continue
for z in output_1:
    print(f"{z} + {output_2[z]} = 11")