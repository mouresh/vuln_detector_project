from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import requests, subprocess, re, os
from transformers import RobertaTokenizer, RobertaForSequenceClassification
import torch

app = FastAPI()
templates = Jinja2Templates(directory="app/templates")

# ✅ Model directory
model_path = "fine_tuned_codebert"

# ✅ Load tokenizer
try:
    tokenizer = RobertaTokenizer.from_pretrained(model_path)
    print("✅ Tokenizer loaded successfully")
except Exception as e:
    print(f"⚠️ Tokenizer missing, using base CodeBERT tokenizer: {e}")
    tokenizer = RobertaTokenizer.from_pretrained("microsoft/codebert-base")
    tokenizer.save_pretrained(model_path)

# ✅ Load model (automatically loads pytorch_model.bin or model.safetensors)
try:
    model = RobertaForSequenceClassification.from_pretrained(model_path)
    print("✅ Model loaded successfully (PyTorch or Safetensors)")
except Exception as e:
    print(f"⚠️ Model load failed, attempting safetensors only: {e}")
    model = RobertaForSequenceClassification.from_pretrained(model_path, from_tf=False)
model.eval()

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/scan", response_class=HTMLResponse)
def scan_website(request: Request, url: str = Form(...)):
    try:
        response = requests.get(url, timeout=10)
        html_content = response.text
    except Exception as e:
        return templates.TemplateResponse(
            "result.html",
            {"request": request, "url": url, "semgrep_result": f"❌ Error fetching {url}: {e}", "ml_results": []},
        )

    # 🧹 Extract only real JavaScript, skip metadata scripts
    snippets = [
        s for s in re.findall(r"<script.*?>(.*?)</script>", html_content, re.DOTALL)
        if "@context" not in s and "application/ld+json" not in s
    ]

    # 💾 Save the HTML file using UTF-8 encoding
    with open("temp_scan.html", "w", encoding="utf-8") as f:
        f.write(html_content)

    # ⚙️ Run Semgrep safely with UTF-8 enforced
    try:
        semgrep_result = subprocess.run(
            ["semgrep", "--config=auto", "temp_scan.html"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore"
        ).stdout
    except Exception as e:
        semgrep_result = f"⚠️ Semgrep scan failed: {e}"

    # 🤖 Run ML model on code snippets
    ml_results = []
    for code in snippets[:10]:  # Limit to 10
        inputs = tokenizer(
            code,
            return_tensors="pt",
            truncation=True,
            padding=True,
            max_length=256
        )
        with torch.no_grad():
            outputs = model(**inputs)
            probs = torch.nn.functional.softmax(outputs.logits, dim=-1)
            vuln_prob = probs[0][1].item()

        ml_results.append({
            "code": code[:100].replace("\n", " ").replace("\r", " "),
            "vuln_prob": vuln_prob
        })

    return templates.TemplateResponse(
        "result.html",
        {"request": request, "url": url, "semgrep_result": semgrep_result, "ml_results": ml_results},
    )
