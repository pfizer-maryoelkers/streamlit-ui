# Transactional Detail UI

Streamlit front end for the Financial Automation Report Generator. It contains only the UI, theme and
user guide. The processing engine (`tdf_core`) lives in a private repository and is installed at runtime.

## Run locally
```
pip install -r requirements.txt
pip install -e <path to the private transactional-detail-file-automation repo>
streamlit run app.py
```

## Deploy on Streamlit Cloud
Add these to the app's **Secrets** (never commit them):
```
TDF_CORE_TOKEN = "github_pat_..."   # read-only, with read access to the private repo
TDF_CORE_REF   = "split-package"    # branch/tag/commit of the private repo
```
No data, credentials or pipeline code are stored in this repository.
