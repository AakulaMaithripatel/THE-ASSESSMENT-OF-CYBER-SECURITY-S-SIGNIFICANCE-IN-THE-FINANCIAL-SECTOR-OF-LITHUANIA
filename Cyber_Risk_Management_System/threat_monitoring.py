"""
Starter utility for classifying manually entered security events.
This is a demonstration rule-based classifier, not a live network monitor.
"""

KEYWORDS = {
    "High": ["ransomware", "data breach", "privilege escalation", "malware"],
    "Medium": ["multiple failed logins", "suspicious login", "port scan"],
}


def classify_event(description):
    text = description.lower()

    for keyword in KEYWORDS["High"]:
        if keyword in text:
            return "High"

    for keyword in KEYWORDS["Medium"]:
        if keyword in text:
            return "Medium"

    return "Low"


if __name__ == "__main__":
    sample = "Multiple failed logins detected for an account"
    print("Severity:", classify_event(sample))
