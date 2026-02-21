# 🧬 Drug Docking Automation Script

Automated workflow for FDA-approved drug docking simulations with Rab27a protein.

## What This Script Does

1. **Fetches FDA-approved drugs** from ChemInfo DrugBank
2. **Looks up SMILES notation** for each drug from PubChem
3. **Downloads the Rab27a protein structure** (PDB file) from AlphaFold
4. **Submits docking simulations** to SwissDock for each drug

## 📋 Prerequisites

- **Python 3.10+** installed
- **VS Code** with Python extension
- **Internet connection**

## 🚀 Setup Instructions (VS Code)

### Step 1: Open the folder in VS Code

```
File → Open Folder → Select "drug_docking_automation"
```

### Step 2: Open Terminal in VS Code

```
Terminal → New Terminal (or press Ctrl+`)
```

### Step 3: Create a virtual environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Install Playwright browsers

```bash
playwright install chromium
```

### Step 6: Run the script

```bash
python main.py
```

## ⚙️ Configuration

Edit the `CONFIG` dictionary in `main.py` to customize:

```python
CONFIG = {
    "email": "mira.ram2020@gmail.com",      # Your email for SwissDock
    "protein_name": "Rab27a",                # Target protein name
    "alphafold_url": "https://...",          # AlphaFold entry URL
    "output_folder": "Docking_Simulations",  # Where to save files
    "headless": False,                       # True = no browser window
    "slow_mo": 500,                          # Delay between actions (ms)
}
```

## 📁 Output

- **PDB files** are saved to `~/Docking_Simulations/`
- **Docking results** will be emailed to the configured email address

## ⚠️ Important Notes

1. **Website Changes**: Web automation is fragile. If websites update their UI, selectors may need adjustment.

2. **Rate Limiting**: Be respectful of the services. The script includes delays between requests.

3. **Manual Intervention**: Some sites may have CAPTCHAs or require login. You may need to intervene manually.

4. **SwissDock Queues**: Docking jobs are queued on SwissDock servers. Results arrive via email.

## 🔧 Troubleshooting

### "Playwright not found"
```bash
pip install playwright
playwright install
```

### "Browser not opening"
- Make sure `headless: False` is set
- Try running `playwright install chromium` again

### "Element not found" errors
- Websites may have updated their UI
- Try increasing `slow_mo` value
- Check if the website requires login

### "Download failed"
- Check your internet connection
- The download folder may not have write permissions

## 📝 Customizing for Different Proteins

To dock against a different protein:

1. Find the protein on AlphaFold: https://alphafold.ebi.ac.uk/
2. Copy the entry URL
3. Update `CONFIG["alphafold_url"]` in the script
4. Update `CONFIG["protein_name"]` for job naming

## 🤝 Manual Fallback

If automation fails, here are the manual steps:

1. Go to https://pubchem.ncbi.nlm.nih.gov/
2. Search for your drug
3. Copy the "Canonical SMILES" value
4. Go to https://www.swissdock.ch/
5. Click "Docking with AutoDock Vina"
6. Paste SMILES, click "Prepare Ligand"
7. Upload PDB file, click "Prepare Target"
8. Check parameters, enter email, start docking

## 📄 License

This script is provided for educational and research purposes.
