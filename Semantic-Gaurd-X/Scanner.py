import re
import os
from bs4 import BeautifulSoup


class SemanticGuardX:

    def __init__(self, html_doc):
        self.soup = BeautifulSoup(html_doc, "html.parser")


    # Detect Unicode homoglyph characters
    def detect_unicode_anomaly(self):

        text = self.soup.get_text()

        unicode_chars = re.findall(r'[^\x00-\x7F]', text)

        return set(unicode_chars)


    # Detect hidden phishing text using CSS
    def detect_hidden_text(self):

        risk_keywords = ["login", "password", "bank", "verify", "pay"]

        hidden_elements = self.soup.find_all(
            style=re.compile(r"display\s*:\s*none|visibility\s*:\s*hidden", re.I)
        )

        for element in hidden_elements:

            element_text = element.get_text().lower()

            for word in risk_keywords:

                if word in element_text:
                    return True

        return False


    def scan(self):

        print("\n--- Semantic-Guard-X Scan Report ---")

        unicode_chars = self.detect_unicode_anomaly()
        hidden_attack = self.detect_hidden_text()

        if unicode_chars:
            print("Warning: Unicode characters detected ->", unicode_chars)

        if hidden_attack:
            print("Warning: Hidden phishing keywords detected in CSS")

        if unicode_chars or hidden_attack:
            return "Final Result: HIGH RISK (Possible phishing page)"
        else:
            return "Final Result: SAFE PAGE"



# -------- Main Program --------

if __name__ == "__main__":

    folder = "test_cases"

    for file in os.listdir(folder):

        if file.endswith(".html"):

            file_path = os.path.join(folder, file)

            with open(file_path, "r", encoding="utf-8") as f:
                html = f.read()

            print("\nScanning:", file)

            guard = SemanticGuardX(html)

            result = guard.scan()

            print(result)