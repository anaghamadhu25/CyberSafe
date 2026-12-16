Each test runs against its own isolated fact set, not the global FACTS list. These tests check whether rules produce conclusions only when all required conditions are satisfied for the same entity.
These tests do not prove that a rule is cybersecurity-correct; explanations and sources must still be reviewed.

R1 – Full Test Set
Test 1 – All conditions satisfied (positive)
Facts
- unknown_sender(email_01)
- contains_suspicious_link(email_01)
- requests_password(email_01)
Expected: potentially_phishing(email_01) – PROVED
Test 2 – One condition missing (negative)
Facts
- unknown_sender(email_02)
- contains_suspicious_link(email_02)
Expected: potentially_phishing(email_02) – NOT PROVED
Test 3 – Different entities (negative)
Facts
- unknown_sender(email_01)
- contains_suspicious_link(email_02)
- requests_password(email_02)
Expected
- potentially_phishing(email_01) – NOT PROVED
- potentially_phishing(email_02) – NOT PROVED
Test 4 – Insufficient information
Facts
- unknown_sender(email_03) only
Expected: NOT PROVED / INSUFFICIENT INFORMATION
Test 5 – Unrelated facts
Facts
- password_in_common_list(pw_01)
- unknown_programs_installed(device_01)
Expected: potentially_phishing(email_01) – NOT PROVED


Other Rules – Positive and Negative Tests
Rule	Positive scenario (all conditions for the same entity)	Expected conclusion	Negative scenario	Expected result
R2	creates_urgency(email_04), impersonates_organization(email_04), sender_domain_mismatch(email_04)	suspicious_impersonation(email_04)	Remove sender_domain_mismatch(email_04)	NOT PROVED
R3	has_unexpected_attachment(email_05), unknown_sender(email_05), attachment_type_executable_or_macro(email_05)	potentially_malicious_attachment(email_05)	No unknown_sender(email_05) fact (sender is known)	NOT PROVED
R4	received_sms_or_call(msg_01), requests_otp_or_bank_details(msg_01), unverified_contact(msg_01)	potentially_vishing_or_smishing(msg_01)	No requests_otp_or_bank_details(msg_01) fact	NOT PROVED
R5	password_length_less_than(pw_02, 15), used_as_single_factor(pw_02)	weak_password(pw_02)	Length fact present, but no used_as_single_factor(pw_02) fact	NOT PROVED
R6	reuses_password_across_accounts(user_01, pw_03)	password_reuse_risk(user_01)	No reuse fact for user_02	NOT PROVED
R7A	password_contains_personal_info(pw_04)	guessable_password(pw_04)	No personal-information fact for pw_05	NOT PROVED
R7B	password_in_common_list(pw_06)	guessable_password(pw_06)	No common-list fact for pw_07	NOT PROVED
R8	account_holds_sensitive_data(acc_01), two_factor_disabled(acc_01)	should_enable_2fa(acc_01)	Sensitive-data fact only; 2FA status is unknown	NOT PROVED
R9	uses_sms_2fa(acc_02), supports_authenticator_app(acc_02)	recommend_non_sms_2fa(acc_02)	uses_sms_2fa(acc_02) only	NOT PROVED
R10A	software_from_untrusted_source(sw_01), antivirus_warning_triggered(sw_01)	potentially_malware(sw_01)	Untrusted-source fact, but no antivirus-warning fact	NOT PROVED
R10B	pirated_software(sw_02), antivirus_warning_triggered(sw_02)	potentially_malware(sw_02)	Pirated-software fact, but no antivirus-warning fact	NOT PROVED
R11	device_slow_or_unusual_pop_ups(device_02), unknown_programs_installed(device_02), unexpected_network_activity(device_02)	possible_malware_infection(device_02)	Missing unexpected_network_activity(device_02)	NOT PROVED
R12	website_uses_http_only(site_01), requests_login_or_payment(site_01)	insecure_connection_for_sensitive_data(site_01)	HTTP-only fact, but no login/payment-request fact	NOT PROVED
R13A	url_has_misspelled_domain(url_01)	needs_url_verification(url_01)	No indicator fact for url_02	NOT PROVED
R13B	url_uses_shortener(url_03)	needs_url_verification(url_03)	No indicator fact for url_04	NOT PROVED
R13C	url_has_unusual_tld(url_05)	needs_url_verification(url_05)	No indicator fact for url_06	NOT PROVED
R14	login_from_unknown_device_or_location(acc_03), user_did_not_initiate(acc_03)	possible_account_compromise(acc_03)	Unknown-location fact only; user confirmed the login, so no user_did_not_initiate(acc_03) fact	NOT PROVED
R15	app_requests_excessive_permissions(app_01), permissions_unrelated_to_function(app_01)	privacy_risk(app_01)	app_requests_excessive_permissions(app_02) only; no permissions_unrelated_to_function(app_02) fact	NOT PROVED
R16	promises_unrealistic_rewards(offer_01), requests_upfront_payment_or_gift_cards(offer_01), creates_pressure_to_act(offer_01)	likely_online_scam(offer_01)	No requests_upfront_payment_or_gift_cards(offer_01) fact	NOT PROVED


Additional Tests by Category
These tests check entity mismatch, insufficient information, and unrelated facts for representative rules.
Category	Rule	Entity-mismatch (negative)	Insufficient information	Unrelated facts (negative)
Phishing	R2	creates_urgency(email_04); the other two conditions apply to email_05	Only creates_urgency(email_06)	Facts only about device_01
Phishing	R4	received_sms_or_call(msg_01); the other two conditions apply to msg_02	Only unverified_contact(msg_03)	Facts only about pw_01
Password	R5	password_length_less_than(pw_02, 15); used_as_single_factor(pw_08)	Only password_length_less_than(pw_09, 15)	Facts only about email_01
2FA	R8	account_holds_sensitive_data(acc_01); two_factor_disabled(acc_04)	Only two_factor_disabled(acc_05)	Facts only about sw_01
Malware	R11	Required symptoms are split across device_02 and device_03	Only unknown_programs_installed(device_04)	Facts only about acc_01
Browsing	R12	website_uses_http_only(site_01); requests_login_or_payment(site_02)	Only website_uses_http_only(site_03)	Facts only about url_01
Account	R14	login_from_unknown_device_or_location(acc_03); user_did_not_initiate(acc_06)	Only login_from_unknown_device_or_location(acc_07)	Facts only about app_01
Privacy	R15	Excessive permissions apply to app_01; unrelated permissions apply to app_02	Only app_requests_excessive_permissions(app_03)	Facts only about offer_01
Scams	R16	Reward facts apply to offer_01; payment request and pressure facts apply to offer_02	Only promises_unrealistic_rewards(offer_03)	Facts only about email_01

Expected result for every test in this section: the rule's conclusion is NOT PROVED. For insufficient-information tests, the result may be labelled NOT PROVED / INSUFFICIENT INFORMATION.


Notes
- Not proved means there is insufficient evidence to derive the conclusion; it does not mean the item is safe.
- Each test must use an isolated fact set. Facts from another test, or from the global FACTS list (which already contains facts satisfying R1 for email_01), must not affect the result.
- Test entities such as email_04, pw_02, and app_01 are synthetic. They do not need to exist in the initial FACTS list.
- Negative tests check whether a conclusion can be proved from the available facts. Missing evidence does not establish that something is safe.
The inference engine has been implemented, and automated tests have been added to verify forward chaining and rule tracing. The test scenarios documented above serve as a reference for validating rule behaviour using isolated fact sets.