# Filter users by city
def filter_by_city(users, city):
    filtered = []
    for user in users:
        if user["address"]["city"].lower() == city.lower():
            filtered.append(user)
    return filtered

# Get total record count
def get_record_count(users):
    return len(users)

# Get unique cities
def get_unique_cities(users):
    cities = []
    for user in users:
        city = user["address"]["city"]
        if city not in cities:
            cities.append(city)
    return cities

# Calculate statistics
def get_statistics(users):
    total = len(users)
    cities = get_unique_cities(users)
    return {
        "total_users": total,
        "total_cities": len(cities),
        "cities": cities
    }