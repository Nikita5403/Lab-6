print("Вхідні дані:")
n = int(input())
city_to_country = {}
for _ in range(n):
    parts = input().split()
    country = parts[0]
    for city in parts[1:]:
        city_to_country[city] = country
m = int(input())
queries = []
for _ in range(m):
    queries.append(input().strip())
print("Вихідні дані:")
for city in queries:
    print(city_to_country[city])
