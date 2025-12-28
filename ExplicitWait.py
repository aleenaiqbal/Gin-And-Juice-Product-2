# -------------------- IMPORT REQUIRED LIBRARIES --------------------
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# -------------------- CHROME OPTIONS --------------------
options = Options()  # Initialize Chrome options


# -------------------- XPATH LOCATORS --------------------

# Home page – View All Products button
ViewAllProductXpath = '/html/body/div[2]/section/section/a'

# Second product on product listing page
Product2Xpath = '/html/body/div[2]/section/div/section[3]/a[2]/span[2]'

# Stock dropdown
Stock = '//*[@id="stockCheckForm"]/select'

# Quantity dropdown
Quantity = '//*[@id="addToCartForm"]/select'

# Check stock button
CheckStockbtn = '//*[@id="stockCheckForm"]/button'

# Add to cart button
AddToCartBtn = '//*[@id="addToCartForm"]/button'

# View cart button
ViewCartBtn = '/html/body/div[2]/section/div/section/div[2]/span[5]/a'

# Product description paragraphs
Description = '/html/body/div[2]/section/div/section/div[2]/span[2]/p[1]'
Description2 = '/html/body/div[2]/section/div/section/div[2]/span[2]/p[2]'

# Place order button
Place_Order = '/html/body/div[2]/section/div/div/div[2]/div/form[2]/button'

# Login fields
Username = '/html/body/div/section/div/section/form/input[3]'
password = '/html/body/div/section/div/section/form/input[4]'
btnLogin = '/html/body/div/section/div/section/form/button'

# Quantity dropdown (reused)
prqty = '//*[@id="addToCartForm"]/select'

# Stock dropdown (reused)
StockChange = '//*[@id="stockCheckForm"]/select'

# Cart icon
iconchart = '//*[@id="scanMeHeader"]/section[2]/div/div/nav/ul[2]/li[2]/a/span'

# Single product price
itemprice = '/html/body/div[2]/section/div/div/div[1]/div/span[2]/span[2]'

# Cart total price
SumProduct = '/html/body/div[2]/section/div/div/div[2]/div/strong'


# -------------------- BROWSER SETUP --------------------

# Open Chrome in guest mode
options.add_argument('--guest')

# Launch Chrome browser
driver = webdriver.Chrome()

# Open website
driver.get("https://ginandjuice.shop/")

# Maximize browser window
driver.maximize_window()

# Explicit wait initialization
wait = WebDriverWait(driver, 10)


# -------------------- TEST EXECUTION --------------------

# Click on "View All Products"
element = wait.until(
    EC.visibility_of_element_located((By.XPATH, ViewAllProductXpath))
)
element.click()

# Click on second product
element2 = wait.until(
    EC.visibility_of_element_located((By.XPATH, Product2Xpath))
)
element2.click()

# Scroll down to make elements visible
driver.execute_script("window.scrollTo(0, 400);")


# -------------------- FIRST ADD TO CART --------------------

# Select quantity from dropdown
qtydropdown1 = wait.until(
    EC.presence_of_element_located((By.XPATH, prqty))
)
select1 = Select(qtydropdown1)
select1.select_by_index(5)

# Click Add to Cart
element3 = wait.until(
    EC.visibility_of_element_located((By.XPATH, AddToCartBtn))
)
element3.click()


# -------------------- SECOND ADD TO CART --------------------

# Change stock selection
stkdp1 = wait.until(
    EC.element_to_be_clickable((By.XPATH, StockChange))
)
select2 = Select(stkdp1)
select2.select_by_index(1)

# Change quantity
qtydropdown3 = wait.until(
    EC.element_to_be_clickable((By.XPATH, prqty))
)
select3 = Select(qtydropdown3)
select3.select_by_index(6)

# Click Add to Cart again
element4 = wait.until(
    EC.element_to_be_clickable((By.XPATH, AddToCartBtn))
)
element4.click()


# -------------------- THIRD ADD TO CART --------------------

# Change stock again
stkdp2 = wait.until(
    EC.presence_of_element_located((By.XPATH, StockChange))
)
Select(stkdp2).select_by_index(2)

# Select final quantity (index 7 → quantity 8)
qtydropdown6 = wait.until(
    EC.element_to_be_clickable((By.XPATH, prqty))
)
Select(qtydropdown6).select_by_index(7)

# Add to cart
wait.until(
    EC.element_to_be_clickable((By.XPATH, AddToCartBtn))
).click()


# -------------------- CART PAGE --------------------

# Click on cart icon
wait.until(
    EC.visibility_of_element_located((By.XPATH, iconchart))
).click()


# -------------------- PRICE VALIDATION --------------------

# Get single product price from UI
productP = wait.until(
    EC.visibility_of_element_located((By.XPATH, itemprice))
).text

print("UI Total Text:", productP)

# Convert price string to float
ui_total = float(productP.replace("$", ""))
print("UI Total:", ui_total)

# Calculate expected total (hard-coded quantity = 21)
AddValue = round(ui_total * 21, 2)
print("TOTAL PRODUCT * 21:", AddValue)


# -------------------- CART TOTAL --------------------

# Get total price from cart
SumP = wait.until(
    EC.visibility_of_element_located((By.XPATH, SumProduct))
).text

print("SUM OF PRODUCTS:", SumP)

# Convert cart total to float
SumPTotal = float(SumP.replace("$", ""))
print("Total Sum:", SumPTotal)


# -------------------- COMPARISON --------------------

# Compare expected total with cart total
if AddValue == SumPTotal:
    print("PASSED")
else:
    print("FAILED")
