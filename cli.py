import requests

while True:
    choice = input("\n1 List | 2 Add | 3 Delete | 4 IP lookup | q Quit > ")
    if choice == "1":
        r = requests.get("http://127.0.0.1:8000/servers")
        if r.status_code != 200:
            print("Error", r.status_code)
        else:
            for s in r.json():
                print(s["id"], s["name"], s["ip"], s["role"])
    elif choice == "2":
        r = requests.post("http://127.0.0.1:8000/servers",
                          json={"name": input("Name: "), "ip": input("IP: "),
                                "role": input("Role: ") or "general"})
        if r.status_code != 201:
            print("Error", r.status_code)
        else:
            s = r.json()
            print("Created:", s["id"], s["name"], s["ip"], s["role"])
    elif choice == "3":
        r = requests.delete("http://127.0.0.1:8000/servers/" + input("ID: "))
        if r.status_code != 204:
            print("Error", r.status_code)
        else:
            print("Deleted")
    elif choice == "4":
        info = requests.get("https://ipwho.is/" + input("IP: "), timeout=5).json()
        if info.get("success"):
            print(info["country"], info["city"], info["connection"]["isp"])
        else:
            print("Lookup failed")
    elif choice == "q":
        break
    else:
        print("Unknown option")