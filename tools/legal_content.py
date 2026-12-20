# Legal page content for sevenriverspsychiatry.com. Drafts for attorney review.
# Each page: slug, title, eyebrow, h1 (with *emphasis*), lede, sections = [(heading, [paragraphs or ("ul", [items])])]

PRACTICE = "Seven Rivers Psychiatry PLLC"
EMAIL = "connect@sevenriverspsychiatry.com"
PHONE = "(959) 259-4242"
ADDRESS = "2389 Main St., STE 100, Glastonbury, CT 06033"
OFFICER = "Amit Patel, MD"
EFFECTIVE = "[EFFECTIVE DATE]"

NPP = dict(
    slug="notice-of-privacy-practices",
    title="Notice of Privacy Practices",
    eyebrow="HIPAA notice",
    h1="Notice of *Privacy Practices*",
    lede="This notice describes how medical information about you may be used and disclosed and how you can get access to this information. Please review it carefully.",
    sections=[
        ("Who we are", [
            f"{PRACTICE} (\"the practice\", \"we\") is an outpatient psychiatry practice providing care by telehealth to adults in Connecticut. This notice applies to all records of your care created or kept by the practice. Effective date: {EFFECTIVE}.",
            f"Privacy Officer: {OFFICER}. Contact: {EMAIL}, {PHONE}, or by mail at {ADDRESS}.",
        ]),
        ("Our duties", [
            "We are required by law to keep your protected health information (\"PHI\") private, to give you this notice of our legal duties and privacy practices, to follow the terms of the notice currently in effect, and to notify you if a breach of your unsecured PHI occurs.",
            "We may change this notice. A changed notice applies to all PHI we hold, including information created before the change. The current notice is posted on our website and is available at any time on request.",
        ]),
        ("How we may use and disclose your health information", [
            "Treatment. We use your information to provide and coordinate your care, for example to prescribe medication, order laboratory tests, or communicate with another clinician involved in your care with your knowledge.",
            "Payment. We use your information to bill and collect payment for services. Because the practice is private pay, this is usually limited to processing your payment and preparing a superbill at your request for you to submit to your own insurer.",
            "Health care operations. We may use your information to run the practice: quality review, training, licensing and accreditation, legal and accounting services, and business planning. Any outside company that helps us with these functions must sign an agreement to protect your information.",
            "Appointment reminders and communications. We may contact you by the phone number, email address or portal you have given us to remind you of appointments or to send information about your care. Tell us if you prefer a particular method or want us to limit what we say in a message.",
            "Psychotherapy notes. Notes a clinician keeps separately from the medical record to document the content of a counseling session receive extra protection. We will not use or disclose psychotherapy notes without your written authorization except as the law allows, for example for our own treatment of you or to defend a legal claim you bring against us.",
            "Connecticut psychiatric privilege. Connecticut law (General Statutes sections 52-146d through 52-146j) gives communications between a patient and a psychiatrist additional confidentiality beyond federal law. Where Connecticut law is more protective than HIPAA, we follow Connecticut law.",
        ]),
        ("Uses and disclosures that do not require your authorization", [
            "In limited circumstances the law permits or requires us to disclose information without your authorization, including: when required by federal, state or local law; to report suspected abuse or neglect of a child, elder or dependent adult; to prevent a serious and imminent threat to the health or safety of you or another person, where Connecticut law permits; to public health authorities; to health oversight agencies for audits and investigations; in response to a court order or, in limited cases, a subpoena; to law enforcement in the specific situations the law allows; to a coroner or medical examiner; for workers' compensation claims; to military or national security authorities where required; and to a correctional institution if you are in custody.",
            "We do not sell your information. We do not use your information for marketing or fundraising.",
        ]),
        ("Uses and disclosures that require your written authorization", [
            "Any use or disclosure not described in this notice will be made only with your written authorization. This includes most uses and disclosures of psychotherapy notes, any sale of information, and most marketing. You may revoke an authorization in writing at any time, except to the extent we have already acted on it.",
            "Under Connecticut law we also obtain your consent before disclosing psychiatric communications to most third parties, including family members, employers and other clinicians, unless an exception in the statute applies.",
        ]),
        ("Your rights", [
            ("ul", [
                "Access. You may inspect and obtain a copy of your record, in paper or electronic form. We may charge a reasonable, cost-based fee for copies. We may deny access to psychotherapy notes and in a few other circumstances the law permits; some denials can be reviewed.",
                "Amendment. You may ask us to correct information you believe is wrong or incomplete. We may deny the request in certain cases and will tell you why in writing.",
                "Accounting of disclosures. You may ask for a list of disclosures we have made of your information, other than for treatment, payment, operations, and certain other exceptions, for the six years before your request.",
                "Restrictions. You may ask us to limit how we use or disclose your information. We are not required to agree, except that we must agree not to disclose information to your health plan about a service you have paid for in full out of pocket, if you ask.",
                "Confidential communications. You may ask us to contact you in a specific way or at a specific place. We will accommodate reasonable requests.",
                "Paper copy. You may ask for a paper copy of this notice at any time, even if you agreed to receive it electronically.",
                "Breach notification. We will notify you if your unsecured PHI is involved in a breach.",
                "Choose a representative. A person with medical power of attorney or legal guardianship may exercise your rights on your behalf.",
            ]),
        ]),
        ("Telehealth, email and text", [
            "Visits take place over an encrypted video platform operated under a business associate agreement. Email and text messages are not secure channels; we use them for scheduling and brief logistics only, and we ask you not to send clinical details by email or text. By choosing to communicate with us by unencrypted email or text you accept the risk that a message could be read by others.",
        ]),
        ("Complaints", [
            f"If you believe your privacy rights have been violated, you may file a complaint with the practice by contacting the Privacy Officer at {EMAIL} or {ADDRESS}, or with the U.S. Department of Health and Human Services, Office for Civil Rights, at www.hhs.gov/ocr/privacy/hipaa/complaints or 1-800-368-1019. We will not retaliate against you for filing a complaint.",
        ]),
    ],
)

PRIVACY = dict(
    slug="privacy",
    title="Website Privacy Policy",
    eyebrow="Privacy",
    h1="Website *privacy policy*",
    lede="What this website collects, what it does not, and how to reach us about it. Patient records are covered separately by our Notice of Privacy Practices.",
    sections=[
        ("Scope", [
            f"This policy covers sevenriverspsychiatry.com, operated by {PRACTICE}. It does not cover the patient portal or the care we provide, which are governed by our <a href=\"notice-of-privacy-practices.html\">Notice of Privacy Practices</a> and by law. Effective date: {EFFECTIVE}.",
        ]),
        ("What we collect", [
            ("ul", [
                "Consultation requests. If you use the form on the contact page, we receive the name, email address, phone number and preferred times you type. We ask you not to include clinical details, and the form is not a secure medical channel.",
                "Email and phone. If you email or call us, we receive what you send and the number or address you send it from.",
                "Anonymous site statistics. We use Plausible Analytics, which counts page views without cookies and without collecting personal data. It records the page, referrer, country, device type and browser, and does not identify you or track you across sites.",
                "A display preference. The site stores your choice between the Healing and Ascent views in your browser's local storage. It contains no personal data and never leaves your device.",
            ]),
        ]),
        ("What we do not do", [
            ("ul", [
                "No advertising pixels or third-party trackers of any kind, including Meta, Google Ads or Google Analytics.",
                "No sale, rental or sharing of your information for marketing.",
                "No cookies that require your consent.",
            ]),
        ]),
        ("How we use what you send", [
            "Consultation requests and messages are used only to respond to you and to schedule a consultation. If you become a patient, the information you gave us becomes part of your record and is protected as described in the Notice of Privacy Practices.",
        ]),
        ("Who processes it", [
            "The website is hosted by Netlify, Inc., which stores form submissions on our behalf. Email is provided by Google Workspace under a business associate agreement. Fonts are loaded from Google Fonts, which receives your IP address when a page loads. Plausible Analytics is hosted in the European Union and processes only the anonymous statistics described above.",
        ]),
        ("Retention", [
            "Form submissions are deleted from the hosting provider after they have been transferred to our practice records or within 90 days, whichever is sooner. Messages from people who do not become patients are kept no longer than needed to respond.",
        ]),
        ("Security", [
            "The site is served over HTTPS. Form submissions are encrypted in transit. No method of transmission over the internet is completely secure, which is why we ask that clinical matters be raised through the patient portal or in a visit rather than by web form or email.",
        ]),
        ("Children", [
            "The practice treats adults only and the website is not directed at anyone under 18. We do not knowingly collect information from children.",
        ]),
        ("Your choices and rights", [
            f"You may ask what information we hold about you from this website, ask us to correct or delete it, or withdraw a consultation request at any time by writing to {EMAIL}. Patient records are subject to the rights described in the Notice of Privacy Practices and to Connecticut law.",
        ]),
        ("Changes and contact", [
            f"We will post any changes to this policy on this page with a new effective date. Questions go to {EMAIL} or {ADDRESS}.",
        ]),
    ],
)

TERMS = dict(
    slug="terms",
    title="Terms of Use",
    eyebrow="Terms",
    h1="Terms of *use*",
    lede="The ground rules for reading this website. They are short because the website does only a few things.",
    sections=[
        ("No medical advice", [
            "The content on this website, including the essays under Writing, is general information. It is not medical advice, does not describe a treatment recommendation for any individual, and does not substitute for an evaluation by a clinician who knows your history. Do not start, stop or change any medication based on something you read here.",
        ]),
        ("No doctor-patient relationship", [
            "Reading this website, sending a message, or requesting a consultation does not make you a patient of the practice. A doctor-patient relationship begins only when the practice has accepted you as a patient, you have completed intake and consent, and a first visit has taken place.",
        ]),
        ("Emergencies", [
            "This website and the practice are not emergency services and messages are not monitored around the clock. If you are in crisis or in danger, call or text 988, call 911, or go to the nearest emergency room.",
        ]),
        ("Telehealth and location", [
            "The practice is licensed in Connecticut and provides care only to patients who are physically located in Connecticut at the time of each visit. Information on this site about fees, services and policies describes the practice's current offering and may change; the terms that apply to your care are those in your signed intake documents.",
        ]),
        ("Intellectual property", [
            f"The text, design and images on this site belong to {PRACTICE} unless otherwise noted. You may read, print and share links freely. You may not reproduce the essays or design for commercial use without permission.",
        ]),
        ("Links", [
            "Links to other sites, including crisis resources, are provided for convenience. We do not control those sites and are not responsible for their content or privacy practices.",
        ]),
        ("Limitation of liability", [
            f"To the fullest extent permitted by law, {PRACTICE} is not liable for any loss arising from your use of, or reliance on, the information on this website. Nothing in these terms limits any duty the practice owes you as a patient under its care.",
        ]),
        ("Governing law and changes", [
            f"These terms are governed by the laws of the State of Connecticut. We may update them by posting a new version here. Effective date: {EFFECTIVE}. Questions: {EMAIL}.",
        ]),
    ],
)

PAGES = [NPP, PRIVACY, TERMS]
