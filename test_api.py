"""
Quick Start API Testing Guide
Test the Smart Finance Tracker API endpoints

Run the server first:
    python -m uvicorn app.main:app --reload

Then you can use these examples to test the API.
"""

import requests
import json
from datetime import datetime, date

BASE_URL = "http://localhost:8000"

def print_response(response, title):
    """Pretty print API response"""
    print(f"\n{'='*60}")
    print(f"📌 {title}")
    print(f"{'='*60}")
    print(f"Status: {response.status_code}")
    try:
        print(json.dumps(response.json(), indent=2))
    except:
        print(response.text)


# ==================== USER ENDPOINTS ====================

def create_user(name, role):
    """Create a new user"""
    url = f"{BASE_URL}/users"
    payload = {
        "name": name,
        "role": role
    }
    response = requests.post(url, json=payload)
    print_response(response, f"Create User: {name}")
    return response.json() if response.status_code == 200 else None


def get_all_users():
    """Get all users"""
    url = f"{BASE_URL}/users"
    response = requests.get(url)
    print_response(response, "Get All Users")
    return response.json() if response.status_code == 200 else None


def get_user_by_id(user_id):
    """Get user by ID"""
    url = f"{BASE_URL}/users/{user_id}"
    response = requests.get(url)
    print_response(response, f"Get User by ID: {user_id}")
    return response.json() if response.status_code == 200 else None


# ==================== CATEGORY ENDPOINTS ====================

def create_category(name):
    """Create a new category"""
    url = f"{BASE_URL}/categories"
    payload = {
        "name": name
    }
    response = requests.post(url, json=payload)
    print_response(response, f"Create Category: {name}")
    return response.json() if response.status_code == 200 else None


def get_all_categories():
    """Get all categories"""
    url = f"{BASE_URL}/categories"
    response = requests.get(url)
    print_response(response, "Get All Categories")
    return response.json() if response.status_code == 200 else None


# ==================== RECORD ENDPOINTS ====================

def create_record(user_id, category_id, amount, type, record_date, notes=""):
    """Create a new record"""
    url = f"{BASE_URL}/records"
    payload = {
        "user_id": user_id,
        "category_id": category_id,
        "amount": amount,
        "type": type,
        "date": str(record_date),
        "notes": notes
    }
    response = requests.post(url, json=payload)
    print_response(response, f"Create Record: {type} {amount}")
    return response.json() if response.status_code == 200 else None


def get_all_records():
    """Get all records"""
    url = f"{BASE_URL}/records"
    response = requests.get(url)
    print_response(response, "Get All Records")
    return response.json() if response.status_code == 200 else None


def get_filtered_records(type=None, category_id=None, user_id=None):
    """Get filtered records"""
    url = f"{BASE_URL}/records"
    params = {}
    if type:
        params['type'] = type
    if category_id:
        params['category_id'] = category_id
    if user_id:
        params['user_id'] = user_id
    
    response = requests.get(url, params=params)
    title = f"Get Filtered Records - type={type}, category={category_id}, user={user_id}"
    print_response(response, title)
    return response.json() if response.status_code == 200 else None


def update_record(record_id, **kwargs):
    """Update a record"""
    url = f"{BASE_URL}/records/{record_id}"
    payload = {k: v for k, v in kwargs.items() if v is not None}
    response = requests.put(url, json=payload)
    print_response(response, f"Update Record: {record_id}")
    return response.json() if response.status_code == 200 else None


def delete_record(record_id):
    """Delete a record"""
    url = f"{BASE_URL}/records/{record_id}"
    response = requests.delete(url)
    print_response(response, f"Delete Record: {record_id}")
    return response.json() if response.status_code == 200 else None


# ==================== ANALYTICS ENDPOINTS ====================

def get_summary():
    """Get overall summary"""
    url = f"{BASE_URL}/summary"
    response = requests.get(url)
    print_response(response, "Get Summary")
    return response.json() if response.status_code == 200 else None


def get_category_summary():
    """Get category-wise summary"""
    url = f"{BASE_URL}/summary/category"
    response = requests.get(url)
    print_response(response, "Get Category-wise Summary")
    return response.json() if response.status_code == 200 else None


def get_monthly_summary():
    """Get monthly summary"""
    url = f"{BASE_URL}/summary/monthly"
    response = requests.get(url)
    print_response(response, "Get Monthly Summary")
    return response.json() if response.status_code == 200 else None


# ==================== HEALTH CHECK ====================

def health_check():
    """Check API health"""
    url = f"{BASE_URL}/health"
    response = requests.get(url)
    print_response(response, "Health Check")


def api_info():
    """Get API info"""
    url = f"{BASE_URL}/"
    response = requests.get(url)
    print_response(response, "API Info")


# ==================== MAIN TEST FLOW ====================

def run_full_test():
    """Run complete test flow"""
    print("\n🚀 Starting Smart Finance Tracker API Test")
    print("=" * 60)
    
    # 1. Health check
    health_check()
    api_info()
    
    # 2. Create users
    print("\n\n📌 STEP 1: Creating Users")
    user1 = create_user("Haritha", "admin")
    user_id_1 = user1['id'] if user1 else 1
    
    user2 = create_user("Raj", "analyst")
    user_id_2 = user2['id'] if user2 else 2
    
    # 3. Get all users
    get_all_users()
    get_user_by_id(user_id_1)
    
    # 4. Create categories
    print("\n\n📌 STEP 2: Creating Categories")
    food_cat = create_category("food")
    food_id = food_cat['id'] if food_cat else 1
    
    rent_cat = create_category("rent")
    rent_id = rent_cat['id'] if rent_cat else 2
    
    salary_cat = create_category("salary")
    salary_id = salary_cat['id'] if salary_cat else 3
    
    get_all_categories()
    
    # 5. Create records
    print("\n\n📌 STEP 3: Creating Financial Records")
    
    # Income record
    create_record(user_id_1, salary_id, 100000, "income", date(2026, 4, 1), "Monthly salary")
    
    # Expense records
    create_record(user_id_1, food_id, 5000, "expense", date(2026, 4, 2), "Groceries and dining")
    create_record(user_id_1, rent_id, 10000, "expense", date(2026, 4, 1), "Monthly rent")
    create_record(user_id_2, food_id, 3000, "expense", date(2026, 4, 3), "Food delivery")
    
    # 6. Get records
    print("\n\n📌 STEP 4: Getting Records")
    get_all_records()
    
    # 7. Filter records
    print("\n\n📌 STEP 5: Filtering Records")
    get_filtered_records(type="expense")
    get_filtered_records(category_id=food_id)
    get_filtered_records(user_id=user_id_1)
    
    # 8. Update record
    print("\n\n📌 STEP 6: Updating Record")
    update_record(1, amount=5500, notes="Updated groceries amount")
    
    # 9. Get analytics
    print("\n\n📌 STEP 7: Analytics")
    get_summary()
    get_category_summary()
    get_monthly_summary()
    
    # 10. Delete record
    print("\n\n📌 STEP 8: Delete Record")
    delete_record(1)
    
    print("\n\n" + "="*60)
    print("✅ Test completed successfully!")
    print("="*60)


if __name__ == "__main__":
    run_full_test()
