# Karl Angelo Campilan — Streamlit Portfolio

A Python + Streamlit version of the original HTML portfolio.

## Run locally

1. Install Python 3.9 or newer.
2. Open a terminal in this project folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   streamlit run app.py
   ```

## Customize your portfolio

Open `app.py` and edit the portfolio details near the top:
- `EMAIL`
- `FACEBOOK_URL`
- `SERVICES`
- `SKILLS`
- `PROJECTS`

To add project images or videos:
1. Create the folder `assets/projects/`.
2. Copy your files into it.
3. Change each project's `file` value in `PROJECTS` to the filename, for example `logo1.jpg` or `edit.mp4`.
4. Commit and push the changes to GitHub.

The hero/profile image from the original HTML is included as `assets/hero.jpg`.

## Deploy with GitHub and Streamlit Community Cloud

1. Create a new repository on GitHub.
2. Upload `app.py`, `requirements.txt`, `README.md`, `.gitignore`, and the `assets` folder.
3. Open https://share.streamlit.io/ and sign in with GitHub.
4. Choose **Create app**, select your repository and branch, and set the main file path to `app.py`.
5. Deploy. Streamlit will install the packages listed in `requirements.txt`.

## Project structure

```text
kca_portfolio_streamlit/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── assets/
    └── hero.jpg
```
