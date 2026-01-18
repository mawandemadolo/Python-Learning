d = {'a': 194, 'b': 54, 'c':34, 'd': 44, 'e': 312, 'full':31}

ks = list(d.keys())

best_key_so_far = list(d.keys())[0]

for k in ks:
    if d[k] > d[best_key_so_far]:
        best_key_so_far = k

print("key {} has the highest value, {}.".format(best_key_so_far, d[best_key_so_far]))
