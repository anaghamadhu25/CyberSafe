class Rule:
    def __init__(self, rule_id, head, body, explanation):
        self.rule_id = rule_id
        self.head = head
        self.body = body
        self.explanation = explanation

    def __repr__(self):
        return f"Rule({self.rule_id}: {self.head})"

RULES = []

def add_rule(rule):
    if not isinstance(rule, Rule):
        raise TypeError("Only Rule objects can be added.")
    for existing_rule in RULES:
        if existing_rule.rule_id == rule.rule_id:
            raise ValueError(f"Duplicate rule ID: {rule.rule_id}")
    RULES.append(rule)

def get_all_rules():
    return RULES

def get_rules_for_predicate(predicate_name):
    return [
        rule for rule in RULES
        if rule.head[0] == predicate_name
    ]

def display_rules():
    if not RULES:
        print("No rules have been added yet.")
        return
    for rule in RULES:
        print(f"\nRule ID: {rule.rule_id}")
        print(f"Conclusion: {rule.head}")
        print(f"Conditions: {rule.body}")
        print(f"Explanation: {rule.explanation}")

add_rule(Rule(
    rule_id="R1",
    head=("potentially_phishing", "?email"),
    body=[
        ("unknown_sender", "?email"),
        ("contains_suspicious_link", "?email"),
        ("requests_password", "?email"),
    ],
    explanation="Multiple phishing indicators are present in the email. Treat it cautiously and verify it before interacting with it."
))

add_rule(Rule(
    rule_id="R2",
    head=("suspicious_impersonation", "?email"),
    body=[
        ("creates_urgency", "?email"),
        ("impersonates_organization", "?email"),
        ("sender_domain_mismatch", "?email"),
    ],
    explanation="Urgency, a claimed organization and a mismatched sender domain suggest impersonation. A mismatch can also occur with legitimate third-party email services, so this is a warning, not proof."
))

add_rule(Rule(
    rule_id="R3",
    head=("potentially_malicious_attachment", "?email"),
    body=[
        ("has_unexpected_attachment", "?email"),
        ("unknown_sender", "?email"),
        ("attachment_type_executable_or_macro", "?email"),
    ],
    explanation="Unexpected executable or macro-enabled attachments from unknown senders can be used to deliver malware. This combination is a warning sign, not proof that the attachment is malicious."
))

add_rule(Rule(
    rule_id="R4",
    head=("potentially_vishing_or_smishing", "?message"),
    body=[
        ("received_sms_or_call", "?message"),
        ("requests_otp_or_bank_details", "?message"),
        ("unverified_contact", "?message"),
    ],
    explanation="An unverified caller or sender requesting an OTP, PIN or full banking credentials is a strong fraud warning. Do not share these secrets. Verify the request through the organization's official contact channel."
))

add_rule(Rule(
    rule_id="R5",
    head=("weak_password", "?password"),
    body=[
        ("password_length_less_than", "?password", 15),
        ("used_as_single_factor", "?password"),
    ],
    explanation="For a password used as a single authentication factor, a length below 15 characters is below the minimum specified by NIST SP 800-63B-4. Password length matters; do not require a forced mix of character types."
))

add_rule(Rule(
    rule_id="R6",
    head=("password_reuse_risk", "?user"),
    body=[
        ("reuses_password_across_accounts", "?user", "?password"),
    ],
    explanation="If one account using a reused password is compromised, other accounts using the same password may also be exposed. Credential stuffing specifically means trying stolen username-password pairs on other services."
))

add_rule(Rule(
    rule_id="R7A",
    head=("guessable_password", "?password"),
    body=[
        ("password_contains_personal_info", "?password"),
    ],
    explanation="Names, birthdays and other information connected to a person may be guessed by someone who knows or researches that person. Such information should not be used as a password."
))

add_rule(Rule(
    rule_id="R7B",
    head=("guessable_password", "?password"),
    body=[
        ("password_in_common_list", "?password"),
    ],
    explanation="Commonly used or previously compromised passwords are more likely to be tried by attackers and should not be used."
))

add_rule(Rule(
    rule_id="R8",
    head=("should_enable_2fa", "?account"),
    body=[
        ("account_holds_sensitive_data", "?account"),
        ("two_factor_disabled", "?account"),
    ],
    explanation="MFA adds another layer of protection if a password is stolen or guessed. It is especially important for accounts containing sensitive information."
))

add_rule(Rule(
    rule_id="R9",
    head=("recommend_non_sms_2fa", "?account"),
    body=[
        ("uses_sms_2fa", "?account"),
        ("supports_authenticator_app", "?account"),
    ],
    explanation="SMS-based codes can be exposed through attacks such as SIM swapping. Where supported, an authenticator app is an alternative to SMS. For stronger phishing resistance, prefer FIDO-based passkeys or security keys when the service supports them. Authenticator apps should not be described as fully phishing-resistant."
))

add_rule(Rule(
    rule_id="R10A",
    head=("potentially_malware", "?software"),
    body=[
        ("software_from_untrusted_source", "?software"),
        ("antivirus_warning_triggered", "?software"),
    ],
    explanation="Software obtained from an untrusted source that also triggers a security warning may contain malware. The warning should be investigated; it is not a definitive diagnosis by itself."
))

add_rule(Rule(
    rule_id="R10B",
    head=("potentially_malware", "?software"),
    body=[
        ("pirated_software", "?software"),
        ("antivirus_warning_triggered", "?software"),
    ],
    explanation="Cracked or pirated software may be modified to include malware. An antivirus warning provides an additional reason to avoid running it."
))

add_rule(Rule(
    rule_id="R11",
    head=("possible_malware_infection", "?device"),
    body=[
        ("device_slow_or_unusual_pop_ups", "?device"),
        ("unknown_programs_installed", "?device"),
        ("unexpected_network_activity", "?device"),
    ],
    explanation="These symptoms together may indicate malware, although each can have other causes. Recommend investigation rather than claiming infection is confirmed."
))

add_rule(Rule(
    rule_id="R12",
    head=("insecure_connection_for_sensitive_data", "?site"),
    body=[
        ("website_uses_http_only", "?site"),
        ("requests_login_or_payment", "?site"),
    ],
    explanation="HTTP does not encrypt the connection. Credentials or payment information sent over an HTTP-only connection could be exposed in transit. This does not prove that the website itself is malicious."
))

add_rule(Rule(
    rule_id="R13A",
    head=("needs_url_verification", "?url"),
    body=[
        ("url_has_misspelled_domain", "?url"),
    ],
    explanation="A misspelled domain may be an attempt at typosquatting, where a lookalike address is used to mislead visitors. Verify the destination."
))

add_rule(Rule(
    rule_id="R13B",
    head=("needs_url_verification", "?url"),
    body=[
        ("url_uses_shortener", "?url"),
    ],
    explanation="A shortened URL hides its final destination. URL shortening alone does not prove malicious intent, but the destination should be checked before opening it."
))

add_rule(Rule(
    rule_id="R13C",
    head=("needs_url_verification", "?url"),
    body=[
        ("url_has_unusual_tld", "?url"),
    ],
    explanation="Some malicious sites use unfamiliar or unusual top-level domains, but an unusual top-level domain alone is not proof of malicious intent. Verify the full domain and the organization it claims to represent."
))

add_rule(Rule(
    rule_id="R14",
    head=("possible_account_compromise", "?account"),
    body=[
        ("login_from_unknown_device_or_location", "?account"),
        ("user_did_not_initiate", "?account"),
    ],
    explanation="A login from an unfamiliar device or location that the user did not initiate may indicate that someone else accessed the account. It can also result from legitimate travel, a new device or location-detection errors, so check the activity."
))

add_rule(Rule(
    rule_id="R15",
    head=("privacy_risk", "?app"),
    body=[
        ("app_requests_excessive_permissions", "?app"),
        ("permissions_unrelated_to_function", "?app"),
    ],
    explanation="An app requesting permissions unnecessary for its stated function may expose more personal data than needed. Review why each permission is requested before granting it."
))

add_rule(Rule(
    rule_id="R16",
    head=("likely_online_scam", "?offer"),
    body=[
        ("promises_unrealistic_rewards", "?offer"),
        ("requests_upfront_payment_or_gift_cards", "?offer"),
        ("creates_pressure_to_act", "?offer"),
    ],
    explanation="An offer promising unrealistic rewards, demanding upfront payment or gift cards, and pressuring the recipient to act quickly has several common scam indicators. Verify it independently before sending money or personal information."
))