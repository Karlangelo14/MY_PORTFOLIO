# Karl Angelo Campilan Portfolio — Original Design Preserved

This Streamlit app displays the original portfolio HTML inside Streamlit. The HTML/CSS/SVG/JavaScript design is retained rather than rebuilt with Streamlit widgets. The email link assignment was corrected so the Hire/Email button opens an email draft.

## Run locally

```powershell
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

## Deploy with GitHub + Streamlit Community Cloud

1. Upload `app.py`, `portfolio.html`, `requirements.txt`, and `README.md` to a GitHub repository.
2. In Streamlit Community Cloud, create an app from that repository.
3. Set the main file path to `app.py` and deploy.

## Edit portfolio content

Edit `portfolio.html` to change the original website content, colors, styles, project list, email address, or Facebook URL. Keep `portfolio.html` beside `app.py`.
