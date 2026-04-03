from datetime import datetime
import requests

BASE_URL = "https://dummyjson.com/products"



class FileIOAPIsExceptionHandling():

    def task1(self):
        # Task 1 — File Read & Write Basics

        file_name = "python_notes.txt"

        # ---------- Part A: Write ----------
        try:
            with open(file_name, "w", encoding="utf-8") as file:
                file.write("Topic 1: Variables store data. Python is dynamically typed.\n")
                file.write("Topic 2: Lists are ordered and mutable.\n")
                file.write("Topic 3: Dictionaries store key-value pairs.\n")
                file.write("Topic 4: Loops automate repetitive tasks.\n")
                file.write("Topic 5: Exception handling prevents crashes.\n")
            print("File written successfully.")

        except Exception as e:
            print(f"Error while writing file: {e}")


        # ---------- Part A: Append ----------
        try:
            with open(file_name, "a", encoding="utf-8") as file:
                file.write("Topic 6: Functions promote code reuse.\n")
                file.write("Topic 7: Modules help organize code.\n")
            print("Lines appended.")

        except Exception as e:
            print(f"Error while appending file: {e}")


        # ---------- Part B: Read ----------
        try:
            with open(file_name, "r", encoding="utf-8") as file:
                lines = file.readlines()

            print("\n--- File Contents ---")
            for index, line in enumerate(lines, start=1):
                print(f"{index}. {line.strip()}")

            print(f"\nTotal number of lines: {len(lines)}")

            # Keyword search (case-insensitive)
            keyword = input("\nEnter a keyword to search: ").lower()
            matches = [line.strip() for line in lines if keyword in line.lower()]

            if matches:
                print("\nMatched Lines:")
                for match in matches:
                    print(match)
            else:
                print("No lines contain the given keyword.")

        except FileNotFoundError:
            print("The file does not exist.")
        except Exception as e:
            print(f"Error while reading file: {e}")

    def fetch_products(self,limit):
        """Fetch a limited number of products from DummyJSON."""
        try:
            response = requests.get(BASE_URL, params={"limit": limit}, timeout=10)
            return response.json().get("products", [])
        except requests.RequestException as e:
            print(f"Error fetching products: {e}")
            return []


    def print_products_table(self,products):
        """Print products in a formatted table."""
        print("\nID  | Title                          | Category       | Price     | Rating")
        print("----|--------------------------------|----------------|-----------|--------")

        for p in products:
            print(
                f"{p['id']:<4}| "
                f"{p['title'][:30]:<30} | "
                f"{p['category']:<14} | "
                f"${p['price']:<9.2f} | "
                f"{p['rating']:.2f}"
            )


    def filter_and_sort_products(self,products) :
        """Filter products with rating ≥ 4.5 and sort by price descending."""
        filtered = [p for p in products if p.get("rating", 0) >= 4.5]
        return sorted(filtered, key=lambda x: x.get("price", 0), reverse=True)


    def fetch_products_by_category(self,category):
        """Fetch all products for a specific category."""
        try:
            url = f"{BASE_URL}/category/{category}"
            response = requests.get(url, timeout=10)
            return response.json().get("products", [])
        except requests.RequestException as e:
            print(f"Error fetching category '{category}': {e}")
            return []


    def create_product(self):
        """Simulate product creation using POST request."""
        payload = {
            "title": "My Custom Product",
            "price": 999,
            "category": "electronics",
            "description": "A product I created via API"
        }

        try:
            response = requests.post(f"{BASE_URL}/add", json=payload, timeout=10)
            print("\nPOST Response:")
            print(response.json())
        except requests.RequestException as e:
            print(f"Error creating product: {e}")    

    def task2(self):
        t2 = FileIOAPIsExceptionHandling()
        # Step 1 — Fetch and Display Products
        products = t2.fetch_products(limit=20)
        t2.print_products_table(products)

        # Step 2 — Filter and Sort
        print("\nProducts with Rating ≥ 4.5 (Sorted by Price Desc):")
        high_rated = t2.filter_and_sort_products(products)
        t2.print_products_table(high_rated)

        # Step 3 — Search by Category
        print("\nLaptops Category Products:")
        laptops = t2.fetch_products_by_category("laptops")
        for laptop in laptops:
            print(f"- {laptop['title']} (${laptop['price']})")

        # Step 4 — POST Request (Simulated)
        t2.create_product()

    # --------------------------------------------------
    # Part A — Guarded Calculator
    # --------------------------------------------------

    def safe_divide(self, a, b):
        try:
            return a / b
        except ZeroDivisionError:
            return "Error: Cannot divide by zero"
        except TypeError:
            return "Error: Invalid input types"


    # --------------------------------------------------
    # Part B — Guarded File Reader
    # --------------------------------------------------

    def read_file_safe(self, filename):
        try:
            with open(filename, "r", encoding="utf-8") as file:
                return file.read()
        except FileNotFoundError:
            print(f"Error: File '{filename}' not found.")
        finally:
            print("File operation attempt complete.")


    # --------------------------------------------------
    # Part C — Robust API Calls
    # --------------------------------------------------

    def safe_get(self, url):
        try:
            response = requests.get(url, timeout=5)
            return response
        except requests.exceptions.ConnectionError:
            print("Connection failed. Please check your internet.")
        except requests.exceptions.Timeout:
            print("Request timed out. Try again later.")
        except Exception as e:
            print(f"Unexpected error: {e}")
        return None


    def safe_post(self, url, payload):
        try:
            response = requests.post(url, json=payload, timeout=5)
            return response
        except requests.exceptions.ConnectionError:
            print("Connection failed. Please check your internet.")
        except requests.exceptions.Timeout:
            print("Request timed out. Try again later.")
        except Exception as e:
            print(f"Unexpected error: {e}")
        return None




    def task3(self):
        t3 = FileIOAPIsExceptionHandling()
        print("Part A — Guarded Calculator Tests:")
        print(t3.safe_divide(10, 2))
        print(t3.safe_divide(10, 0))
        print(t3.safe_divide("ten", 2))

        print("\nPart B — Guarded File Reader Tests:")
        content = t3.read_file_safe("python_notes.txt")
        if content:
            print(content)

        t3.read_file_safe("ghost_file.txt")

        print("\nPart C — API Test:")
        response = t3.safe_get(f"{BASE_URL}?limit=5")
        if response and response.status_code == 200:
            print("GET request successful.")
        payload = {
            "title": "My Custom Product",
            "price": 999,
            "category": "electronics",
            "description": "A product I created via API"
        }

        post_response = t3.safe_post(f"{BASE_URL}/add", payload)
        if post_response and post_response.status_code == 201:
            print("POST request successful:")
            print(post_response.json())

        # --------------------------------------------------
        # Part D — Input Validation Loop
        # --------------------------------------------------

        print("\nPart D — Product Lookup Loop:")

        while True:
            user_input = input("Enter a product ID to look up (1–100), or 'quit' to exit: ").strip()

            if user_input.lower() == "quit":
                print("Exiting program.")
                break

            if not user_input.isdigit():
                print("Invalid input. Please enter a number between 1 and 100.")
                continue

            product_id = int(user_input)

            if not 1 <= product_id <= 100:
                print("Product ID must be between 1 and 100.")
                continue

            response = t3.safe_get(f"{BASE_URL}/{product_id}")

            if response:
                if response.status_code == 200:
                    product = response.json()
                    print(f"Product: {product['title']} | Price: ${product['price']}")

    def log_error(self, context, error_type, message, logfile):
        """Append a timestamped error message to the log file."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] ERROR in {context}: {error_type} — {message}\n"

        with open(logfile, "a", encoding="utf-8") as file:
            file.write(log_entry)

    def task4(self):
        LOG_FILE = "error_log.txt"
        t4 = FileIOAPIsExceptionHandling()
        # --------------------------------------------------
        # Trigger 1 — ConnectionError
        # --------------------------------------------------
        try:
            requests.get("https://this-host-does-not-exist-xyz.com/api", timeout=5)
        except requests.exceptions.ConnectionError as e:
            t4.log_error(context="fetch_products",error_type="ConnectionError",message=str(e), logfile=LOG_FILE)

        # --------------------------------------------------
        # Trigger 2 — HTTP 404 Error (Not an Exception)
        # --------------------------------------------------

        try:
            response = requests.get(f"{BASE_URL}/999", timeout=5)
            if response.status_code != 200:
                t4.log_error(context="lookup_product",error_type="HTTPError",message=f"{response.status_code} Not Found for product ID 999",logfile=LOG_FILE)
        except requests.exceptions.RequestException as e:
            t4.log_error(context="lookup_product",error_type=type(e).__name__,message=str(e),logfile=LOG_FILE)


        # --------------------------------------------------
        # Read and Print Log File Contents
        # --------------------------------------------------

        print("\n--- Contents of error_log.txt ---")
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            print(file.read())

    def main():
        f = FileIOAPIsExceptionHandling()
        print("\n===========Task1===================\n")
        f.task1()
        print("\n===========Task2===================\n")
        f.task2()
        print("\n===========Task3===================\n")
        f.task3()
        print("\n===========Task4===================\n")
        f.task4()



if __name__ == "__main__":
    FileIOAPIsExceptionHandling.main()