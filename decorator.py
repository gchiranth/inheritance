
def admin_only(func):
    def wrapper(username):
        if username == "admin":
            return func(username)
        else:
            print("Access Denied")
    return wrapper

@admin_only
def dashboard(username):
    print("Welcome to the Admin Dashboard!")

print("Test 1: Admin User")
dashboard("admin")  

print("\nTest 2: Other User")
dashboard("john")  
