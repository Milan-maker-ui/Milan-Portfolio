# Milan Arote — Portfolio

A responsive personal portfolio website for Junior AI/ML Engineer, Data Scientist, Python, Data Analytics and LLM opportunities.

## Files

- `index.html` — portfolio content and page structure
- `style.css` — responsive styling and light/dark themes
- `script.js` — mobile navigation, theme toggle and footer year
- `app.py` — optional FastAPI portfolio API (not required for GitHub Pages)
- `requirements.txt` — Python dependencies for the optional API
- `resume/Milan_Arote_Resume.pdf` — one-page resume linked from the Contact section
- `assets/` — place profile and project images here if you add them

## Projects shown

Legal AI Assistant, AI Music Emotion Assistant, Image Caption Generator, Flower Image Classification, Breast Cancer Prediction, Text Sentiment Analysis, Power BI Sales Dashboard and Spam Message Classifier.

## Preview locally

Open `index.html` in your browser. For a local web server, run:

```powershell
py -m http.server 5500
```

Then visit `http://localhost:5500`.

## Optional FastAPI backend

GitHub Pages serves static files only; it does not run Python/FastAPI.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app:app --reload
```

Open `http://127.0.0.1:8000/docs` to explore the API.

## Publish with GitHub Pages

1. Create a public repository named `Milan-Portfolio` under `Milan-maker-ui`.
2. Upload the contents of this folder to the repository root.
3. Open **Settings → Pages**.
4. Under **Build and deployment**, choose **Deploy from a branch**.
5. Select branch `main` and folder `/ (root)`, then save.
6. After deployment, the site URL should be:
   `https://milan-maker-ui.github.io/Milan-Portfolio/`

## Before publishing

- Review `resume/Milan_Arote_Resume.pdf` and replace it whenever you update your resume.
- Confirm each project repository is public and replace the two GitHub repository-list links with direct repository URLs when available.
- Add project screenshots to `assets/projects/` if you want image previews.
- Review all contact details and project descriptions before making the repository public.
