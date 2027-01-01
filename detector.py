
import re
import ipaddress
from urllib.parse import urlparse


def analyse_url(url):

    url = url.strip()
    reasons = []
    score = 0

    if not url:
        return {
            "valid": False,
            "score": 0,
            "risk": "Invalid URL",
            "reasons": ["Please enter a URL."]
        }

    if re.search(r"[\s\x00-\x1f\x7f]", url):
        return {
            "valid": False,
            "score": 0,
            "risk": "Invalid URL",
            "reasons": ["URL contains spaces or invalid characters."]
        }

    if "://" not in url:
        url = "https://" + url

    try:
        parsed = urlparse(url)
        hostname = parsed.hostname

        if parsed.scheme.lower() not in ["http", "https"]:
            raise ValueError("Unsupported URL scheme")

        if not hostname:
            raise ValueError("Missing hostname")

        _ = parsed.port

    except ValueError as error:
        return {
            "valid": False,
            "score": 0,
            "risk": "Invalid URL",
            "reasons": [str(error)]
        }

    hostname = hostname.lower().rstrip(".")

    try:
        ipaddress.ip_address(hostname)
        is_ip = True

    except ValueError:
        is_ip = False

        if len(hostname) > 253:
            return {
                "valid": False,
                "score": 0,
                "risk": "Invalid URL",
                "reasons": ["Hostname is too long."]
            }

        labels = hostname.split(".")

        valid_hostname = all(
            len(label) <= 63
            and re.fullmatch(
                r"[a-z0-9](?:[a-z0-9-]*[a-z0-9])?",
                label
            )
            for label in labels
        )

        if not valid_hostname:
            return {
                "valid": False,
                "score": 0,
                "risk": "Invalid URL",
                "reasons": ["Invalid hostname format."]
            }

    # 1. HTTPS check
    if parsed.scheme.lower() != "https":
        score += 15
        reasons.append("Website does not use HTTPS.")

    # 2. URL length check
    if len(url) > 75:
        score += 15
        reasons.append("Unusually long URL.")

    # 3. Suspicious keywords
    suspicious_words = [
        "login",
        "verify",
        "secure",
        "account",
        "update",
        "banking",
        "password",
        "confirm"
    ]

    found_words = [
        word for word in suspicious_words
        if word in hostname
    ]

    if found_words:
        score += min(len(found_words) * 10, 20)

        for word in found_words:
            reasons.append(
                f"Suspicious keyword found: {word}"
            )

    # 4. IP address check
    if is_ip:
        score += 30
        reasons.append(
            "Website uses an IP address as hostname."
        )

    # 5. @ symbol check
    if "@" in parsed.netloc:
        score += 25
        reasons.append(
            "URL contains an @ symbol which may hide its destination."
        )

    # 6. Multiple hyphens
    if hostname.count("-") >= 3:
        score += 15
        reasons.append(
            "Hostname contains multiple hyphens."
        )

    # 7. URL shortener check
    shorteners = [
        "bit.ly",
        "tinyurl.com",
        "t.co",
        "is.gd",
        "shorturl.at"
    ]

    if hostname in shorteners:
        score += 20
        reasons.append(
            "URL uses a known link-shortening service."
        )

    # 8. Punycode check
    if "xn--" in hostname:
        score += 25
        reasons.append(
            "Hostname contains punycode, which can be used in lookalike domains."
        )

    # 9. Subdomain check
    if not is_ip:
        labels = hostname.split(".")

        if len(labels) >= 5:
            score += 15
            reasons.append(
                "Hostname contains an unusually large number of subdomains."
            )

    # 10. Credentials in URL
    if parsed.username is not None or parsed.password is not None:
        score += 25
        reasons.append(
            "URL contains username or password information."
        )

    # Final score
    score = min(score, 100)

    if score >= 50:
        risk = "High Risk"

    elif score >= 25:
        risk = "Suspicious"

    else:
        risk = "Low Risk"

    if not reasons:
        reasons.append(
            "No suspicious indicators found by these basic rules."
        )

    return {
        "valid": True,
        "score": score,
        "risk": risk,
        "reasons": reasons
    }


# Test the detector
if __name__ == "__main__":

    test_urls = [
        "https://www.google.com",
        "http://example.com",
        "http://secure-bank-login-example.com",
        "http://192.168.1.1/login",
        "https://bit.ly/example",
        "https://xn--example-9d0b.com",
        "https://example.com@evil.com",
        "not a valid url"
    ]

    for website in test_urls:

        result = analyse_url(website)

        print("\nWebsite:", website)
        print("Valid:", result["valid"])
        print("Risk:", result["risk"])
        print("Score:", result["score"])

        for reason in result["reasons"]:
            print("-", reason)
