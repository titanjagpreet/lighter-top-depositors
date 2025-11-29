# Top 5000 Lighter.xyz Depositors Extractor

This project fetches the **top 5000 depositors** from the Lighter.xyz protocol using a Dune Analytics query and exports the data into a clean, indexed CSV file.

It uses the official **dune-client** SDK along with **python-dotenv** and **pandas** for data processing.

---

## 🚀 Features

- Uses **Dune API (dune-client)** to fetch query results  
- Loads environment variables securely via **dotenv**  
- Automatically fetches the **latest query output**  
- Cleans and normalizes wallet addresses  
- Sorts depositors by total deposited amount  
- Exports a **professional CSV** with indexing enabled  
- Fully production-ready script

---

## 📦 Installation

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd lighter-top-depositors
````

### 2. Create and activate virtual environment

#### Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file in the project root:

```
DUNE_API_KEY=your_dune_api_key_here
```

Get your API key from:
👉 [https://dune.com/settings/api](https://dune.com/settings/api)

---

## ▶️ Running the Script

Run:

```bash
python main.py
```

If everything is correct, the script will output:

```
CSV successfully created: top_5000_lighter_depositors.csv
```

---

## 📁 Output CSV Format

The generated CSV will include the following columns:

| Column                | Description                     |
| --------------------- | ------------------------------- |
| **index**             | Auto-generated index (0 → 4999) |
| **address**           | Wallet address of depositor     |
| **deposit_amount**    | Total amount deposited (USDC)   |
| **last_deposit_date** | Timestamp of last deposit       |

This data is already sorted in descending order of deposited amount.

---

## ⚙️ Query Information

* Dune Query ID: **5253868**
* Query filters for depositors with **> 50,000 USDC** deposited
* Output is ~5000 rows — API friendly and fast

---

## 🛠 Tech Stack

* Python
* dune-client
* pandas
* python-dotenv

---

## 📂 Project Structure

```
lighter-top-depositors/
│── main.py
│── requirements.txt
│── .gitignore
│── .env (ignored)
│── README.md
│── top_5000_lighter_depositors.csv (ignored)
```

---

## 📝 Notes

* `.env` and output CSV files are ignored in `.gitignore`
* Make sure the Dune query has been executed at least once before fetching results
* Script will automatically validate columns and clean the data

---

## 📄 License

MIT License

---
