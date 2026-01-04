
from netmiko import ConnectHandler

def acces_netmiko():
    # Paramètres de connexion [cite: 21, 22, 23, 24]
    device = {
        'device_type': 'cisco_ios',
        'host': 'sandbox-iosxr-1.cisco.com',
        'username': 'admin',
        'password': 'C1sco12345',
        'port': 22,
    }

    with ConnectHandler(**device) as net_connect:
        # Affiche la date [cite: 13]
        clock = net_connect.send_command("show clock")
        print(clock)

        # Affiche les interfaces dans un fichier [cite: 14]
        interfaces = net_connect.send_command("show ip interface brief")
        with open("interfaces.txt", "w") as f:
            f.write(interfaces)

print("Hello, Git!")
acces_netmiko()
def dire_salut(): 
dire_salut()
