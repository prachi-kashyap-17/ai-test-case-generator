# 🧪 AI Test Case Generator

An AI-powered application that automatically generates software test cases from requirements documents using Large Language Models (LLMs).

## 📌 Project Overview

AI Test Case Generator helps QA testers generate test cases from software requirements.

Users upload:

- A software requirements PDF.
- An Excel template (`.xlsx`) containing predefined test case columns.

The AI reads the requirements, generates relevant test cases, and fills the uploaded Excel template automatically.

## ✨ Features

- Upload software requirements in PDF format.
- Upload a custom Excel test case template.
- Validate uploaded PDF documents.
- Validate Excel template headers.
- Generate positive and negative test scenarios.
- Generate structured test cases using AI.
- Download the completed Excel file.
- Simple and interactive Streamlit interface.
- Error handling for invalid files.

## 🛠️ Technologies Used

- Python
- LangChain
- Groq LLM
- PyPDFLoader
- Pydantic
- OpenPyXL
- Streamlit

## ⚙️ How It Works

1. User uploads a requirements PDF.
2. User uploads an Excel template.
3. The application validates both files.
4. AI reads and understands the software requirements.
5. AI generates relevant test cases.
6. Generated test cases are added to the Excel template.
7. User downloads the completed Excel file.

## 📊 Excel Template Format

The uploaded Excel template must contain these column headings:

1. Test Case ID
2. Title
3. Description
4. Preconditions
5. Test Steps
6. Expected Result
7. Priority

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/prachi-kashyap-17/ai-test-case-generator.git
```

### 2. Open the project folder

```bash
cd ai-test-case-generator
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

### 7. Run the application

```bash
streamlit run app.py
```

## 🎯 Project Objective

The main objective is to reduce the manual effort required to prepare software test cases and help QA testers create structured test documentation efficiently.

**Note:** This application generates test cases for manual testing. It does not execute tests on an actual website or application.

## 👩‍💻 Author

Prachi Kashyap
