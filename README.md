# Drug Docking Automation Script

An automated workflow for running FDA-approved drug docking simulations against the Rab27a protein.

---

## What It Does

- Pulls FDA-approved drugs from ChemInfo DrugBank
- Looks up SMILES notation for each drug via PubChem
- Downloads the Rab27a protein structure (PDB file) from AlphaFold
- Submits docking simulations to SwissDock for each drug

---

## Setup (VS Code)

**1. Open the project folder**

Go to `File → Open Folder` and select `drug_docking_automation`.

**2. Open a terminal**

Go to `Terminal → New Terminal` or press `` Ctrl+` ``.

**3. Create a virtual environment**

Windows:
```
python -m venv venv
venv\Scripts\activate
```

Mac/Linux:
```
python3 -m venv venv
source venv/bin/activate
```

**4. Install dependencies**
```
pip install -r requirements.txt
```

**5. Install Playwright**
```
playwright install chromium
```

**6. Run the script**
```
python main.py
```

---

## Configuration

Open `main.py` and edit the `CONFIG` dictionary to match your setup:

```python
CONFIG = {
    "email": "your@email.com",               # Where SwissDock sends results
    "protein_name": "Rab27a",                # Target protein
    "alphafold_url": "https://...",          # AlphaFold entry URL
    "output_folder": "Docking_Simulations",  # Local output path
    "headless": False,                       # Set True to hide the browser
    "slow_mo": 500,                          # Delay between actions (ms)
}
```

---

## Output

- PDB files are saved to `~/Docking_Simulations/`
- Docking results are emailed to the address in your config

---

## Things to Know

**Web automation is fragile.** If a site updates its UI, selectors may break and need adjusting.

**Be respectful of rate limits.** The script includes delays between requests, but don't hammer the APIs.

**CAPTCHAs happen.** Some sites may require a login or manual intervention — keep an eye on it the first time you run it.

**SwissDock uses a queue.** Results don't come back instantly; they'll arrive by email once the job finishes.

---

## Troubleshooting

**"Playwright not found"**
```
pip install playwright
playwright install
```

**Browser isn't opening**
- Make sure `headless` is set to `False`
- Try running `playwright install chromium` again

**"Element not found" errors**
- The site's UI may have changed
- Try increasing the `slow_mo` value
- Check if a login is required

**Download failed**
- Check your internet connection
- Make sure the output folder has write permissions

---

## Using a Different Protein

1. Find your protein on [AlphaFold](https://alphafold.ebi.ac.uk/)
2. Copy its entry URL
3. Update `CONFIG["alphafold_url"]` and `CONFIG["protein_name"]` in `main.py`
4. Or download and use PDB file from AlphaFold

---

## Fallback (Manual)

If the automation breaks, here's how to do it by hand:

1. Go to [PubChem](https://pubchem.ncbi.nlm.nih.gov/) and search for your drug
2. Copy the "Canonical SMILES" value
3. Go to [SwissDock](https://www.swissdock.ch/) and click "Docking with AutoDock Vina"
4. Paste the SMILES and click "Prepare Ligand"
5. Upload your PDB file and click "Prepare Target"
6. Review the parameters, enter your email, and start the job
