import pandas as pd

# Sample DataFrame
users = pd.DataFrame({
    "user_id": [1, 2, 3, 4, 5, 6, 7],
    "name": ["Alice", "Bob", "Charlie", "David", "Eva", "Frank", "Grace"],
    "mail": [
        "alice@leetcode.com",      # ✅ Valid
        "bob123@leetcode.com",     # ✅ Valid
        "1charlie@leetcode.com",   # ❌ Starts with a number
        "david_99@leetcode.com",   # ✅ Valid
        "eva@gmail.com",           # ❌ Wrong domain
        ".frank@leetcode.com",     # ❌ Starts with a dot
        "grace-test@leetcode.com"  # ✅ Valid
    ]
})

def valid_emails(users: pd.DataFrame) -> pd.DataFrame:
    mask = users["mail"].str.match(r"^[A-Za-z][A-Za-z0-9_.-]*@leetcode\.com$")
    return users.loc[mask, ["user_id", "name", "mail"]]

# Display valid emails
print(valid_emails(users))
