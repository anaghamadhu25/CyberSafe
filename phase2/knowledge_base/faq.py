
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


FAQS = [

    # ==========================================
    # PASSWORD SECURITY
    # ==========================================

    {
        "keywords": [
            "good password", "strong password", "password creation",
            "what makes a password strong", "what is a good password"
        ],
        "answer": (
            "A strong password should be long, unique and difficult to guess. "
            "Use a password manager to generate and store unique passwords. "
            "Avoid names, birthdays, common phrases and reused passwords. "
            "Enable multi-factor authentication wherever possible."
        )
    },
    {
        "keywords": [
            "secure password", "protect password", "password safety",
            "how to secure passwords", "how can password be secured"
        ],
        "answer": (
            "To secure your passwords, use a different password for every "
            "account, choose long passwords, enable MFA and use a password "
            "manager. Never share passwords or enter them through suspicious links."
        )
    },
    {
        "keywords": [
            "password reuse", "reuse passwords", "same password",
            "why not reuse passwords"
        ],
        "answer": (
            "Reusing passwords is risky because a breach of one account may "
            "allow attackers to access other accounts. Use a unique password "
            "for every service and store them in a password manager."
        )
    },

    # ==========================================
    # PHISHING
    # ==========================================

    {
        "keywords": [
            "what is phishing", "define phishing", "phishing meaning",
            "explain phishing"
        ],
        "answer": (
            "Phishing is a cyberattack where criminals impersonate trusted "
            "people or organisations to trick users into revealing sensitive "
            "information or clicking malicious links."
        )
    },
    {
        "keywords": [
            "identify phishing", "spot phishing", "phishing signs",
            "detect phishing", "how do i detect phishing",
            "how to detect phishing", "how to identify phishing",
            "how do i identify phishing", "how to recognise phishing",
            "how to recognize phishing", "phishing email detection",
            "fake email", "fraudulent email",
            "identify fake email", "recognise fake email",
            "recognize fake email",
            "how to check if an email is fake",
            "email authenticity"
        ],
        "answer": (
            "Look for unexpected messages, urgent demands, mismatched sender "
            "addresses, suspicious links, unexpected attachments and requests "
            "for passwords or OTPs. Verify through official channels. "
            "Do not click suspicious links."
        )
    },
    {
        "keywords": [
            "clicked phishing link", "clicked suspicious link",
            "what if i click a phishing link",
            "what happens if i click a suspicious link"
        ],
        "answer": (
            "Close the page and do not enter any information. If you entered "
            "credentials, change them immediately using the official website "
            "from a trusted device. Revoke active sessions, enable MFA and "
            "contact the service if financial information was exposed."
        )
    },

    # ==========================================
    # MALWARE
    # ==========================================

    {
        "keywords": [
            "what is malware", "define malware", "malware meaning",
            "explain malware"
        ],
        "answer": (
            "Malware is malicious software designed to damage devices, steal "
            "information, disrupt operations or gain unauthorised access. "
            "Examples include viruses, worms, trojans, spyware and ransomware."
        )
    },
    {
        "keywords": [
            "virus on computer", "malware infection",
            "device infected", "signs of malware",
            "how to know if computer has virus"
        ],
        "answer": (
            "Possible malware signs include unusual pop-ups, unexpected "
            "programs, unexplained slowdowns and unusual network activity. "
            "These symptoms can have other causes. Run a scan using reputable "
            "security software and seek technical help if necessary."
        )
    },

    # ==========================================
    # RANSOMWARE
    # ==========================================

    {
        "keywords": [
            "what is ransomware", "define ransomware",
            "ransomware meaning", "explain ransomware"
        ],
        "answer": (
            "Ransomware is a type of malware that encrypts files or locks "
            "systems and demands payment for restoring access."
        )
    },
    {
        "keywords": [
            "how does ransomware work", "how ransomware works",
            "ransomware attack process",
            "how ransomware infects computers"
        ],
        "answer": (
            "Ransomware commonly enters through malicious email attachments, "
            "unsafe downloads or vulnerable software. It executes on the "
            "device, may encrypt files and displays a ransom demand."
        )
    },
    {
        "keywords": [
            "how to prevent ransomware", "ransomware prevention",
            "ransomware protection", "avoid ransomware"
        ],
        "answer": (
            "Prevent ransomware by keeping software updated, avoiding "
            "suspicious attachments and downloads, using reputable security "
            "software and maintaining regular offline backups."
        )
    },
    {
        "keywords": [
            "what to do after ransomware attack",
            "computer infected with ransomware",
            "ransomware incident response",
            "ransomware attack happened",
            "my files are encrypted what should i do"
        ],
        "answer": (
            "Disconnect the affected device from networks to help limit "
            "spread. Do not delete evidence or rush to pay. Contact your "
            "IT or security team and seek professional incident response."
        )
    },
    {
        "keywords": [
            "recover files after ransomware",
            "restore ransomware encrypted files",
            "ransomware data recovery",
            "recover encrypted files"
        ],
        "answer": (
            "Recovery may be possible using clean backups or a reputable "
            "decryption tool if one exists for the ransomware variant. "
            "Remove the infection and verify the system is clean before "
            "restoring backups."
        )
    },

    # ==========================================
    # SOCIAL MEDIA AND ACCOUNT SECURITY
    # ==========================================

    {
        "keywords": [
            "protect instagram", "secure social media",
            "social media security", "protect social media account",
            "secure instagram account"
        ],
        "answer": (
            "Use a unique password, enable MFA, review active sessions, "
            "check connected applications, keep recovery details updated "
            "and avoid suspicious messages and links."
        )
    },
    {
        "keywords": [
            "account hacked", "hacked account",
            "compromised account", "what to do if account is hacked",
            "someone hacked my account"
        ],
        "answer": (
            "Use the official service to recover your account, change the "
            "password from a trusted device, revoke unfamiliar sessions, "
            "enable MFA and check recovery information. Secure any other "
            "accounts that reused the same password."
        )
    },

    # ==========================================
    # TWO-FACTOR AUTHENTICATION
    # ==========================================

    {
        "keywords": [
            "enable 2fa", "what is 2fa",
            "two factor authentication", "two-factor authentication",
            "what is multi factor authentication", "what is mfa",
            "how does 2fa work"
        ],
        "answer": (
            "Two-factor authentication adds another verification step "
            "besides your password. Prefer passkeys or security keys where "
            "available, followed by authenticator apps. Avoid sharing OTPs."
        )
    },

    # ==========================================
    # WEBSITE AND URL SAFETY
    # ==========================================

    {
        "keywords": [
            "safe browsing", "browse safely",
            "internet safety", "how to browse safely"
        ],
        "answer": (
            "Keep your browser updated, use HTTPS websites, avoid unknown "
            "downloads, check website addresses carefully and never enter "
            "sensitive information on suspicious websites."
        )
    },
    {
        "keywords": [
            "fake website", "website safety", "check website",
            "how to identify fake website", "identify fake website",
            "is this website safe"
        ],
        "answer": (
            "Check the domain spelling, HTTPS connection, website identity "
            "and contact details. Be cautious of unexpected redirects, "
            "unusual payment requests and shortened links. HTTPS alone "
            "does not prove that a website is trustworthy."
        )
    },
    {
        "keywords": [
            "shortened url", "shortened link",
            "suspicious url", "suspicious link",
            "how to check a link", "check url safety"
        ],
        "answer": (
            "Shortened links hide their final destination. Avoid opening "
            "unexpected links. Check the destination using a reputable "
            "URL-expansion or security-checking service. Never enter "
            "credentials on an unverified website."
        )
    },

    # ==========================================
    # PRIVACY
    # ==========================================

    {
        "keywords": [
            "protect personal information", "data privacy",
            "personal data", "how to protect personal data",
            "online privacy"
        ],
        "answer": (
            "Share only necessary information, review app permissions, "
            "use privacy settings, avoid public sharing of sensitive details "
            "and check whether applications genuinely need access to your data."
        )
    },
    {
        "keywords": [
            "app permissions", "application permissions",
            "excessive permissions", "privacy permissions"
        ],
        "answer": (
            "Review the permissions requested by each application. "
            "An app should only receive access necessary for its function. "
            "Revoke unnecessary access through your device settings."
        )
    },

    # ==========================================
    # SCAMS AND SOCIAL ENGINEERING
    # ==========================================

    {
        "keywords": [
            "online scam", "avoid scams", "internet fraud",
            "how to identify online scam", "signs of online scam"
        ],
        "answer": (
            "Be cautious of unrealistic rewards, urgent payment demands, "
            "gift-card requests and unsolicited investment offers. Verify "
            "claims independently and never share OTPs or banking credentials."
        )
    },
    {
        "keywords": [
            "what is social engineering", "social engineering",
            "social engineering attack"
        ],
        "answer": (
            "Social engineering is the manipulation of people into revealing "
            "confidential information or performing actions that compromise "
            "security. Attackers may use impersonation, urgency, fear or "
            "false rewards to influence victims."
        )
    },

    # ==========================================
    # WIFI AND NETWORK SECURITY
    # ==========================================

    {
        "keywords": [
            "public wifi", "public network",
            "wifi security", "how to use public wifi safely",
            "airport wifi",
            "airport wireless internet",
            "public wireless network",
            "using wifi in public places",
            "is public wifi safe",
            "hotel wifi security",
            "coffee shop wifi",

            # Additional airport Wi-Fi question variations
            "is airport wifi safe",
            "is airport wi fi safe",
            "airport wi fi safety",
            "airport wifi safety",
            "is airport wifi secure",
            "is airport wi fi secure",
            "airport public wifi",
            "airport public wifi safety",
            "airport public wifi security",
            "risks of airport wifi",
            "airport wifi risks",
            "can i use airport wifi safely",
            "can i safely use airport wifi",
            "should i use airport wifi",
            "is it safe to connect to airport wifi",
            "is airport wireless network safe",
            "airport internet security",
            "airport wifi cyber security"
        ],
        "answer": (
            "Avoid sensitive transactions on untrusted public Wi-Fi. "
            "Verify the network name, keep sharing disabled, use HTTPS "
            "and keep your device and applications updated."
        )
    },

    # ==========================================
    # OTP SECURITY
    # ==========================================

    {
        "keywords": [
            "otp safety", "protect otp", "share otp",
            "should i share otp", "otp security"
        ],
        "answer": (
            "Never share an OTP with callers, messages or people claiming "
            "to be support staff. Enter it only in the official service "
            "where you initiated the transaction or login."
        )
    },

    # ==========================================
    # BACKUPS
    # ==========================================

    {
        "keywords": [
            "backup data", "protect files",
            "data backup", "why backup data",
            "how to protect files from ransomware"
        ],
        "answer": (
            "Keep regular backups of important files. Maintain at least one "
            "backup that is disconnected from your computer or otherwise "
            "protected from ransomware. Test that your backups can be restored."
        )
    },
]


# ==========================================
# TF-IDF FAQ MATCHING
# ==========================================

FAQ_CORPUS = [
    " ".join(item["keywords"])
    for item in FAQS
]

vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    stop_words="english"
)

FAQ_VECTORS = vectorizer.fit_transform(FAQ_CORPUS)

SIMILARITY_THRESHOLD = 0.2


def get_faq_response(user_input):

    text = " ".join(user_input.lower().strip().split())

    if not text:
        return None

    query_vector = vectorizer.transform([text])

    similarities = cosine_similarity(
        query_vector,
        FAQ_VECTORS
    ).flatten()

    best_match_index = similarities.argmax()
    best_score = similarities[best_match_index]

    print(f"[FAQ Match Score: {best_score:.3f}]")

    if best_score < SIMILARITY_THRESHOLD:
        return None

    return FAQS[best_match_index]["answer"]
