
# 🕸️ Web Scraping: Extracting Bank Data from Wikipedia

An introductory Data Engineering project that uses Python to retrieve data from Wikipedia, extract HTML tables with Pandas, and export the results into an Excel file.

---

## 🧾 Executive Summary

- ✅ **Data extraction:** Retrieved webpage content from Wikipedia using Python Requests.
- ✅ **HTTP communication:** Used HTTP headers and User-Agent to identify the scraping application.
- ✅ **HTML parsing:** Extracted HTML tables using Pandas.
- ✅ **Data handling:** Converted extracted HTML tables into Pandas DataFrames.
- ✅ **Data export:** Saved the extracted data into an Excel workbook.

---

## 🎯 Project Objectives

The main objective is to understand the fundamentals of web scraping and how to collect structured information from websites.

This project focuses on answering the following questions:

- How can Python connect to a website?
- What happens when an HTTP request is sent?
- What are HTTP status codes and response headers?
- How can we extract tables from HTML pages?
- How can Pandas transform HTML tables into DataFrames?
- How can extracted data be exported into Excel?

---

## 🧰 Tech Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Requests | Sending HTTP requests |
| Pandas | Extracting and manipulating tabular data |
| StringIO | Reading HTML content as a file-like object |
| OpenPyXL | Excel file writing engine |
| Git & GitHub | Version control |

---

## 📂 Repository Structure

```text
web_scraping/
│
├── images/
│   ├── wikipedia_list_of_largest_banks.png
│   └── largest_banks.xlsx.png
│
├── web_scraping_project.py
├── largest_banks.xlsx
└── README.md
```

---

## 🔄 Project Workflow

The project follows a simple data extraction workflow:

```text
Wikipedia
    |
    v
HTTP Request (Requests)
    |
    v
HTML Response
    |
    v
HTML Table Extraction (Pandas)
    |
    v
Pandas DataFrame
    |
    v
Excel Export
    |
    v
largest_banks.xlsx
```

### 1. Data Source

The source of the data is Wikipedia:

[List of largest banks](https://en.wikipedia.org/wiki/List_of_largest_banks)

![Wikipedia Data Source](images/wikipedia_list_of_largest_banks.png)

### 2. HTTP Request

Python Requests is used to connect to Wikipedia and retrieve its HTML content.

A custom User-Agent header is included in the request.

```python
import requests

URL = "https://en.wikipedia.org/wiki/List_of_largest_banks"

headers = {
    "User-Agent": "EducationalWebScraper/1.0"
}

response = requests.get(URL, headers=headers)

print(response.status_code)
```

**Key concepts:**
- HTTP GET requests
- HTTP status codes
- Request headers
- User-Agent
- HTTP responses

### 3. HTML Table Extraction

Pandas is used to extract HTML tables from the webpage.

```python
import pandas as pd
from io import StringIO

tables = pd.read_html(StringIO(response.text))
```

The `read_html()` function identifies HTML tables and converts them into a list of Pandas DataFrames.

To select a table:

```python
df = tables[0]
```

### 4. Data Inspection

Pandas provides several methods to inspect the extracted data.

```python
print(df.head())
print(df.columns)
print(df.shape)
```

These methods help understand the structure of the extracted dataset.

### 5. Excel Export

The extracted DataFrame is exported into an Excel workbook.

```python
df.to_excel("largest_banks.xlsx", index=False)
```

The `index=False` argument prevents Pandas from exporting the DataFrame index as an additional column.

![Excel Output](images/largest_banks.xlsx.png)

---

## 💻 Data Engineering Skills Demonstrated

### Python Programming

- Importing and using external libraries.
- Working with dictionaries and HTTP headers.
- Handling HTTP responses.
- Importing built-in Python modules.

### Data Extraction

- Connecting to external websites.
- Retrieving HTML content.
- Extracting structured information from HTML tables.

### Data Manipulation

- Converting HTML tables into Pandas DataFrames.
- Inspecting columns and rows.
- Preparing data for export.

### Data Storage

- Exporting structured data into Excel.
- Organizing project files.
- Using Git and GitHub for version control.

---

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd web_scraping
```

### 3. Install dependencies

```bash
python -m pip install requests pandas lxml openpyxl
```

### 4. Execute the script

```bash
python web_scraping_project.py
```

### 5. Check the output

After successful execution, the Excel file will be generated in the project root:

```text
largest_banks.xlsx
```

---

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

- Understanding HTTP communication.
- Using Python Requests to retrieve webpage content.
- Understanding the role of HTTP headers and User-Agent.
- Extracting HTML tables with Pandas.
- Working with DataFrames.
- Exporting structured data into Excel.

---

## 🔮 Future Improvements

Potential improvements for future versions:

- Identify and select the correct table dynamically.
- Add data cleaning and transformation steps.
- Handle HTTP errors and connection timeouts.
- Validate extracted data before exporting.
- Automate extraction on a scheduled basis.
- Store extracted data in a relational database such as PostgreSQL or DuckDB.

---

## 👨‍💻 Author

**Abdoul Haki KOUDEKOUTO**

Aspiring Data Engineer | Python | SQL | Data Analytics

Interested in Data Engineering, Agriculture, Environmental Data, and Technology.

---

*This project is part of my practical journey toward becoming a Data Engineer.*
