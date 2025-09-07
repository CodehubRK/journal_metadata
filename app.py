from habanero import Crossref
import pandas as pd

# Initialize CrossRef
cr = Crossref()

def get_journal_metadata(title, author, journal_name):
    """
    Search journal metadata using manuscript title, author name, and journal name.
    """
    try:
        # Search in Crossref
        results = cr.works(
            query_title=title,
            query_author=author,
            query_container_title=journal_name,
            limit=1
        )

        if "message" in results and "items" in results["message"] and len(results["message"]["items"]) > 0:
            item = results["message"]["items"][0]
            
            # Extract metadata safely
            doi = item.get("DOI", "Not Found")
            found_title = item.get("title", ["Not Found"])[0]
            journal = item.get("container-title", ["Not Found"])[0]
            volume = item.get("volume", "Not Found")
            issue = item.get("issue", "Not Found")
            page = item.get("page", "Not Found")
            year = item.get("issued", {}).get("date-parts", [[None]])[0][0]

            return {
                "Title": found_title,
                "Author": author,
                "Journal": journal,
                "DOI": doi,
                "Volume": volume,
                "Issue": issue,
                "Page": page,
                "Year": year
            }
        else:
            return {"Error": "No results found"}
    except Exception as e:
        return {"Error": str(e)}

# 🔹 Get input from user
title = input("Enter Manuscript Title: ")
author = input("Enter Author Name: ")
journal_name = input("Enter Journal Name: ")

# Fetch metadata
metadata = get_journal_metadata(title, author, journal_name)

# Show result in a DataFrame
df = pd.DataFrame([metadata])
display(df)