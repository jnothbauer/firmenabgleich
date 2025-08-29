import csv
import os
from thefuzz import fuzz

SIMILARITY_THRESHOLD = 90  # Adjust for fuzziness (0-100)

def read_companies_from_csv(file_path):
    companies = []
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return companies
    with open(file_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile, delimiter=';')
        for row in reader:
            companies.append(row)
    return companies

def main():
    print("Firmenabgleich - Company Data Set Finder")
    csv_path = input("Enter path to existing companies CSV file: ").strip()
    companies = read_companies_from_csv(csv_path)
    if not companies:
        print("No companies loaded. Check your CSV file.")
        return
    print(f"Loaded {len(companies)} companies from {csv_path}")
    print("\nEnter company names to search for (press Enter with blank input to stop)")
    
    while True:
        search_name = input("\nEnter a company name to search for: ").strip()
        if not search_name:
            break
            
        matches = []
        for c in companies:
            name = c.get('Firmenname', '')
            if name and fuzz.token_set_ratio(search_name.lower(), name.lower()) >= SIMILARITY_THRESHOLD:
                matches.append(c)
                
        if matches:
            print(f"Found {len(matches)} similar companies:")
            for match in matches:
                print(match.get('Firmenname', '[No Firmenname]'))
        else:
            print("No similar companies found.")

if __name__ == "__main__":
    main()
