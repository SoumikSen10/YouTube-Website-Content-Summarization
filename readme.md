# YouTube & Website Content Summarization using LangChain and Groq

This project is a GenAI-powered Streamlit application that summarizes content from **YouTube videos** and **web pages** using **LangChain** and **Groq LLMs**.  
It supports multiple text summarization strategies and is built with compatibility for stable LangChain versions.

---

## 🚀 Features

- 🔗 Accepts **YouTube URLs** and **generic website URLs**
- 🧠 Uses **Groq-hosted LLMs** for fast inference
- 📄 Automatically loads and processes long-form content
- ✂️ Handles large text using chunking strategies
- 🧪 Demonstrates **three summarization techniques**:
  - Stuff
  - Map-Reduce
  - Refine
- 🎨 Clean and simple **Streamlit UI**

---

## 🧠 Summarization Techniques Used

### 1️⃣ Stuff Summarization
- Entire content is passed to the LLM in a single prompt
- Best for short documents
- Implemented using LangChain summarization chains

### 2️⃣ Map-Reduce Summarization
- Content is split into chunks
- Each chunk is summarized independently (Map step)
- Individual summaries are combined into a final summary (Reduce step)
- Suitable for large documents

### 3️⃣ Refine Summarization
- First chunk generates an initial summary
- Each subsequent chunk incrementally refines the summary
- Produces coherent summaries for long documents

Each technique is demonstrated in a **separate Jupyter Notebook** for clarity.

---

## 🏗️ Tech Stack

- **Python**
- **LangChain**
- **Groq LLM (ChatGroq)**
- **Streamlit**
- **PyPDF / YouTube / URL loaders**
- **RecursiveCharacterTextSplitter**

---

## 📂 Project Structure

```

├── app.py
├── notebooks/
│   ├── stuff_summarization.ipynb
│   ├── map_reduce_summarization.ipynb
│   └── refine_summarization.ipynb
├── requirements.txt
├── README.md

````

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
````

### 2️⃣ Create and activate virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Set Groq API Key

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ Run the Streamlit App

```bash
streamlit run app.py
```

* Enter your **Groq API Key**
* Paste a **YouTube video URL** or **website URL**
* Click **Summarize**

---

## ⚠️ Important Notes (LangChain Compatibility)

* The project is built for a **stable LangChain version**
* Newer features like `use_ytdlp` are intentionally avoided to prevent breaking changes
* YouTube metadata fetching is disabled to ensure reliable transcript loading
* All summarization logic is implemented using **supported APIs only**

---

## 🧪 Error Handling

* Prevents app execution before API key is provided
* Validates URLs before processing
* Gracefully handles rate limits and loader errors

---

## 📌 Use Cases

* Summarizing long YouTube talks or lectures
* Quickly understanding blog articles or documentation
* Learning and comparing LLM summarization strategies
* Academic and GenAI portfolio projects

---

## 🧑‍💻 Author

**Soumik Sen**
Built as part of GenAI and LangChain hands-on learning and experimentation.

---

## ⭐ Future Enhancements

* Add language selection
* Export summaries as PDF
* Token usage and cost tracking
* Support for playlists or multiple URLs


