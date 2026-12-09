import os
import requests

API_URL = "http://127.0.0.1:8000"
API_KEY = os.getenv("API_KEY", "")


def call_api(method: str, path: str, **kwargs):
        response = requests.request(method, API_URL + path, timeout=5,
                                headers={"X-API-Key": API_KEY}, **kwargs)
    if not response.ok:
        raise RuntimeError(f"API error {response.status_code}: {response.text}")
    return response.json() if response.content else None


def format_server(server: dict) -> str:
    return f"{server['id']:>3} | {server['name']:<15} | {server['ip']:<15} | {server['role']}"


def ask_server_data() -> dict:
    return {"name": input("Name: "), "ip": input("IP: "), "role": input("Role: ") or "general"}


def list_servers():
    for server in call_api("GET", "/servers"):
        print(format_server(server))


def add_server():
    server = call_api("POST", "/servers", json=ask_server_data())
    print("Created:", format_server(server))


def update_server():
    server_id = input("ID: ")
    server = call_api("PUT", f"/servers/{server_id}", json=ask_server_data())
    print("Updated:", format_server(server))


def delete_server():
    call_api("DELETE", f"/servers/{input('ID: ')}")
    print("Deleted")


def lookup_ip():
    info = requests.get(f"https://ipwho.is/{input('IP: ')}", timeout=5).json()
    if info.get("success"):
        print(f"{info['country']}, {info['city']} ({info['connection']['isp']})")
    else:
        print("Lookup failed:", info.get("message"))


MENU = {"1": list_servers, "2": add_server, "3": update_server,
        "4": delete_server, "5": lookup_ip}


def main():
    while True:
        choice = input("\n1 List | 2 Add | 3 Update | 4 Delete | 5 IP lookup | q Quit > ")
        if choice == "q":
            break
        try:
            MENU.get(choice, lambda: print("Unknown option"))()
        except (RuntimeError, requests.RequestException) as error:
            print(error)


if __name__ == "__main__":
    main()