import requests

# Fetch all users from API
def fetch_users():
    try:
        response = requests.get("https://jsonplaceholder.typicode.com/users")
        response.raise_for_status()  # Raises error for 4xx/5xx
        return response.json()
    except requests.exceptions.ConnectionError:
        print("❌ Error: No internet connection")
        return []
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e}")
        return []
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return []