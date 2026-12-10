FACTS = [

    # Scenario 1: Suspicious email
    ("unknown_sender", "email_01"),
    ("contains_suspicious_link", "email_01"),
    ("requests_password", "email_01"),

    # Scenario 2: Possible impersonation
    ("creates_urgency", "email_02"),
    ("impersonates_organization", "email_02"),
    ("sender_domain_mismatch", "email_02"),

    # Scenario 3: Unexpected attachment
    ("has_unexpected_attachment", "email_03"),
    ("unknown_sender", "email_03"),
    ("attachment_type_executable_or_macro", "email_03"),

    # Scenario 4: Suspicious SMS or call
    ("received_sms_or_call", "message_01"),
    ("requests_otp_or_bank_details", "message_01"),
    ("unverified_contact", "message_01"),

    # Scenario 5: Password length
    ("password_length_less_than", "password_demo_01", 15),
    ("used_as_single_factor", "password_demo_01"),

    # Scenario 6: Password reuse
    ("reuses_password_across_accounts", "user_demo_01", "password_demo_02"),

    # Scenario 7A: Personal information in password
    ("password_contains_personal_info", "password_demo_03"),

    # Scenario 7B: Common password
    ("password_in_common_list", "password_demo_04"),

    # Scenario 8: Sensitive account without 2FA
    ("account_holds_sensitive_data", "account_demo_01"),
    ("two_factor_disabled", "account_demo_01"),

    # Scenario 9: SMS-based 2FA
    ("uses_sms_2fa", "account_demo_02"),
    ("supports_authenticator_app", "account_demo_02"),

    # Scenario 10A: Software from untrusted source
    ("software_from_untrusted_source", "software_demo_01"),
    ("antivirus_warning_triggered", "software_demo_01"),

    # Scenario 10B: Pirated software
    ("pirated_software", "software_demo_02"),
    ("antivirus_warning_triggered", "software_demo_02"),

    # Scenario 11: Possible malware symptoms
    ("device_slow_or_unusual_pop_ups", "device_demo_01"),
    ("unknown_programs_installed", "device_demo_01"),
    ("unexpected_network_activity", "device_demo_01"),

    # Scenario 12: HTTP-only website
    ("website_uses_http_only", "site_demo_01"),
    ("requests_login_or_payment", "site_demo_01"),

    # Scenario 13A: Misspelled URL
    ("url_has_misspelled_domain", "url_demo_01"),

    # Scenario 13B: Shortened URL
    ("url_uses_shortener", "url_demo_02"),

    # Scenario 13C: Unusual top-level domain
    ("url_has_unusual_tld", "url_demo_03"),

    # Scenario 14: Unrecognized login
    ("login_from_unknown_device_or_location", "account_demo_03"),
    ("user_did_not_initiate", "account_demo_03"),

    # Scenario 15: Excessive app permissions
    ("app_requests_excessive_permissions", "app_demo_01"),
    ("permissions_unrelated_to_function", "app_demo_01"),

    # Scenario 16: Suspicious online offer
    ("promises_unrealistic_rewards", "offer_demo_01"),
    ("requests_upfront_payment_or_gift_cards", "offer_demo_01"),
    ("creates_pressure_to_act", "offer_demo_01"),
]
