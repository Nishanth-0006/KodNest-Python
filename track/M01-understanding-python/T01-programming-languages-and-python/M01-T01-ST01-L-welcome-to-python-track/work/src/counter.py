trainers = ["divya" , "g" , "salman", "g", "salman", "g"]
tc = {}
for t in trainers:
    if t in tc:
        tc[t] += 1
    else:
        tc[t] = 1
print(tc)


from collections import Counter
trainers = ["divya" , "g" , "salman", "g", "salman", "g"]
tc = Counter(trainers)
freq = tc.most_common()
print("Most Common ",freq)
print(tc)

