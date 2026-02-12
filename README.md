# INN Verification Engine

**INN Verification Engine** is a Python script designed to automate the validation and retrieval of structured data for Russian Tax Identification Numbers (INN).  
The system uses the DaData API to ensure accurate verification and outputs results in a CSV file for easy use in business workflows or data processing.

> Note: This script currently supports only Russian INNs. International TIN support may be added in the future.

---

## Key Features

- 🔎 INN validation via DaData API  
- 📡 Structured data retrieval (company name, status, phone numbers)  
- 📊 Batch processing of multiple INNs  
- 📝 Automatic CSV export  
- ⚡ Basic error handling and logging  
- 🏗 Modular Python structure for easy extension  

---

## Tech Stack

- Python 3.10+  
- Requests library for HTTP requests  
- CSV module for result export  