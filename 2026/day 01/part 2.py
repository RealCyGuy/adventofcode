from collections import Counter

from utils.api import get_input

inp = get_input(1)

count = Counter()
for line in inp.splitlines():
    count[int(line)] += 1

product = 1
for x, y in count.most_common()[::-1][:3]:
    product *= x

print(product)
