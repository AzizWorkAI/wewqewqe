"""
DLP PII Test Data Generator
For testing Endpoint Protector / AWS / custom DLP rules
Author: Azi
"""

# Example PII values (dummy, for test only – not real data)
test_data = {
    "Brunei_NRIC": [
        "01-123456",  # Example Brunei NRIC
        "02-987654"
    ],
    "Brunei_Passport": [
        "B1234567",
        "BR8765432"
    ],
    "Brunei_BruHIMS": [
        "BRUHIMS-00112233",
        "BRUHIMS-99887766"
    ],
    "Singapore_ID": [
        "S1234567A",
        "T7654321B"
    ],
    "Malaysia_ID": [
        "850101-14-5678",
        "920202-08-1234"
    ],
    "China_ID": [
        "11010519491231002X",
        "440524188001010014"
    ],
    "China_SSN": [
        "CN-SSN-99887766",
        "CN-SSN-12345678"
    ],
    "China_Passport": [
        "E12345678",
        "G98765432"
    ]
}

def print_test_data():
    print("=== DLP PII Test Dataset ===")
    for category, examples in test_data.items():
        print(f"\n{category}:")
        for item in examples:
            print(f"  {item}")

if __name__ == "__main__":
    print_test_data()
