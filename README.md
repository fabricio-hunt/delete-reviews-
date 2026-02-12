# VTEX Review Deleter

Python script to delete customer reviews on the VTEX platform using cookie-based authentication.

## 🔧 Installation

### 1. Install dependencies:

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install requests python-dotenv
```

## 🔑 Configuration (Environment Variables)

### 1. Create a `.env` file in the project root:

```bash
# .env
VTEX_TOKEN=your_jwt_token_here
STORE_URL=https://yourstore.myvtex.com
REVIEWER_NAME=Customer Full Name
```

### 2. How to obtain the VTEX_TOKEN:

1. Access: `https://yourstore.myvtex.com/admin`
2. Login with your administrative account
3. Open DevTools (F12)
4. Go to **Application** > **Cookies** > `https://yourstore.myvtex.com`
5. Copy the **complete value** of the `VtexIdclientAutCookie` cookie
6. Paste it in the `.env` file in the `VTEX_TOKEN` variable

**Important:** The token expires! When it does, repeat the process above.

## 🚀 Usage

### Authentication Test (Run this first!)

```bash
python test_auth.py
```

This script will:
- ✅ Test if the token is valid
- ✅ Search for reviews on a test product
- ✅ Show how many customer reviews were found

### Delete Reviews

⚠️ **WARNING: This operation is IRREVERSIBLE!**

```bash
python delete_vtex_reviews.py
```

This script will:
- 🔍 Search for customer reviews on all configured products
- 🗑️ Delete each review found
- 📊 Display final report

### Modify product list

Edit the `delete_vtex_reviews.py` file and change the `PRODUCT_IDS` list:

```python
PRODUCT_IDS = [
    "12008",
    "17310",
    # add more IDs here
]
```

## 📁 File Structure

```
.
├── .env                        # Credentials (DO NOT commit!)
├── .env.example                # Environment variables template
├── .gitignore                  # Ignores sensitive files
├── requirements.txt            # Python dependencies
├── test_auth.py               # Test script
├── delete_vtex_reviews.py     # Main script
└── README.md                  # This file
```

## 🔒 Security

- ✅ **NEVER** commit the `.env` file to Git
- ✅ The `.gitignore` file is already configured to protect your credentials
- ✅ Tokens expire automatically for security
- ✅ Use only in a secure development environment

## ⚠️ Common Errors

### Error 400 - Bad Request
**Cause:** Expired or invalid token  
**Solution:** Login again and update the `VTEX_TOKEN` in `.env`

### Error 401/403 - Unauthorized
**Cause:** No permission or invalid token  
**Solution:** Use an account with administrative permissions

### VTEX_TOKEN not found
**Cause:** `.env` file doesn't exist or is empty  
**Solution:** Create the `.env` file with the credentials

## 📊 Example Output

```
============================================================
🚀 VTEX Review Deleter
============================================================
Store: https://yourstore.myvtex.com
Customer: John Doe
Products: 12
============================================================

🔍 Searching for 'John Doe' reviews...

📦 Product ID: 12008
   ✓ Found 1 review(s)
   🗑️  Deleting: 'Great product' (ID: abc123)
   ✅ Successfully deleted!

============================================================
📊 FINAL REPORT
============================================================
Products processed: 12
Reviews found: 8
Reviews deleted: 8 ✅
Failures: 0 ❌
============================================================

✅ Operation completed!
```

## 🛠️ How It Works

1. **Authentication**: Uses JWT token from VTEX admin cookies
2. **Search**: Queries the VTEX Reviews API for each product
3. **Filter**: Identifies reviews by the specified reviewer name
4. **Delete**: Removes each review using the DELETE endpoint
5. **Report**: Shows detailed statistics of the operation

## 📝 API Endpoints Used

- `GET /api/reviews-and-ratings/api/review?product_id={id}` - Fetch reviews
- `DELETE /api/reviews-and-ratings/api/review/{review_id}` - Delete review

## 🔧 Customization

### Change reviewer name
Edit `.env` file:
```
REVIEWER_NAME=New Customer Name
```

### Change store URL
Edit `.env` file:
```
STORE_URL=https://newstore.myvtex.com
```

### Add/remove products
Edit `delete_vtex_reviews.py`:
```python
PRODUCT_IDS = [
    "product_id_1",
    "product_id_2",
    # ...
]
```

## 💡 Tips

- Always run `test_auth.py` before the main script
- Reviews are deleted **permanently** with no undo option
- The script processes all products automatically
- Token typically expires after a few hours
- Keep your `.env` file secure and never share it

## 🐛 Troubleshooting

**Script doesn't find reviews:**
- Check if the reviewer name matches exactly (case-insensitive)
- Verify product IDs are correct
- Ensure products have reviews

**Token keeps expiring:**
- This is normal VTEX behavior for security
- Simply login again and update the token

**Permission errors:**
- Make sure you're using an admin account
- Check if the account has permissions for the Reviews module

## 📄 License

This script is provided as-is for administrative purposes only.
