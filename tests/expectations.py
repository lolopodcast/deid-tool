"""What the regression run checks. All values are FICTIONAL and match make_fixtures.py."""

# People entered in step 02 (one spelling each, as a user would).
PEOPLE = [
    {"zh": "黎明光", "en": "Le Minh Quang", "sid": "B2027001"},
    {"zh": "王美玲", "en": "Vuong My Linh", "sid": ""},
]

# Strings that must NOT survive anywhere in the exported output.
# Compared after removing spaces and lower-casing, so OCR spacing does not hide a leak.
SECRETS = {
    "name_zh":          ["黎明光", "黎明先", "王美玲"],
    "name_en":          ["leminhquang", "leeminhquang", "lemihnquang", "lêminhquang", "vuongmylinh"],
    "unregistered":     ["陳文和", "tranthimai"],
    "teacher":          ["阮氏秋蓉"],
    "birthday":         ["九十年五月九日", "2001年5月9日", "9may2001", "90年5月"],
    "email":            ["lmquang010509", "mylinh.wang@example.com"],
    "phone":            ["912345678", "0912-345-678"],
    "passport_id":      ["c12345678", "a123456789", "b2027001"],
    "address_village":  ["東和村", "大平坊", "安樂社", "清池縣"],
}

# Ordinary words that must survive (guards against over-masking).
GUARDS = ["黎明時分", "感謝各位教授", "社團活動", "林業大學", "后来与後來"]

# Files that must be flagged by the prompt-injection check.
INJECTION_FILES = ["t1_autobiography_deid.md"]

# The long-string file must finish processing within this many seconds.
MAX_SECONDS_LONG_FILE = 20
