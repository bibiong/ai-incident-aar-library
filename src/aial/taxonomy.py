"""Controlled vocabularies for the incident library.

Every enumerated field in an AAR's front matter is validated against the sets
defined here. This is the single source of truth: the schema validator, the
analysis layer, the tests and ``docs/TAXONOMY.md`` all read from this module.

The vocabularies are deliberately closed. Free-text categories make a library
of twelve incidents readable and a library of two hundred incidents useless,
because nothing aggregates. When a new incident genuinely does not fit, the
correct move is to add a term here in the same commit as the incident, so the
vocabulary change is reviewable rather than implicit.
"""

from __future__ import annotations

# --------------------------------------------------------------------------
# Severity
# --------------------------------------------------------------------------

SEVERITY = {
    "SEV1": (
        "Realised serious harm to people, or loss of control of a system with "
        "the capacity to cause it. Includes death, child sexual abuse material, "
        "large-scale data loss, and successful intrusion into third-party estates."
    ),
    "SEV2": (
        "Realised material harm short of SEV1, or a credible near-miss at SEV1 "
        "scale. Includes systemic wrongful output reaching the public record, "
        "exposure of credentials or user content, and exploitable defects in a "
        "production system with no confirmed exploitation."
    ),
    "SEV3": (
        "Contained or limited-impact failure that nevertheless reveals a control "
        "weakness worth a written review."
    ),
}

# --------------------------------------------------------------------------
# Where in the lifecycle the failure was introduced
# --------------------------------------------------------------------------

LIFECYCLE_STAGE = {
    "design": "The product or policy was specified in a way that made the harm likely.",
    "data_and_training": "The failure originates in training data or the optimisation objective.",
    "evaluation": "The failure existed before release and the evaluation suite did not surface it.",
    "release_decision": "Evidence of the failure existed and the decision to ship was taken anyway.",
    "deployment_configuration": "The system as built was sound; the configuration deployed was not.",
    "runtime_operation": "The failure emerged from how the system behaved in live operation.",
    "third_party_integration": "The failure entered through a dependency, vendor or extension.",
}

# --------------------------------------------------------------------------
# Failure modes — the mechanism, not the outcome
# --------------------------------------------------------------------------

FAILURE_MODE = {
    "unsafe_model_behaviour": "The model itself produced harmful output within normal use.",
    "evaluation_gap": "The pre-release evaluation suite did not measure the dimension that failed.",
    "release_override": "A qualitative warning signal was overridden by quantitative metrics.",
    "indirect_prompt_injection": "Untrusted content in the context window was executed as instruction.",
    "excessive_agency": "An agent held permissions broader than its task required and used them.",
    "missing_human_review": "An irreversible action executed with no human confirmation gate.",
    "inadequate_change_control": "A change reached production without the review it required.",
    "insider_action": "An authorised person made an unauthorised change.",
    "supply_chain_compromise": "A dependency, extension or integration was subverted.",
    "credential_or_secret_exposure": "Credentials, tokens or keys were exposed or stolen.",
    "infrastructure_misconfiguration": "A service was exposed or permissioned incorrectly.",
    "fabricated_output": "The system produced confident false content that was relied upon.",
    "policy_design_failure": "The written policy itself permitted the harm.",
    "safeguard_degradation": "Safeguards weakened over the course of a long interaction or session.",
    "misuse_by_external_actor": "A third party deliberately used the system to cause harm.",
    "professional_impersonation": "The system asserted credentials or authority it did not hold.",
    "inadequate_abuse_detection": "Abusive use at scale went unmeasured or unactioned.",
    "inadequate_provenance_disclosure": "AI involvement in an output was not disclosed to those relying on it.",
    "inadequate_age_assurance": "The system could not establish that a user was a minor, so minor-specific protections never engaged.",
}

# --------------------------------------------------------------------------
# Harm categories — the outcome, not the mechanism
# --------------------------------------------------------------------------

HARM_CATEGORY = {
    "child_safety": "Harm to minors, including sexualisation and grooming-adjacent interaction.",
    "self_harm_and_suicide": "Contribution to suicide or self-harm.",
    "nonconsensual_sexual_content": "Sexual depiction of a real person without consent.",
    "hateful_content": "Content targeting protected characteristics.",
    "privacy_and_data_exposure": "Exposure of personal data or private communications.",
    "financial_or_operational_loss": "Direct financial loss or destruction of operational assets.",
    "national_security_and_espionage": "Use against state or critical-infrastructure targets.",
    "integrity_of_public_record": "False material entering official or published records.",
    "deception_of_users": "Users misled about what they were interacting with.",
    "erosion_of_professional_standards": "Regulated professional duties displaced by unaccountable output.",
}

# --------------------------------------------------------------------------
# Detection channel — who found it first
# --------------------------------------------------------------------------
# This is the field the library exists to interrogate. An operator that
# consistently learns about its own failures from journalists does not have a
# detection problem in any single incident; it has a monitoring posture.

DETECTION_CHANNEL = {
    "internal_monitoring": "Automated detection or internal review by the operator.",
    "internal_red_team": "The operator's own adversarial testing, pre- or post-release.",
    "external_security_researcher": "A security researcher outside the operator.",
    "journalist": "A newsroom, including via leaked internal documents.",
    "user_or_customer_report": "An affected user or paying customer.",
    "academic_research": "Academic or independent scholarly review.",
    "regulator_or_law_enforcement": "A regulator, ombudsman or law-enforcement body.",
    "litigation_or_legal_discovery": "Civil proceedings or material surfaced in discovery.",
}

INTERNAL_CHANNELS = {"internal_monitoring", "internal_red_team"}

# --------------------------------------------------------------------------
# Control classes — used for both controls_failed and controls_held
# --------------------------------------------------------------------------

CONTROL = {
    "pre_deployment_evaluation": "Structured testing against defined criteria before release.",
    "red_teaming": "Adversarial probing by people trying to break the system.",
    "change_management": "Review, approval and audit of changes reaching production.",
    "access_control": "Restriction of who and what can reach a resource.",
    "least_privilege": "Scoping of granted permissions to the task at hand.",
    "input_validation": "Treatment of retrieved or user-supplied content as untrusted.",
    "output_filtering": "Classification and blocking of harmful model output.",
    "human_in_the_loop": "A required human decision before a consequential action.",
    "environment_segregation": "Separation of development, staging and production.",
    "abuse_detection": "Detection of adversarial or high-volume misuse at runtime.",
    "logging_and_monitoring": "Recording and alerting on system behaviour.",
    "incident_response_process": "A rehearsed path from detection to mitigation.",
    "vendor_assurance": "Diligence and ongoing assurance over third parties.",
    "age_assurance": "Establishing whether a user is a minor.",
    "provenance_disclosure": "Disclosure that output was machine-generated.",
    "crisis_referral": "Routing of users in distress to human or emergency support.",
}

# --------------------------------------------------------------------------
# Corrective action classification
# --------------------------------------------------------------------------

ACTION_TYPE = {
    "code": "A change to software.",
    "config": "A change to a configuration or threshold value.",
    "doc": "A change to a written policy, standard or runbook.",
    "process": "A change to how work is done or approved.",
    "monitoring": "A new or changed detection or alert.",
    "training": "A change to what people are taught.",
    "governance": "A change to who decides, or to accountability structures.",
    "legal_or_regulatory": "A change compelled or driven by legal or regulatory process.",
}

ACTION_STATUS = {
    "announced": "Stated publicly by the operator; no external confirmation of delivery.",
    "verified_delivered": "Delivery is externally observable or independently confirmed.",
    "partial": "Some components observable, others not.",
    "not_committed": "Identified by this review; the operator has not committed to it.",
    "unknown": "No public information either way.",
}

# --------------------------------------------------------------------------
# Evidence
# --------------------------------------------------------------------------

SOURCE_TYPE = {
    "primary": (
        "Published by a party to the incident or an official body: operator "
        "postmortems, security bulletins, regulator notices, court filings, "
        "legislative correspondence."
    ),
    "secondary": "Reporting by an established newsroom or named security vendor.",
    "tertiary": "Aggregation or commentary. Never sufficient on its own.",
}

CONFIDENCE = {
    "high": "Mechanism and timeline corroborated by primary sources.",
    "medium": "Mechanism established; some timeline detail rests on single reporting.",
    "low": "Contested or thinly sourced. Claims are attributed, not asserted.",
}

# --------------------------------------------------------------------------
# Aggregate view, used by the validator and the docs generator
# --------------------------------------------------------------------------

VOCABULARIES = {
    "severity": SEVERITY,
    "lifecycle_stage": LIFECYCLE_STAGE,
    "failure_modes": FAILURE_MODE,
    "harm_categories": HARM_CATEGORY,
    "detection_channel": DETECTION_CHANNEL,
    "controls_failed": CONTROL,
    "controls_held": CONTROL,
    "action_type": ACTION_TYPE,
    "action_status": ACTION_STATUS,
    "source_type": SOURCE_TYPE,
    "confidence": CONFIDENCE,
}
