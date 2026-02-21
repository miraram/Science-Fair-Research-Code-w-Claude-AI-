"""
SwissDock AutoDock Vina Automation Script - FIXED VERSION
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os

EMAIL = "mirasdockingsimulations@gmail.com"
PDB_FILE_PATH = "/Users/miraram/Downloads/AF-P51159-F1-model_v6.pdb"

DRUGS = [
    {"name": "Articaine", "smiles": "CCCNC(C)C(=O)Nc1ccc(C)c(S(C)=O)c1"}
]


def setup_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    
    driver = webdriver.Chrome(options=options)
    return driver


def check_for_green_checkmark(driver, section_num):
    """Check if green checkmark appears for a section (1-5)"""
    try:
        checkmark = driver.find_element(By.XPATH, 
            f"(//section)[{section_num}]//*[local-name()='svg' and (contains(@class, 'text-green') or contains(@class, 'check') or contains(@stroke, 'green'))]"
        )
        return True
    except:
        pass
    try:
        checkmark = driver.find_element(By.XPATH, 
            f"(//section)[{section_num}]//*[contains(@class, 'text-green')]"
        )
        return True
    except:
        pass
    try:
        checkmark = driver.find_element(By.XPATH, 
            f"(//section)[{section_num}]//*[contains(@class, 'green') or contains(@class, 'success') or contains(@class, 'check')]"
        )
        return True
    except:
        return False


def click_and_wait_for_checkmark(driver, button_xpath, section_num, button_name, max_wait=60):
    """Click button and wait for green checkmark, retry if needed"""
    print(f"   Clicking '{button_name}'...")
    
    max_attempts = 5
    attempt = 0
    
    while attempt < max_attempts:
        try:
            button = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, button_xpath))
            )
            driver.execute_script("arguments[0].scrollIntoView(true);", button)
            time.sleep(0.3)
            button.click()
            attempt += 1
            print(f"   Clicked {button_name} (attempt {attempt})")
        except Exception as e:
            print(f"   Could not click button: {e}")
            time.sleep(1)
            continue
        
        start_time = time.time()
        while time.time() - start_time < max_wait:
            if check_for_green_checkmark(driver, section_num):
                print(f"   ✓ Green checkmark detected for {button_name}!")
                return True
            
            try:
                button = driver.find_element(By.XPATH, button_xpath)
                if button.is_enabled():
                    classes = button.get_attribute("class") or ""
                    if "bg-red" in classes or "enabled" in classes:
                        print(f"   Button turned red again, waiting 1 second then retrying...")
                        time.sleep(1)
                        break
            except:
                pass
            
            time.sleep(0.2)
        else:
            print(f"   Timeout waiting for checkmark, moving on...")
            return True
    
    print(f"   Max attempts reached for {button_name}")
    return False


def run_docking(driver, drug_name, smiles, pdb_path, email, is_first_run=True):
    print(f"\n{'='*60}")
    print(f"Processing: {drug_name}")
    print(f"{'='*60}")
    
    try:
        print("Step 1: Navigating to SwissDock...")
        driver.get("https://www.swissdock.ch/")
        time.sleep(1)
        
        print("Clicking 'Docking with AutoDock Vina' tab...")
        try:
            vina_tab = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Docking with AutoDock Vina')] | //a[contains(text(), 'Docking with AutoDock Vina')] | //*[contains(text(), 'AutoDock Vina')]"))
            )
            vina_tab.click()
            time.sleep(1)
        except:
            print("Already on Vina page or tab not found, continuing...")

        # SECTION 1: Submit a ligand
        print("Step 2: Entering SMILES code...")
        smiles_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, 
                "//input[@type='text'][ancestor::*[contains(text(), 'SMILES')] or preceding::*[contains(text(), 'SMILES')]] | "
                "//input[contains(@placeholder, 'SMILES')] | "
                "//label[contains(text(), 'SMILES')]/following::input[1] | "
                "//input[@id='smiles'] | "
                "(//section[contains(., 'Submit a ligand')]//input[@type='text'])[1] | "
                "(//h2[contains(text(), 'ligand')]/following::input[@type='text'])[1] | "
                "(//input[@type='text'])[1]"
            ))
        )
        smiles_input.clear()
        smiles_input.send_keys(smiles)
        print(f"   Entered SMILES: {smiles[:50]}...")
        time.sleep(2)
        
        print("Step 3: Prepare ligand...")
        prepare_ligand_xpath = "//button[contains(text(), 'Prepare ligand')] | //input[@value='Prepare ligand'] | //*[text()='Prepare ligand']"
        click_and_wait_for_checkmark(driver, prepare_ligand_xpath, 1, "Prepare ligand", max_wait=30)
        
        # SECTION 2: Submit a target - INSTANT FILE UPLOAD (no dialog)
        print("Step 4: Uploading PDB file (instant - no dialog)...")
        
        # Find ALL file inputs and make them visible
        file_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='file']")
        print(f"   Found {len(file_inputs)} file input(s)")
        
        # Use the second file input (for PDB), make it visible and send file path directly
        if len(file_inputs) >= 2:
            pdb_file_input = file_inputs[1]
        else:
            pdb_file_input = file_inputs[0]
        
        # Make the file input visible (in case it's hidden)
        driver.execute_script("arguments[0].style.display = 'block';", pdb_file_input)
        driver.execute_script("arguments[0].style.visibility = 'visible';", pdb_file_input)
        driver.execute_script("arguments[0].style.opacity = '1';", pdb_file_input)
        
        # Send file path directly - this should NOT open a dialog
        pdb_file_input.send_keys(pdb_path)
        print(f"   Uploaded: {pdb_path}")
        
        print("Step 5: Prepare target...")
        prepare_target_xpath = "//button[contains(text(), 'Prepare target')] | //input[@value='Prepare target'] | //*[text()='Prepare target']"
        click_and_wait_for_checkmark(driver, prepare_target_xpath, 2, "Prepare target", max_wait=90)
        
        # SECTION 3/4: Check parameters
        print("Step 6: Check parameters...")
        check_params_xpath = "//button[contains(text(), 'Check parameters')] | //input[@value='Check parameters'] | //*[text()='Check parameters']"
        click_and_wait_for_checkmark(driver, check_params_xpath, 4, "Check parameters", max_wait=30)
        
        # SECTION 5: Start docking
        print("Step 7: Entering email and job name...")
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(1)
        
        job_name = f"{drug_name} & Rab27a"
        
        email_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, 
                "//input[contains(@placeholder, 'email') or contains(@type, 'email')] | "
                "//label[contains(text(), 'email')]/following::input[1] | "
                "(//section[contains(., 'Start docking')]//input[@type='text'])[1] | "
                "(//h2[contains(text(), 'docking')]/following::input[@type='text'])[1]"
            ))
        )
        email_input.clear()
        email_input.send_keys(email)
        print(f"   Entered email: {email}")
        
        try:
            job_input = driver.find_element(By.XPATH, 
                "//label[contains(text(), 'docking name')]/following::input[1] | "
                "//*[contains(text(), 'docking name')]/following::input[1] | "
                "(//section[contains(., 'Start docking')]//input[@type='text'])[2] | "
                "(//h2[contains(text(), 'docking')]/following::input[@type='text'])[2]"
            )
            job_input.clear()
            job_input.send_keys(job_name)
            print(f"   Entered job name: {job_name}")
        except Exception as e:
            print(f"   Could not find job name input: {e}")
        
        time.sleep(1)
        
        print("Step 8: Clicking 'START DOCKING'...")
        start_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, 
                "//button[contains(text(), 'START DOCKING')] | "
                "//input[@value='START DOCKING'] | "
                "//*[text()='START DOCKING']"
            ))
        )
        driver.execute_script("arguments[0].scrollIntoView(true);", start_btn)
        time.sleep(0.5)
        start_btn.click()
        
        print(f"\n✓ Submitted docking job for {drug_name}!")
        print(f"  Job name: {job_name}")
        print(f"  Results will be sent to: {email}")
        
        time.sleep(5)
        return True
        
    except Exception as e:
        print(f"\n✗ Error processing {drug_name}: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


def main():
    if not os.path.exists(PDB_FILE_PATH):
        print("="*60)
        print("ERROR: PDB file not found!")
        print(f"Expected path: {PDB_FILE_PATH}")
        print("="*60)
        return
    
    if not DRUGS:
        print("ERROR: No drugs in the DRUGS list!")
        return
    
    print("="*60)
    print("SwissDock AutoDock Vina Automation")
    print("="*60)
    print(f"Email: {EMAIL}")
    print(f"PDB File: {PDB_FILE_PATH}")
    print(f"Number of drugs to process: {len(DRUGS)}")
    print("="*60)
    
    print("\nInitializing Chrome browser...")
    driver = setup_driver()
    
    successful = 0
    failed = 0
    
    try:
        for i, drug in enumerate(DRUGS):
            is_first = (i == 0)
            success = run_docking(
                driver=driver,
                drug_name=drug["name"],
                smiles=drug["smiles"],
                pdb_path=PDB_FILE_PATH,
                email=EMAIL,
                is_first_run=is_first
            )
            
            if success:
                successful += 1
            else:
                failed += 1
            
            if i < len(DRUGS) - 1:
                print("\nMoving to next drug...")
    
    except KeyboardInterrupt:
        print("\n\nScript interrupted by user.")
    
    finally:
        print("\n" + "="*60)
        print("SUMMARY")
        print("="*60)
        print(f"Successful: {successful}")
        print(f"Failed: {failed}")
        print(f"Total: {len(DRUGS)}")
        print("="*60)
        
        input("\nPress Enter to close the browser...")
        driver.quit()


if __name__ == "__main__":
    main()