n = int(input())
cities = []

for i in range(n):
    name, latitude, longitude = input().split()
    city = (name, float(latitude), float(longitude))
    cities.append(city)

for name, latitude, longitude in cities:
    print(f"{name} : lintang {latitude}, bujur {longitude}")

print(f"Tujuan pertama : {cities[0]}")