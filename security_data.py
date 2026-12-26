KNOWLEDGE_BASE = {
    "WPA3": {
        "status": "Secure",
        "outdated": False,
        "issue": "No Major Weakness. User modern SAE Encryption.",
        "recommendation": "Keep router firmware updated and use a strong passphrase."
    },
    "WPA2": {
        "status": "Weak",
        "outdated": True,
        "issue": "Older Standard; Vulnerable if WPS is enabled or weak password is in use.",
        "recommendation": "Disable WPS, ensure AES encryption and upgrade to WPA3."
    },
    "WEP": {
        "status": "Severe",
        "outdated": True,
        "issue": "Broken encrytion protocol and can be exploited in minutes.",
        "recommendation": "Immediately replace router or upgrade to WPA2/WPA3."
    },
    "OPEN": {
        "status": "Critical",
        "outdated": True,
        "issue": "No encryption or password, data can be intercepted easily.",
        "recommendation": "Use a VPN or swicth to WPA2/WPA3."
    }
}
