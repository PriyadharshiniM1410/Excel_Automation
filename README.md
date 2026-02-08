# Excel Automation Project – JSON API to Excel

## 📌 Project Overview

This project automates the process of collecting data from **multiple JSON API URLs** and inserting the required fields into a predefined **Excel (.xlsx) file**.

It eliminates manual copy‑paste work by:

* Fetching data from APIs
* Mapping JSON fields to Excel columns
* Validating data
* Preventing duplicate entries
* Saving clean, structured data into Excel

This type of automation is commonly used in **office environments**, **data teams**, and **operations workflows**.

---

## 🎯 Problem Statement

In many offices, employees manually:

1. Open multiple URLs
2. Copy data from each page/API
3. Paste only selected fields into Excel

This process is:

* Time‑consuming
* Error‑prone
* Not scalable

This project automates the entire workflow.

---

## 🛠️ Technologies Used

* **Python 3.12**
* **Pandas** – data handling
* **Requests** – API calls
* **OpenPyXL** – Excel read/write

---

## 📂 Project Structure

```
excel_automation_project/
│
├── main.py        # Main automation script
├── data.xlsx     # Excel template (input & output)
└── README.md     # Project documentation
```

---

## 📄 Excel File Format (`data.xlsx`)

The Excel file must be created **before running the script**.

### Required Headers (Row 1 only):

| Name | Email | Phone | Product | Price | Source |

⚠️ Important rules:

* Headers must match exactly
* No sample data initially
* File must be closed when running the script

---

## 🔄 Workflow

1. Read existing Excel file
2. Read list of API URLs
3. Fetch JSON data from each URL
4. Normalize JSON (single object or list)
5. Map JSON fields to Excel columns
6. Validate required fields
7. Check for duplicate records
8. Append valid data to Excel
9. Save updated Excel file

---

## 🧠 Algorithm

1. Start
2. Load Excel file
3. Store existing unique values (Email)
4. For each URL:

   * Send GET request
   * If response is valid:

     * Parse JSON
     * Convert to list
     * For each record:

       * Map fields
       * Validate data
       * Check duplicates
       * Store valid row
5. Append all valid rows to Excel
6. Save file
7. End

---

## ⚙️ Configuration

### API URLs

Edit in `main.py`:

```python
URLS = [
    "https://jsonplaceholder.typicode.com/users"
]
```

### Field Mapping

```python
FIELD_MAPPING = {
    "name": "Name",
    "email": "Email",
    "phone": "Phone"
}
```

Left side → JSON key
Right side → Excel column

---

## ▶️ How to Run the Project

### 1️⃣ Install dependencies

```bash
pip install requests pandas openpyxl
```

### 2️⃣ Create `data.xlsx` with headers

### 3️⃣ Run the script

```bash
python main.py
```

### 4️⃣ Check output

* Open `data.xlsx`
* New rows will be appended automatically

---

## ✅ Validation Rules

* Email must be valid
* Phone must not be empty
* Duplicate emails are skipped
* Invalid API responses are ignored safely

---

## ❗ Common Errors & Fixes

### PermissionError

* Cause: Excel file is open
* Fix: Close Excel and rerun

### Failed to fetch URL

* Cause: Invalid or dummy URL
* Fix: Use real JSON API

### No data inserted

* Cause: Wrong JSON field mapping
* Fix: Verify API response keys

---

## 🚀 Future Enhancements

* Per‑URL field mapping
* Authentication headers (token‑based APIs)
* Logging to file
* Scheduler (cron / task scheduler)
* Database integration
* UI for configuration

---

## 📌 Conclusion

This project demonstrates a **real‑world office automation use case** using Python. It follows professional practices such as validation, error handling, and clean data processing.


✅ *Automation replaces manual effort – accuracy improves, time is saved.*
