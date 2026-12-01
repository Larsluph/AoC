from collections import Counter
from functools import reduce

with open("input.txt", encoding='ascii') as f:
    lines = f.readlines()

id_counter = Counter(line.strip() for line in lines)
top_3 = id_counter.most_common(3)
print(reduce(lambda x, y: x*int(y[0]), top_3, initial=1))
