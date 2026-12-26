KNOWLEDGE_BASE = {
    "WPA3": {
        "status": "Secure",
        "Outdated": False,
        "Issue": "No Major Weakness. User modern SAE Encryption.",
        "Recommendation": "Keep router firmware updated and use a strong passphrase."
    },
    "WPA2": {
        "status": "Weak",
        "Outdated": True,
        "Issue": "Older Standard; Vulnerable if WPS is enabled or weak password is in use.",
        "Recommendation": "Disable WPS, ensure AES encryption and upgrade to WPA3."
    },
    "WEP": {
        "status": "Severe",
        "Weak": True,
        "Issue": "Broken encrytion protocol and can be exploited in minutes.",
        "Recommendation": "Immediately replace router or upgrade to WPA2/WPA3."
    },
    "OPEN": {
        "status": "Critical",
        "Weak": True,
        "Issue": "No encryption or password, data can be intercepted easily.",
        "Recommendation": "Use a VPN or swicth to WPA2/WPA3."
    }
}
