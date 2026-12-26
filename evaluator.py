from security_data import KNOWLEDGE_BASE
def get_protocol():
  print("Supported Types: WPA3, WPA2, WEP, OPEN")
  while True:
    user_input = input("Enter Wifi Security Type: ").strip().upper()
    if user_input in KNOWLEDGE_BASE:
      return user_input
    print("Invalid Input! Choose From these Types: WPA3, WPA2, WEP, OPEN")

def evaluate_security(protocol):
  data = KNOWLEDGE_BASE[protocol]
  return {
    "protocol": protocol,
    "status": data["status"],
    "outdated": data["outdated"],
    "issue": data["issue"],
    "recommendation": data["recommendation"]
  }
  
