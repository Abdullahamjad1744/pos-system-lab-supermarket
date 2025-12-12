# Lab Supermarket POS & Inventory System (Python Project)

A complete Point-of-Sale (POS), Inventory Management, and Expiry Tracking system built in Python using clean, modular code.  
Designed as part of an academic-style project.

---

##   Project Overview

This system simulates a real supermarket environment with the following capabilities:

###  Product Database (CSV-based)
Stores product name, price, stock, and expiry date.

###  POS Checkout System
- User selects products by ID  
- Validates stock  
- Calculates total bill  
- Updates inventory automatically  

###  Inventory Management System
- View all products  
- Low-stock alerts  
- Update stock  
- Expiry detection  
- Near-expiry detection (within N days)

###  Modular Python Code
This project is divided into multiple files:
- `database.py` – handles product storage and loading  
- `pos.py` – checkout system  
- `inventory.py` – inventory tools + expiry tracking  
- `main.py` – unified controller  
- `products.csv` – product database  

---

##  Technologies Used
- Python 3.x  
- csv (for product storage)  
- datetime (expiry logic)  
- Modular, structured programming  

---

##   Features

###  1. POS Checkout System
- Add items by ID  
- Auto-updates stock  
- Rejects invalid IDs  
- Shows total price  

###  2. Inventory System
- View all products  
- Search & review stock  
- Low stock alerts  
- Manual stock update  

###  3. Expiry Management
- Detect expired items  
- Detect items expiring within N days  
- Useful for lab simulations and real stores  

---

##  Project Structure
pos-system-lab-supermarket/
│
├── database.py
├── pos.py
├── inventory.py
├── main.py
├── products.csv
└── README.md


---

##  How to Run the Project

### 1. Clone the repo
git clone https://github.com/Abdullahamjad1744/pos-system-lab-supermarket.git

### 2. Navigate to the folder
cd pos-system-lab-supermarket

### 3. Run the program
python main.py

---

##  Example Output (POS Checkout)
Enter product ID (or 'q' to finish): 1
Quantity: 2
Enter product ID (or 'q' to finish): 3
Quantity: 1
Enter product ID (or 'q' to finish): q

--- BILL ---
Item 1 x 2 = €59.00
Item 3 x 1 = €15.50

Total: €74.50

---

##  Why This Project Is Valuable

This project demonstrates skills in:

- Python programming  
- Database handling (CSV)  
- Inventory logic  
- Expiry & stock validation  
- Building backend-like systems  
- Modular code architecture  

Useful for roles in:

- Data Analysis  
- Data Engineering  
- Python Development  
- Research Assistant roles

---

##  Future Enhancements 

- Move database from CSV → SQLite  
- Add GUI  
- Add API   
- Add barcode scanning simulation  
- Add unit tests  
- Build dashboard for inventory  

---

##  Author
**Abdullah Amjad Abbasi**  
Master’s in Web & Data Science  
University of Koblenz, Germany  
GitHub: https://github.com/Abdullahamjad1744




