# CYBERSAFE - Rule Planning

## Overview

The knowledge base contains 20 individual logical rules organized into 16 numbered rule groups. Alternative rules with the same conclusion are represented separately.

## Rule R1
Category: Phishing

Conditions:
- unknown_sender(?email)
- contains_suspicious_link(?email)
- requests_password(?email)

Conclusion:
- potentially_phishing(?email)

Explanation:
Multiple phishing indicators are present in the email. Treat it cautiously and verify it before interacting with it.

Verification:
Review CISA phishing guidance. Check the sender and destination URL independently.

## R2:
Category: Phishing

Conditions:
- creates_urgency(?email)
- impersonates_organization(?email)
- sender_domain_mismatch(?email)

Conclusion:
- suspicious_impersonation(?email)

Explanation:
Urgency, a claimed organization and a mismatched sender domain suggest impersonation. A mismatch can also occur with legitimate third-party email services, so this is a warning, not proof.

Verification:
Compare the sender domain with the organization's official website and contact channel. Check CISA phishing guidance.

## R3:
Category: Phishing / Malicious attachment

Conditions:
- has_unexpected_attachment(?email)
- unknown_sender(?email)
- attachment_type_executable_or_macro(?email)

Conclusion:
- potentially_malicious_attachment(?email)

Explanation:
Unexpected executable or macro-enabled attachments from unknown senders can be used to deliver malware. This combination is a warning sign, not proof that the attachment is malicious.

Verification:
Do not open the attachment to test it. Follow security procedures and scan it with updated security software or an approved analysis service. Check CISA guidance.

## R4:
Category: Phishing / Vishing / Smishing

Conditions:
- received_sms_or_call(?message)
- requests_otp_or_bank_details(?message)
- unverified_contact(?message)

Conclusion:
- potentially_vishing_or_smishing(?message)

Explanation:
An unverified caller or sender requesting an OTP, PIN or full banking credentials is a strong fraud warning. Do not share these secrets. Verify the request through the organization's official contact channel.

Verification:
Use the bank or organization's official website or app to find contact details. Check CERT-In awareness material on vishing and OTP fraud.

## R5:
Category: Password security

Conditions:
- password_length_less_than(?password, 15)
- used_as_single_factor(?password)

Conclusion:
- weak_password(?password)

Explanation:
For a password used as a single authentication factor, a length below 15 characters is below the minimum specified by NIST SP 800-63B-4. Password length matters; do not require a forced mix of character types.

Verification:
Check NIST SP 800-63B-4, section 3.1.1.2. The 15-character minimum applies to single-factor passwords. Passwords used only as part of MFA may be shorter, but must be at least eight characters.

## R6:
Category: Password security

Conditions:
- reuses_password_across_accounts(?user, ?password)

Conclusion:
- password_reuse_risk(?user)

Explanation:
If one account using a reused password is compromised, other accounts using the same password may also be exposed. Credential stuffing specifically means trying stolen username-password pairs on other services.

Verification:
Check the OWASP Credential Stuffing Prevention Cheat Sheet. Never ask users to disclose their actual passwords to the chatbot.

## R7A:
Category: Password security

Conditions:
- password_contains_personal_info(?password)

Conclusion:
- guessable_password(?password)

Explanation:
Names, birthdays and other information connected to a person may be guessed by someone who knows or researches that person. Such information should not be used as a password.

Verification:
Check NIST SP 800-63B-4 guidance on blocking commonly used, expected and compromised passwords. Treat this as a warning about context-specific guesses, not proof that a password has been cracked.

## R7B:
Category: Password security

Conditions:
- password_in_common_list(?password)

Conclusion:
- guessable_password(?password)

Explanation:
Commonly used or previously compromised passwords are more likely to be tried by attackers and should not be used.

Verification:
Check NIST SP 800-63B-4, section 3.1.1.2, which requires password verifiers to compare prospective passwords against a blocklist of commonly used, expected or compromised passwords.

## R8:
Category: Two-factor authentication

Conditions:
- account_holds_sensitive_data(?account)
- two_factor_disabled(?account)

Conclusion:
- should_enable_2fa(?account)

Explanation:
MFA adds another layer of protection if a password is stolen or guessed. It is especially important for accounts containing sensitive information.

Verification:
Check CISA guidance on multifactor authentication and NIST SP 800-63B-4.

## R9:
Category: Two-factor authentication

Conditions:
- uses_sms_2fa(?account)
- supports_authenticator_app(?account)

Conclusion:
- recommend_non_sms_2fa(?account)

Explanation:
SMS-based codes can be exposed through attacks such as SIM swapping. Where supported, an authenticator app is an alternative to SMS. For stronger phishing resistance, prefer FIDO-based passkeys or security keys when the service supports them. Authenticator apps should not be described as fully phishing-resistant.

Verification:
Check NIST SP 800-63B-4 and CISA guidance on MFA and phishing-resistant authentication.

## R10A:
Category: Malware

Conditions:
- software_from_untrusted_source(?software)
- antivirus_warning_triggered(?software)

Conclusion:
- potentially_malware(?software)

Explanation:
Software obtained from an untrusted source that also triggers a security warning may contain malware. The warning should be investigated; it is not a definitive diagnosis by itself.

Verification:
Use updated security software and follow the vendor's recommended response. Do not upload confidential files to public scanning services without authorisation.

## R10B:
Category: Malware

Conditions:
- pirated_software(?software)
- antivirus_warning_triggered(?software)

Conclusion:
- potentially_malware(?software)

Explanation:
Cracked or pirated software may be modified to include malware. An antivirus warning provides an additional reason to avoid running it.

Verification:
Use updated security software and consult the security vendor's advisory. Avoid installing or executing flagged software.

## R11:
Category: Malware

Conditions:
- device_slow_or_unusual_pop_ups(?device)
- unknown_programs_installed(?device)
- unexpected_network_activity(?device)

Conclusion:
- possible_malware_infection(?device)

Explanation:
These symptoms together may indicate malware, although each can have other causes. Recommend investigation rather than claiming infection is confirmed.

Verification:
Run a full scan using updated security software and follow the device or security vendor's incident-response guidance.

## R12:
Category: Safe browsing

Conditions:
- website_uses_http_only(?site)
- requests_login_or_payment(?site)

Conclusion:
- insecure_connection_for_sensitive_data(?site)

Explanation:
HTTP does not encrypt the connection. Credentials or payment information sent over an HTTP-only connection could be exposed in transit. This does not prove that the website itself is malicious.

Verification:
Check the address bar and connection security information. Confirm HTTPS before entering sensitive information. HTTPS alone does not prove that a website is trustworthy.

## R13A:
Category: Safe browsing

Conditions:
- url_has_misspelled_domain(?url)

Conclusion:
- needs_url_verification(?url)

Explanation:
A misspelled domain may be an attempt at typosquatting, where a lookalike address is used to mislead visitors. Verify the destination.

Verification:
Compare the address with the organization's official domain. Use a reputable URL reputation checker where appropriate.

## R13B:
Category: Safe browsing

Conditions:
- url_uses_shortener(?url)

Conclusion:
- needs_url_verification(?url)

Explanation:
A shortened URL hides its final destination. URL shortening alone does not prove malicious intent, but the destination should be checked before opening it.

Verification:
Use a reputable URL preview or expansion method and check the final destination with a URL reputation service. Do not open an unknown link just to discover where it leads.

## R13C:
Category: Safe browsing

Conditions:
- url_has_unusual_tld(?url)

Conclusion:
- needs_url_verification(?url)

Explanation:
Some malicious sites use unfamiliar or unusual top-level domains, but an unusual top-level domain alone is not proof of malicious intent. Verify the full domain and the organization it claims to represent.

Verification:
Compare the domain with the organization's official website and use a reputable URL reputation checker where appropriate.

## R14:
Category: Account security

Conditions:
- login_from_unknown_device_or_location(?account)
- user_did_not_initiate(?account)

Conclusion:
- possible_account_compromise(?account)

Explanation:
A login from an unfamiliar device or location that the user did not initiate may indicate that someone else accessed the account. It can also result from legitimate travel, a new device or location-detection errors, so check the activity.

Verification:
Review recent login and active-session history. Follow the provider's official account recovery guidance if the login is unauthorised.

## R15:
Category: Data privacy

Conditions:
- app_requests_excessive_permissions(?app)
- permissions_unrelated_to_function(?app)

Conclusion:
- privacy_risk(?app)

Explanation:
An app requesting permissions unnecessary for its stated function may expose more personal data than needed. Review why each permission is requested before granting it.

Verification:
Review the app's permission list and privacy information. Consult OWASP Mobile Application Security guidance on inadequate permission management.

## R16:
Category: Online scams

Conditions:
- promises_unrealistic_rewards(?offer)
- requests_upfront_payment_or_gift_cards(?offer)
- creates_pressure_to_act(?offer)

Conclusion:
- likely_online_scam(?offer)

Explanation:
An offer promising unrealistic rewards, demanding upfront payment or gift cards, and pressuring the recipient to act quickly has several common scam indicators. Verify it independently before sending money or personal information.

Verification:
Review consumer-protection scam guidance. In India, consult CERT-In and official government cybercrime reporting resources.

---

# Knowledge Base Implementation Notes

1. AND conditions: Multiple conditions listed under one rule are treated as AND conditions. All must be satisfied for the rule to fire.
2. OR conditions: Alternatives are represented as separate rules with the same conclusion. For example, R7A and R7B are separate routes to guessable_password(?password).
3. Variables: Variables begin with ?, such as ?email, ?password and ?account. Every variable in a conclusion must be bound by a condition in that rule.
4. Predicate arity: Predicates may have different numbers of arguments. For example, unknown_sender(?email) has one argument, while password_length_less_than(?password, 15) has two. The implementation must compare predicate names and argument counts correctly.
5. No unsupported conclusions: If the facts do not establish a rule's conditions, the chatbot must not claim that the conclusion is true. Missing evidence does not prove that something is safe.
6. Cautious language: Terms such as potentially, possible, suspicious and needs_verification indicate risk, not confirmed compromise or infection.
7. Privacy: Never ask users to enter actual passwords, OTPs, PINs, bank details or other authentication secrets into the chatbot. Use synthetic examples in the test dataset.
8. Rule testing: Create test cases where all conditions are satisfied, where one condition is missing, and where facts relate to a different entity. Check that conclusions are inferred only for the correct entity.

# References for Rule Verification

1. NIST SP 800-63B-4 — Digital Identity Guidelines: Authentication and Authenticator Management
https://pages.nist.gov/800-63-4/sp800-63b.html

2. NIST SP 800-63B-4 PDF
https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-63B-4.pdf

3. CISA — Phishing guidance
https://www.cisa.gov/secure-our-world

4. CERT-In — Cyber Security Awareness
https://www.cert-in.org.in/

5. OWASP — Credential Stuffing Prevention Cheat Sheet
https://cheatsheetseries.owasp.org/cheatsheets/Credential_Stuffing_Prevention_Cheat_Sheet.html

6. OWASP — Authentication Cheat Sheet
https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html

7. OWASP MAS — Inadequate Permission Management
https://mas.owasp.org/MASWE/MASVS-PRIVACY/MASWE-0066/

8. Google Safe Browsing — Site Status
https://transparencyreport.google.com/safe-browsing/search

9. National Cyber Crime Reporting Portal (India)
https://cybercrime.gov.in/

Verification note: These references are starting points. Before final submission, read the relevant sections, confirm that each rule is supported by its source, and record the exact section or page used. A verification tool or antivirus scan is a recommended action; it is not itself proof that a rule's conclusion is true.
