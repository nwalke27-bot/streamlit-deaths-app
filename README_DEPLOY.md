
Streamlit app: Yearly Deaths by Clinic
Files included:
- app.py : Streamlit application
- requirements.txt : Python requirements

To run locally:
1. Install dependencies: pip install -r requirements.txt
2. Run: streamlit run app.py
3. The app expects the dataset at /mnt/data/yearly_deaths_by_clinic.csv (same folder).

To deploy to Streamlit Cloud:
- Create a GitHub repo with app.py, requirements.txt and the CSV (or load CSV from a public URL).
- Create a Streamlit Community Cloud app, connect the GitHub repo, and deploy.
