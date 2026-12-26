from evaluator import get_protocol, evaluate_security
from report_generator import generate_report
def main():
  print("=================================")
  print("Welcome to Wi-Fi Security Checker")
  print("=================================\n")

  protocol = get_protocol()
  result = evaluate_security(protocol)
  generate_report(result)

if __name__ == "__main__":
  main()
