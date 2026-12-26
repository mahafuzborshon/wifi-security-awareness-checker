from datetime import datetime

def generate_report(evaluation):
  weak_flag = "YES (Weak/Outdated)" if evaluation["outdated"] else "NO (Modern/Secure)"
  timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

  report_text = f"""

=============================================
           WI-FI SECURITY REPORT
=============================================

Date & Time       : {timestamp}
Protocol Tested   : {evaluation['protocol']}
Security Status   : {evaluation['status']}
Weak/Outdated     : {weak_flag}
Key Issue         : {evaluation['issue']}
Recommendation    : {evaluation['recommendation']}
=============================================
"""
  print(report_text)
  filename = "wifi-security-report.txt"
  with open(filename, "w", encoding="uft-8") as file:
    file.write(report_text.strip())
  print(f"Report Saved to '{filename}'")
