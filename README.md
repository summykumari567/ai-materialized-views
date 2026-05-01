# 🤖 AI-Refreshed Materialized Views (PostgreSQL + LLM)

This project builds a system that **automatically refreshes PostgreSQL materialized views** and generates **AI summaries** whenever underlying data changes.

---

## 🚀 Features

* 📊 Detect table changes using checksums
* 🔄 Auto-refresh materialized views
* 🤖 Generate summaries using LLM
* 🗄️ Store summaries in PostgreSQL
* ⚡ Efficient incremental updates

---

## 📁 Project Structure

```bash id="p9d2xv"
ai-materialized-views/
│── src/
│   ├── db.py
│   ├── checksum.py
│   ├── summarizer.py
│   └── refresher.py
│
│── requirements.txt
│── main.py
│── README.md
```

---

## ⚙️ Installation

### 1. Clone Repository

```bash id="k8xm2d"
git clone https://github.com/your-username/ai-materialized-views.git
cd ai-materialized-views
```

### 2. Install Dependencies

```bash id="f3m7sd"
pip install -r requirements.txt
```

---

## 🔑 Setup Environment Variables

### Windows

```bash id="3kq1az"
setx OPENAI_API_KEY "your_api_key"
```

### Mac/Linux

```bash id="o9l2sx"
export OPENAI_API_KEY=your_api_key
```

Restart terminal after setting.

---

## 🗄️ PostgreSQL Setup

Run this SQL:

```sql id="w4r9mn"
CREATE TABLE table_checksums (
    tbl TEXT PRIMARY KEY,
    hash TEXT
);

CREATE TABLE ai_summaries (
    tbl TEXT PRIMARY KEY,
    summary TEXT,
    updated_at TIMESTAMP
);

CREATE MATERIALIZED VIEW mv_sales_stats AS
SELECT product, SUM(amount) as total_sales
FROM sales
GROUP BY product;
```

---

## ▶️ Run Project

```bash id="7nq5pl"
python main.py
```

---

## 🔄 Workflow

1. Calculate checksum of tables
2. Detect changes
3. Refresh materialized views
4. Fetch aggregated data
5. Generate AI summary
6. Store summary in DB

---

## 📊 Example Output

### Input (sales data)

```id="g1h8lo"
Rice: 5000
Dal: 3000
Oil: 2000
```

### Output (AI summary)

```id="m3q9zx"
Rice dominates sales, followed by dal. Oil has the lowest contribution this period.
```

---

## 🛒 Real Use Case (RashanSetu App)

* Weekly sales insights
* Customer behavior summaries
* Auto dashboard analytics
* Smart business decisions

---

## 📌 Future Improvements

* Add pg_cron scheduling
* Build API with FastAPI
* Add dashboard (React / Flutter)
* Use vector DB for insights

---

## 🤝 Contributing

Pull requests are welcome!

---

## 📄 License

MIT License

---

## 👩‍💻 Author

Summy Kumari
GitHub: https://github.com/summykumari567
