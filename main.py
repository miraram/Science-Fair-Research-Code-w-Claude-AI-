"""
SMILES Code Fetcher
===================
Fetches Isomeric SMILES codes from PubChem for all drugs in drugnames.txt

Example: Abacavir -> C1CC1NC2=C3C(=NC(=N2)N)N(C=N3)[C@@H]4C[C@@H](C=C4)CO

Requirements:
    pip3 install requests
"""

import requests
import time
from pathlib import Path

# Get the script's directory
script_dir = Path(__file__).parent

# Input and output files
input_file = script_dir / "drugnames.txt"
output_file = script_dir / "smiles_codes.txt"

def get_smiles_from_pubchem(drug_name):
    """Fetch Isomeric SMILES code from PubChem API."""
    try:
        # PubChem REST API - search by name, get Isomeric SMILES (with stereochemistry)
        url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{drug_name}/property/IsomericSMILES/JSON"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            smiles = data['PropertyTable']['Properties'][0]['IsomericSMILES']
            return smiles
        else:
            return "NOT FOUND"
    except Exception as e:
        return "NOT FOUND"

def main():
    print("🧬 SMILES CODE FETCHER (Isomeric)")
    print("="*50)
    
    # Read drug names
    drug_names = []
    with open(input_file, 'r') as f:
        for line in f:
            # Remove number and period prefix (e.g., "1. Abacavir" -> "Abacavir")
            parts = line.strip().split('. ', 1)
            if len(parts) == 2:
                drug_names.append(parts[1])
    
    print(f"📋 Found {len(drug_names)} drugs to process")
    print("⏳ This will take a few minutes...\n")
    
    # Fetch SMILES for each drug
    results = []
    found_count = 0
    
    for i, drug in enumerate(drug_names, 1):
        smiles = get_smiles_from_pubchem(drug)
        results.append((i, drug, smiles))
        
        if smiles != "NOT FOUND":
            found_count += 1
            status = "✓"
        else:
            status = "✗"
        
        # Progress update every 50 drugs
        if i % 50 == 0:
            print(f"   Processed {i}/{len(drug_names)} drugs... ({found_count} SMILES found)")
        
        # Small delay to be nice to the API
        time.sleep(0.2)
    
    # Save to file
    with open(output_file, 'w') as f:
        for num, drug, smiles in results:
            f.write(f"{num}. {smiles}\n")
    
    print(f"\n✅ Done!")
    print(f"   Total drugs: {len(drug_names)}")
    print(f"   SMILES found: {found_count}")
    print(f"   Not found: {len(drug_names) - found_count}")
    print(f"📄 Saved to: {output_file}")

if __name__ == "__main__":
    main()
