from playwright.sync_api import sync_playwright


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
   
    context = browser.new_context()
    page = context.new_page()
    page.goto('https://testapp.idejongkok.com/')

    page.locator('//*[@id="email"]').fill('santianaputri71@gmail.com')
    page.locator('//*[@id="password"]').fill('Semongko123')

    # click sign in
    page.locator('//*[@id="root"]/div/div/div[1]/form/button').click()
    
    # Ambil dan print teks welcome
    welcome_text = page.locator('//*[@id="root"]/div/header/div/div/div[2]/span').text_content()
    print("Profile:", welcome_text)
    
    page.wait_for_load_state("networkidle")
    page.close()
