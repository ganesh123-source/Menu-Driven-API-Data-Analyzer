# Display users in tabular format
def display_users_table(users):
    if not users:
        print("No users found.")
        return
    
    print("\n" + "="*70)
    print(f"{'ID':<5} {'NAME':<25} {'EMAIL':<30} {'CITY':<15}")
    print("="*70)
    
    for user in users:
        print(f"{user['id']:<5} {user['name']:<25} {user['email']:<30} {user['address']['city']:<15}")
    
    print("="*70)
    print(f"Total Records: {len(users)}\n")

# Display statistics
def display_statistics(stats):
    print("\n📊 STATISTICS")
    print(f"Total Users  : {stats['total_users']}")
    print(f"Total Cities : {stats['total_cities']}")
    print(f"Cities       : {', '.join(stats['cities'])}")