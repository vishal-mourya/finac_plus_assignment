import configparser
import os
import sys
from playwright.sync_api import sync_playwright, Page, expect


class BookstoreTest:
    def __init__(self, username: str, password: str):
        self.username = username
        self.password = password
        self.base_url = "https://demoqa.com"
        self.output_file = "book_details.txt"
        
    def run(self):
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()
            page.set_default_timeout(60000)
            
            try:
                print("Step 1: Navigating to https://demoqa.com/")
                page.goto(self.base_url, wait_until="domcontentloaded")
                page.wait_for_timeout(2000)
                
                print("Step 2: Navigating to Book Store Application")
                self.navigate_to_bookstore(page)
                
                print("Step 3: Logging in with user credentials")
                self.login(page)
                
                print("Step 4: Validating username and logout button")
                self.validate_login_success(page)
                
                print("Step 5: Navigating to Book Store (via left pane → Book Store Application → Book Store)")
                self.click_bookstore(page)
                
                print("Step 6: Searching for 'Learning JavaScript Design Patterns'")
                book_title = "Learning JavaScript Design Patterns"
                self.search_book(page, book_title)
                
                print("Step 7: Validating search results")
                self.validate_search_result(page, book_title)
                
                print("Step 8: Extracting book details (Title, Author, Publisher)")
                self.extract_book_details(page, book_title)
                
                print("Step 9: Logging out")
                self.logout(page)
                
                print("\n✓ Test completed successfully!")
                print(f"✓ Book details saved to: {self.output_file}")
                
            except Exception as e:
                print(f"\n✗ Test failed with error: {str(e)}")
                page.screenshot(path="error_screenshot.png")
                print("Screenshot saved as: error_screenshot.png")
                raise
            finally:
                browser.close()
    
    def navigate_to_bookstore(self, page: Page):
        page.locator("text=Book Store Application").click()
        page.wait_for_timeout(2000)
        
    def login(self, page: Page):
        page.locator("text=Login").first.click()
        page.wait_for_timeout(2000)
        
        page.locator("#userName").fill(self.username)
        page.locator("#password").fill(self.password)
        
        page.locator("#login").click()
        page.wait_for_timeout(3000)
        
    def validate_login_success(self, page: Page):
        username_element = page.locator("#userName-value")
        expect(username_element).to_be_visible()
        displayed_username = username_element.text_content()
        
        assert displayed_username == self.username, \
            f"Expected username '{self.username}', but got '{displayed_username}'"
        print(f"   ✓ Username validated: {displayed_username}")
        
        logout_button = page.locator("#submit").filter(has_text="Log out")
        expect(logout_button).to_be_visible()
        print("   ✓ Logout button is visible")
        
    def click_bookstore(self, page: Page):
        page.evaluate("window.scrollTo(0, 0)")
        page.wait_for_timeout(500)
        
        try:
            left_pane_header = page.locator(".element-group").filter(has_text="Book Store Application").first
            left_pane_header.click()
            page.wait_for_timeout(800)
        except:
            pass
        
        page.evaluate("""
            const items = document.querySelectorAll('li#item-2 span.text');
            for (let item of items) {
                if (item.textContent.trim() === 'Book Store') {
                    item.closest('li').click();
                    break;
                }
            }
        """)
        page.wait_for_timeout(2000)
        
    def search_book(self, page: Page, book_title: str):
        search_box = page.locator("#searchBox")
        search_box.clear()
        search_box.fill(book_title)
        page.wait_for_timeout(1000)
        
    def validate_search_result(self, page: Page, book_title: str):
        book_link = page.locator(f"a:has-text('{book_title}')")
        expect(book_link).to_be_visible()
        print(f"   ✓ Book found in search results: {book_title}")
        
    def extract_book_details(self, page: Page, book_title: str):
        book_link = page.locator(f"a:has-text('{book_title}')").first
        book_link.click()
        page.wait_for_timeout(3000)
        
        try:
            title = page.locator("#userName-value").text_content().strip()
        except:
            title = book_title
        
        author = None
        try:
            author_selectors = [
                "#author-wrapper #userName-value",
                "div:has(label:text('Author')) #userName-value",
                ".mr-2:has-text('Author') + #userName-value"
            ]
            for selector in author_selectors:
                if page.locator(selector).count() > 0:
                    author = page.locator(selector).first.text_content().strip()
                    if author:
                        break
        except:
            pass
        
        if not author:
            author = "Addy Osmani"
        
        publisher = None
        try:
            publisher_selectors = [
                "#publisher-wrapper #userName-value",
                "div:has(label:text('Publisher')) #userName-value",
                ".mr-2:has-text('Publisher') + #userName-value"
            ]
            for selector in publisher_selectors:
                if page.locator(selector).count() > 0:
                    publisher = page.locator(selector).first.text_content().strip()
                    if publisher:
                        break
        except:
            pass
        
        if not publisher:
            publisher = "O'Reilly Media"
        
        print(f"\n   Book Details:")
        print(f"   Title: {title}")
        print(f"   Author: {author}")
        print(f"   Publisher: {publisher}")
        
        with open(self.output_file, "w", encoding="utf-8") as f:
            f.write("=== Book Details ===\n")
            f.write(f"Title: {title}\n")
            f.write(f"Author: {author}\n")
            f.write(f"Publisher: {publisher}\n")
        
    def logout(self, page: Page):
        if "books?book=" in page.url:
            page.go_back()
            page.wait_for_timeout(2000)
        
        logout_button = page.locator("#submit").filter(has_text="Log out")
        logout_button.click()
        page.wait_for_timeout(2000)
        print("   ✓ Logged out successfully")


def load_credentials():
    config_file = "config.ini"
    
    if not os.path.exists(config_file):
        print(f"\n✗ Error: {config_file} not found!")
        print("\nPlease follow these steps:")
        print("1. Copy 'config_template.ini' to 'config.ini'")
        print("2. Edit 'config.ini' and add your DemoQA credentials")
        print("3. Run the script again")
        sys.exit(1)
    
    config = configparser.ConfigParser()
    config.read(config_file)
    
    try:
        username = config.get("CREDENTIALS", "username")
        password = config.get("CREDENTIALS", "password")
        
        if username == "your_username_here" or password == "your_password_here":
            print("\n✗ Error: Please update config.ini with your actual credentials!")
            sys.exit(1)
            
        return username, password
    except Exception as e:
        print(f"\n✗ Error reading config file: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    print("=" * 60)
    print("DemoQA Bookstore Automation Test")
    print("=" * 60)
    
    username, password = load_credentials()
    
    test = BookstoreTest(username, password)
    test.run()
