
# 🛡️ AI-Powered Vulnerability Detection System

This project is an **AI-driven web vulnerability scanner** that combines **machine learning (CodeBERT)** and **static code analysis (Semgrep)** to detect potential vulnerabilities in website code automatically.

---

## 🚀 Features

✅ **FastAPI Web App** – lightweight, fast backend framework
✅ **AI-based Vulnerability Detection** – fine-tuned CodeBERT model
✅ **Static Analysis** – Semgrep auto rule-based scanning
✅ **Beautiful UI** – glassmorphism design with responsive dashboard
✅ **Detailed Results** – color-coded risk levels (Low / Medium / High)

---

## 📁 Folder Structure

```
vuln_detector_project/
│
├── app/
│   ├── main.py                    # FastAPI backend
│   ├── templates/
│   │   ├── index.html             # Frontend homepage
│   │   └── result.html            # Results dashboard
│
├── fine_tuned_codebert/           # Trained model folder
│   ├── config.json
│   ├── pytorch_model.bin
│   ├── vocab.json
│   ├── merges.txt
│   ├── tokenizer_config.json
│   └── special_tokens_map.json
│
├── requirements.txt               # Dependencies
└── README.md                      # Documentation (this file)
```

---

## 🧠 How It Works

1. **User enters a website URL.**
2. The app downloads the HTML content.
3. **Semgrep** performs a static code scan on the HTML/JS.
4. **CodeBERT ML model** analyzes extracted code snippets for potential vulnerabilities.
5. The app displays:

   * Semgrep security warnings
   * ML-predicted vulnerability probabilities (color coded by risk)

---

## ⚙️ Step 1 — Prerequisites

Make sure you have installed:

* **Python 3.11+**
* **pip** (Python package manager)
* **Git** (optional, for cloning)
* **Internet connection** (for Semgrep rules download)

---

## 📦 Step 2 — Setup Instructions

### 1️⃣ Clone or Create the Project

If you already have the files, open the folder in VS Code or your IDE.

Otherwise, clone manually:

```bash
git clone https://github.com/yourusername/vuln_detector_project.git
cd vuln_detector_project
```

---

### 2️⃣ Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it:

* **Windows:**

  ```bash
  venv\Scripts\activate
  ```
* **Linux/macOS:**

  ```bash
  source venv/bin/activate
  ```

---

### 3️⃣ Install Required Packages

```bash
pip install -r requirements.txt
```

Expected last lines should show successful installs like:

```
Successfully installed fastapi uvicorn torch transformers semgrep ...
```

If you get any “build” or “wheel” warnings, you can safely ignore most of them.

---

## 🧩 Step 3 — Place the Model Files

Inside your project folder, create a directory named:

```
fine_tuned_codebert/
```

and place these files inside it:

```
config.json
pytorch_model.bin
vocab.json
merges.txt
special_tokens_map.json
tokenizer_config.json
```

> ⚠️ If you trained your model in a notebook, copy these from the `output_dir` used during training.

---

## 🧠 Step 4 — Verify the App Structure

Ensure the paths look like this:

```
vuln_detector_project/
 ├─ app/
 │   ├─ main.py
 │   └─ templates/
 │       ├─ index.html
 │       └─ result.html
 ├─ fine_tuned_codebert/
 │   ├─ pytorch_model.bin
 │   └─ config.json
 └─ requirements.txt
```

---

## 🚀 Step 5 — Run the FastAPI Server

From inside your project folder:

```bash
uvicorn app.main:app --reload
```

If `uvicorn` is not recognized, run:

```bash
python -m uvicorn app.main:app --reload
```

✅ You should see output like:

```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

---

## 🌐 Step 6 — Open the Web App

Open your browser and go to:

👉 [http://127.0.0.1:8000](http://127.0.0.1:8000)

You’ll see your **AI Vulnerability Scanner** homepage:

* A glassmorphism card
* An input box for the website URL
* A “Start Scan” button with animation

---

## ⚡ Step 7 — Scan a Website

1. Enter a website URL (like `https://example.com`)
2. Click **Start Scan**
3. Wait for results — the system will:

   * Run **Semgrep** to detect code pattern vulnerabilities
   * Run **CodeBERT** to analyze risky code snippets

---

## 📊 Step 8 — View the Results

You’ll be redirected to a stylish results page with:

| Section               | Description                                                     |
| --------------------- | --------------------------------------------------------------- |
| ⚙️ **Semgrep Report** | Displays static scan output (in a dark console-style box)       |
| 🤖 **ML Predictions** | Shows extracted JS snippets and their vulnerability probability |
| 🎨 **Color Codes**    | 🟢 Low Risk → 🟡 Medium Risk → 🔴 High Risk                     |

Example:

```
Code Snippet (first 100 chars)    Vulnerability Probability
<script>eval(input)</script>      🔴 High Risk (92.4%)
```

---

## ⚙️ Step 9 — Common Issues & Fixes

| Problem                           | Fix                                                  |
| --------------------------------- | ---------------------------------------------------- |
| `UnicodeEncodeError: charmap`     | Fixed by enforcing UTF-8 in `main.py`                |
| `ModuleNotFoundError: accelerate` | Run `pip install accelerate`                         |
| `Uvicorn not recognized`          | Run `python -m uvicorn app.main:app --reload`        |
| Model not loading                 | Ensure all model files are in `fine_tuned_codebert/` |
| Blank Semgrep results             | Try `pip install semgrep --upgrade`                  |

---

## 🧰 Technologies Used

| Tool                        | Purpose                               |
| --------------------------- | ------------------------------------- |
| **FastAPI**                 | Web framework                         |
| **Jinja2**                  | HTML templating                       |
| **Transformers (CodeBERT)** | ML model for vulnerability prediction |
| **PyTorch**                 | Deep learning backend                 |
| **Semgrep**                 | Static code analyzer                  |
| **Requests**                | Website content fetching              |

---

## 🖌️ UI Highlights

### 🌈 Home Page (`index.html`)

* Modern glassmorphism style
* Gradient header
* Animated dots simulating “scanning”

### 📊 Results Page (`result.html`)

* Clean dashboard layout
* Color-coded severity badges
* Copyable code snippets
* “Scan Another Website” button

---

## 🧪 Example Demo Flow

1️⃣ Run FastAPI
2️⃣ Visit: [http://127.0.0.1:8000](http://127.0.0.1:8000)
3️⃣ Enter URL → `https://example.com`
4️⃣ Click **Start Scan**
5️⃣ View results:

```
⚙️ Semgrep Report:
No findings detected.

🤖 ML Model Predictions:
function validateInput() {...}      🟢 Low Risk (12.45%)
eval(userInput)                     🔴 High Risk (92.11%)
```

---

## 🧾 License

This project is free for educational and research purposes.
You may use and modify it under the **MIT License**.

---

## 👨‍💻 Author

Gandhodi Mouresh
B.Tech CSE (Cybersecurity) — MITS

> Building smarter, AI-powered security tools 🧠🔐

