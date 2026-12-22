# ⚡ Datheon Task 1 — Structured LLM Prompt Pipeline & JSON Extractor

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Google_Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Google Gemini" />
  <img src="https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge&logo=pydantic&logoColor=white" alt="Pydantic" />
  <img src="https://img.shields.io/badge/JSON-000000?style=for-the-badge&logo=json&logoColor=white" alt="JSON" />
</p>

<p align="center">
  <strong>Transforming unstructured text into structured, validated data using AI. 🚀</strong>
</p>

---

## 🌟 Project Overview

The **Structured LLM Prompt Pipeline & JSON Extractor** is developed as part of Datheon Academy's Task 1.

This project uses Python and the Google Gemini API to extract meaningful information from unstructured text, such as resumes, and convert it into structured JSON.

Pydantic validates the extracted data against a predefined schema, helping ensure that the output follows the expected structure and data types.

## ✨ Key Features

- 🤖 **Google Gemini Integration** — Uses a large language model for information extraction.
- 📝 **Structured Prompting** — Guides the model using reusable prompts.
- 📄 **Resume Information Extraction** — Extracts relevant details from resume text.
- 📦 **JSON Generation** — Produces machine-readable structured output.
- ✅ **Pydantic Validation** — Validates extracted data against predefined models.
- 🛡️ **Error Handling** — Handles malformed JSON and validation failures.
- 🔄 **Reusable Pipeline** — Organizes extraction and validation into reusable Python functions.
- 🔐 **Secure API Configuration** — Accesses credentials through Kaggle Secrets.

## 🏗️ System Workflow

```text
        📄 Unstructured Text
             (Resume)
                |
                v
       📝 Structured Prompt
                |
                v
        🤖 Google Gemini
                |
                v
          📦 JSON Response
                |
                v
          🔍 JSON Parsing
                |
                v
       ✅ Pydantic Validation
                |
          +-----+-----+
          |           |
          v           v
    Validated Data  Validation Error
          |
          v
      🎯 Structured Output
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini API | AI-powered information extraction |
| Pydantic | Schema definition and data validation |
| JSON | Structured data representation |
| Kaggle Notebooks | Development and testing environment |

## 📂 Project Structure

```text
datheon-task1-json-extractor/
│
├── datheon-task1-json-extractor.ipynb
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/priyanka-b-aiml/datheon-task1-json-extractor.git
cd datheon-task1-json-extractor
```

### 2. Install dependencies

```bash
pip install google-genai pydantic
```

### 3. Configure the Gemini API key

Configure `GEMINI_API_KEY` through Kaggle Secrets or another secure environment-variable mechanism.

**Never hardcode or commit API keys, tokens, or other sensitive credentials to GitHub.**

### 4. Run the notebook

Open `datheon-task1-json-extractor.ipynb` in Kaggle or a compatible Jupyter environment, configure the API key securely, and execute the cells in order.

## 🧪 Validation and Testing

The project includes tests for:

- ✅ Valid JSON responses.
- ❌ Malformed JSON.
- 🧩 Missing required fields.
- 🔍 Pydantic schema validation.
- 🛡️ Handling invalid model output.

These tests help verify that the pipeline processes structured responses and handles validation failures appropriately.

## 📌 Example Output

The following is an illustrative example of structured resume data:

```json
{
  "name": "Example Candidate",
  "email": "candidate@example.com",
  "skills": [
    "Python",
    "SQL",
    "Machine Learning"
  ],
  "education": "B.Tech"
}
```

*The example is for demonstration purposes. Actual fields depend on the Pydantic schema defined in the notebook.*

## 🎯 Learning Outcomes

- Integrating an LLM API with Python.
- Designing structured and reusable prompts.
- Extracting information from unstructured text.
- Generating structured JSON responses.
- Defining and validating data models with Pydantic.
- Handling parsing and validation errors.
- Managing API credentials securely.
- Building reusable AI-powered data extraction pipelines.

## 👩‍💻 Author

**Priyanka Balamurugan**

B.Tech Artificial Intelligence & Machine Learning Student | Aspiring AI/ML Developer

- GitHub: [@priyanka-b-aiml](https://github.com/priyanka-b-aiml)
- LinkedIn: [Priyanka Balamurugan](https://www.linkedin.com/in/priyanka-balamurugan-471915382/)

## 🏆 Program

**Datheon Academy — Task 1: Structured LLM Prompt Pipeline & JSON Extractor**

---

<p align="center">
  <strong>Built with Python, Google Gemini, and Pydantic 🚀</strong>
</p>

<p align="center">
  <em>Learning, building, and growing in AI/ML.</em>
</p>
