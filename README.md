# Geo-Directory Entity Extractor & Validator

An AI-powered data extraction pipeline that converts **unstructured business descriptions into validated structured datasets** using **LLMs + Pydantic schema enforcement**.

This project demonstrates how to combine **web scraping, LLM extraction, and strict schema validation** to mitigate hallucinations and ensure data quality in AI pipelines.

---

## 🚀 Project Overview

Many websites contain **messy, unstructured text** describing businesses or organizations. Extracting structured data from such content traditionally requires complex NLP pipelines.

This project uses a **Large Language Model (LLM)** to extract structured entities and **Pydantic validation** to enforce strict data integrity.

### Example Transformation

Unstructured text:

```
Founded in 2012 by John Doe and Jane Smith.
Acme Robotics provides warehouse robotics,
logistics automation and supply chain analytics.
```

Structured output:

```json
{
  "founder_names": ["John Doe", "Jane Smith"],
  "year_founded": 2012,
  "core_services": [
    "warehouse robotics",
    "logistics automation",
    "supply chain analytics"
  ]
}
```

---

# 🧠 Key Concepts Demonstrated

### 1️⃣ AI-Powered Information Extraction

Uses an **LLM (Llama 3.1 via Groq API)** to convert natural language descriptions into structured entities.

---

### 2️⃣ Hallucination Mitigation with Pydantic

LLM outputs are **not trusted blindly**.

Every response is validated against a strict **Pydantic schema**:

```python
class BusinessInfo(BaseModel):
    founder_names: List[str]
    year_founded: int
    core_services: List[str]
```

Invalid responses are rejected and logged.

---

### 3️⃣ Modular AI Data Pipeline

The project follows a clean **data pipeline architecture**:

```
Messy Text
    ↓
LLM Extraction
    ↓
Schema Validation
    ↓
Clean Structured Dataset
```

---

# 🏗️ Project Architecture

```
geo-directory-entity-extractor/
│
├── main.py              # Pipeline orchestrator
├── scraper.py           # Directory traversal & text extraction
├── llm_extractor.py     # LLM-based entity extraction
├── schema.py            # Pydantic schema definition
├── validator.py         # Validation + error handling
│
├── data/
│   └── validated_businesses.json
│
└── requirements.txt
```

---

# ⚙️ Installation

### 1️⃣ Clone the repository

```
git clone https://github.com/DeveshBhagwani/geo-directory-entity-extractor.git
cd geo-directory-entity-extractor
```

---

### 2️⃣ Install dependencies

```
pip install -r requirements.txt
```

---

### 3️⃣ Configure API key

This project uses **Groq's free LLM API**.

Create an API key:

https://console.groq.com/keys

Then set the environment variable.

**Windows**

```
setx GROQ_API_KEY "your_api_key_here"
```

**Linux / Mac**

```
export GROQ_API_KEY="your_api_key_here"
```

Restart your terminal afterwards.

---

# ▶️ Running the Project

```
python main.py
```

Example output:

```
--- GEO DIRECTORY ENTITY EXTRACTOR ---

Collected business descriptions: 3

Running AI extraction + schema validation...

Valid records: 3

Pipeline completed successfully.
Validated data saved to: data/validated_businesses.json
```

---

# 📊 Example Output

`data/validated_businesses.json`

```json
[
  {
    "founder_names": ["John Doe", "Jane Smith"],
    "year_founded": 2012,
    "core_services": [
      "warehouse robotics",
      "logistics automation",
      "supply chain analytics"
    ]
  }
]
```

---

# 🛡️ Error Handling & Data Quality

The pipeline prevents unreliable AI outputs by using **strict validation**.

Invalid outputs are:

* rejected
* logged
* excluded from the dataset

Example failure case:

```
year_founded: "Two Thousand Twelve"
```

Result:

```
ValidationError → logged to validation_errors.log
```

---

# 📈 Future Improvements

Potential enhancements:

* Real-world directory scraping support
* Async scraping for scalability
* Structured output via function calling
* Integration with vector databases
* Stream processing pipelines

---

# 🧑‍💻 Tech Stack

* Python
* BeautifulSoup
* Requests
* Groq LLM API
* Pydantic
* JSON