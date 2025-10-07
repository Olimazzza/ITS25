from hashlib import sha1
import requests
import time
from concurrent.futures import ThreadPoolExecutor


def check_password(password):
    sha = sha1(password.encode('utf-8')).hexdigest()
    prefix = sha[:5]
    suffix = sha[5:]

    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        hashes = response.text.split()
        breached = any(suffix.upper() in h for h in hashes)

        if breached:
            print(f"Password {password} has been PWNED!")
        else:
            print(f"Password {password} has been NOT PWNED!")
    except requests.exceptions.RequestException as e:
        print(f"Network error while checking password {password}: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def get_list():
    start_time = time.time()

    try:
        with open("password-list.txt", encoding='utf-8') as f:
            passwords = [line.strip() for line in f]
    except FileNotFoundError:
        print("Error: The file 'password-list.txt' was not found.")
        return
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")
        return

    with ThreadPoolExecutor(max_workers=50) as executor:
        executor.map(check_password, passwords)

    end_time = time.time()
    print(f"Total runtime: {end_time - start_time:.2f} seconds")


def main():
    get_list()


if __name__ == "__main__":
    main()
