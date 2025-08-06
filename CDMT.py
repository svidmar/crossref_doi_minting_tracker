import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="Crossref DOI Fetcher", layout="wide")

# Title and short description
st.title("📘 Crossref DOI Minting Tracker")
st.markdown("""
Explore DOIs minted under a specific prefix using Crossref’s REST API. Filter by creation date, view key metadata (title, type, publication and deposit dates), and export results for analysis.
""")

# Input for DOI prefix
prefix = st.text_input("Enter a DOI prefix (e.g., 10.1234):")

# Year range selection
col1, col2 = st.columns(2)
start_year = col1.number_input("From year", value=2000, min_value=1900, max_value=2100)
end_year = col2.number_input("Until year", value=2025, min_value=1900, max_value=2100)

# Number of results per request
rows = st.slider("How many DOIs to fetch per request?", min_value=10, max_value=1000, value=100)


# Helper to extract full date
def extract_date(item, key):
    try:
        date_parts = item.get(key, {}).get("date-parts", [[None, None, None]])[0]
        return "-".join(str(part) for part in date_parts if part is not None)
    except Exception:
        return None

# Year logic (for sorting/filtering)
def extract_year(item):
    for field in ["issued", "created", "deposited"]:
        year = item.get(field, {}).get("date-parts", [[None]])[0][0]
        if year:
            return year
    return None


if prefix and st.button("Fetch DOIs"):
    st.info("Fetching data from Crossref…")

    base_url = f"https://api.crossref.org/prefixes/{prefix}/works"
    filter_param = f"from-created-date:{start_year},until-created-date:{end_year}"
    all_results = []
    offset = 0

    with st.spinner("Loading DOIs..."):
        while True:
            url = f"{base_url}?rows={rows}&offset={offset}&filter={filter_param}"
            response = requests.get(url)

            if response.status_code != 200:
                st.error(f"Error fetching data: {response.status_code}")
                break

            items = response.json().get("message", {}).get("items", [])
            if not items:
                break

            for item in items:
                all_results.append({
                    "DOI": item.get("DOI", ""),
                    "Title": item.get("title", [""])[0],
                    "Type": item.get("type", ""),
                    "Year (fallback logic)": extract_year(item),
                    "Issued Date": extract_date(item, "issued"),
                    "Created Date": extract_date(item, "created"),
                    "Deposited Date": extract_date(item, "deposited"),
                    "Publisher": item.get("publisher", ""),
                    "URL": item.get("URL", "")
                })

            offset += rows

            # Safety limit
            if offset >= 5000:
                st.warning("Stopped after 5000 DOIs to avoid overload.")
                break

    if all_results:
        df = pd.DataFrame(all_results)
        st.success(f"Fetched {len(df)} DOIs.")
        st.dataframe(df, use_container_width=True)

        # Download button
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Download as CSV",
            data=csv,
            file_name="dois_by_prefix.csv",
            mime="text/csv"
        )
    else:
        st.warning("No DOIs found for the given prefix and year range.")

        st.markdown("---")
st.markdown("""
**Created by:**  
👤 Søren Vidmar  
🔗 [ORCID](https://orcid.org/0000-0003-3055-6053)  
🏫 Aalborg University  
📧 [sv@aub.aau.dk](mailto:sv@aub.aau.dk)  
📦 [GitHub](https://github.com/svidmar)
""")