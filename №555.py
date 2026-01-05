fruits = {
     "Tomato": [0.9, 0.2, 3.9, 18],
    "Cucumber": [0.8, 0.1, 2.8, 16],
    "Carrot": [1.3, 0.1, 6.9, 41]
}

for i, (key, value) in enumerate(fruits.items(), start=1):
    print(i, key, *value)
