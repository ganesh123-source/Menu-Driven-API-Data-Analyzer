from api_handler import fetch_users
from data_logic import filter_by_city, get_record_count, get_statistics
from display import display_users_table, display_statistics

def show_menu():
    print("\n====== API DATA ANALYZER ======")
    print("1. View All Users")
    print("2. Filter by City")
    print("3. View Record Count")
    print("4. View Statistics")
    print("5. Exit")
    print("================================")

def main():
    print("🔄 Fetching data from API...")
    users = fetch_users()
    
    if not users:
        print("Failed to fetch data. Exiting.")
        return
    
    print(f"✅ Successfully fetched {len(users)} records!")
    
    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == "1":
            display_users_table(users)
            
        elif choice == "2":
            city = input("Enter city name: ").strip()
            filtered = filter_by_city(users, city)
            if filtered:
                display_users_table(filtered)
            else:
                print(f"No users found in '{city}'")
                
        elif choice == "3":
            count = get_record_count(users)
            print(f"\n📋 Total Records: {count}")
            
        elif choice == "4":
            stats = get_statistics(users)
            display_statistics(stats)
            
        elif choice == "5":
            print("Goodbye!")
            break
            
        else:
            print("❌ Invalid choice. Please enter 1-5.")

if __name__ == "__main__":
    main()