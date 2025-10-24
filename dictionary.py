test_dict = {'Coding':2, "is":2, "good":2,'for':3, "Brain Devolopment":2}

count = 0
for key in test_dict:
    if test_dict[key] == 2:
        count += 1

print(count)
