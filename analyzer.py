def analyze_requirement(text: str) -> dict:
    text = text.lower()

    analysis = {
        "features": [],
        "details": {}
    }

    # Feature sözlüğü
    feature_rules = {
        "User Registration": ["kayıt", "üye ol", "register", "sign up"],
        "User Login": ["giriş", "login", "sign in"],
        "Report Export": ["rapor", "export", "indir"]
    }

    # Feature detection
    for feature, keywords in feature_rules.items():
        if any(keyword in text for keyword in keywords):
            analysis["features"].append(feature)

    # Detail extraction
    if "email" in text:
        analysis["details"]["requires_email"] = True

    if "şifre" in text:
        analysis["details"]["requires_password"] = True

    return analysis