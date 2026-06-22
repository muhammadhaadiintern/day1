def mean(nums):
    return sum(nums) / len(nums)


def median(nums):
    sortednumbers = sorted(nums)
    length = len(sortednumbers)
    middle = length // 2
    if length % 2 == 1:
        return sortednumbers[middle]
    else:
        x = (sortednumbers[middle - 1] + sortednumbers[middle]) / 2
        return x

def mode(numbers):
    counts = {}
    for num in numbers:
        counts[num] = counts.get(num, 0) + 1
    maxcount = max(counts.values())
    modes = []
    for x, count in counts.items():
        if count == maxcount:
            modes.append(num)
    if maxcount == 1:
        return None
    return modes

def main():
    inputbyuser = input("input ur numbers seperated by spaces")
    parts = inputbyuser.split()
    numbers = []
    for x in parts:
        numbers.append(float(x))
    if not numbers:
        print("enter valid numbers please")
        return

    print(f"Mean is {mean(numbers)}")
    print(f"median is {median(numbers)}")
    print(f"mode is {mode(numbers)}")
    print(f"minimum is {min(numbers)}")
    print(f"max is {max(numbers)}")
if __name__ == "__main__":
    main()