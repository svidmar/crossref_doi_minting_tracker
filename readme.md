# Crossref DOI Minting Tracker

A Streamlit app to explore DOIs minted under a specific prefix using the [Crossref REST API](https://api.crossref.org/).

## Features

- Query Crossref by DOI prefix
- Filter DOIs by creation year range
- View key metadata:
  - DOI
  - Title
  - Type
  - Publisher
  - Issued, Created, and Deposited dates
- Export results to CSV

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/svidmar/crossref-doi-minting-tracker.git
   cd crossref-doi-minting-tracker
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the app:
   ```bash
   streamlit run CDMT.py
   ```

## Created By

**Søren Vidmar**  
🔗 [ORCID](https://orcid.org/0000-0003-3055-6053)  
🏫 Aalborg University  
📧 [sv@aub.aau.dk](mailto:sv@aub.aau.dk)  
📦 [GitHub](https://github.com/svidmar)

## 📄 License

MIT License