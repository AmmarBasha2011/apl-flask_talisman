"""مولّد تلقائياً — مكتبة flask_talisman لـ APL.

مكتبة flask_talisman للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_talisman، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_TALISMAN_FUNCS = {
    "فلاسك_تاليسمان_تاليسمان_تاليسمان": "flask_talisman.talisman.Talisman",
    "فلاسك_تاليسمان_تاليسمان_تاليسمان_ينيت_اب": "flask_talisman.talisman.Talisman.init_app",
    "فلاسك_تاليسمان_تاليسمان_تيست_تيست_تاليسمان_يكستينسيون": "flask_talisman.talisman_test.TestTalismanExtension",
    "فلاسك_تاليسمان_تاليسمان_تيست_تيست_تاليسمان_يكستينسيون_تيست_باد_يندبوينت": "flask_talisman.talisman_test.TestTalismanExtension.testBadEndpoint",
    "فلاسك_تاليسمان_تاليسمان_تيست_تيست_تاليسمان_يكستينسيون_تيست_بيرميسيونس_بوليسي": "flask_talisman.talisman_test.TestTalismanExtension.testPermissionsPolicy",
    "فلاسك_تاليسمان_تاليسمان_تيست_تيست_تاليسمان_يكستينسيون_تيست_دوكومينت_بوليسي": "flask_talisman.talisman_test.TestTalismanExtension.testDocumentPolicy",
    "فلاسك_تاليسمان_تاليسمان_تيست_تيست_تاليسمان_يكستينسيون_تيست_ديفاولتس": "flask_talisman.talisman_test.TestTalismanExtension.testDefaults",
    "فلاسك_تاليسمان_تاليسمان_تيست_تيست_تاليسمان_يكستينسيون_تيست_فرام_خيارات": "flask_talisman.talisman_test.TestTalismanExtension.testFrameOptions",
    "فلاسك_تاليسمان_تاليسمان_تيست_تيست_تاليسمان_يكستينسيون_تيست_فورك_XSS_بروتيكتيون_خيارات": "flask_talisman.talisman_test.TestTalismanExtension.testForceXSSProtectionOptions",
    "فلاسك_تاليسمان_تاليسمان_تيست_تيست_تاليسمان_يكستينسيون_تيست_فورك_سل_خيار_خيارات": "flask_talisman.talisman_test.TestTalismanExtension.testForceSslOptionOptions",
    "فلاسك_تاليسمان_تاليسمان_تيست_تيست_تاليسمان_يكستينسيون_تيست_فورك_ملف_ساف": "flask_talisman.talisman_test.TestTalismanExtension.testForceFileSave",
    "فلاسك_تاليسمان_تاليسمان_تيست_تيست_تاليسمان_يكستينسيون_تيست_فيتور_بوليسي": "flask_talisman.talisman_test.TestTalismanExtension.testFeaturePolicy",
    "فلاسك_تاليسمان_تاليسمان_تيست_تيست_تاليسمان_يكستينسيون_تيست_كونتينت_سيكوريتي_بوليسي_خيارات": "flask_talisman.talisman_test.TestTalismanExtension.testContentSecurityPolicyOptions",
    "فلاسك_تاليسمان_تاليسمان_تيست_تيست_تاليسمان_يكستينسيون_تيست_كونتينت_سيكوريتي_بوليسي_خيارات_ريبورت": "flask_talisman.talisman_test.TestTalismanExtension.testContentSecurityPolicyOptionsReport",
    "فلاسك_تاليسمان_تاليسمان_تيست_تيست_تاليسمان_يكستينسيون_تيست_كونتينت_سيكوريتي_بوليسي_نونك": "flask_talisman.talisman_test.TestTalismanExtension.testContentSecurityPolicyNonce",
    "فلاسك_تاليسمان_تاليسمان_تيست_تيست_تاليسمان_يكستينسيون_تيست_مزخرف": "flask_talisman.talisman_test.TestTalismanExtension.testDecorator",
    "فلاسك_تاليسمان_تاليسمان_تيست_تيست_تاليسمان_يكستينسيون_تيست_مزخرف_فورك_هتبس": "flask_talisman.talisman_test.TestTalismanExtension.testDecoratorForceHttps",
    "فلاسك_تاليسمان_تاليسمان_تيست_تيست_تاليسمان_يكستينسيون_تيست_هستس_خيارات": "flask_talisman.talisman_test.TestTalismanExtension.testHstsOptions",
    "فلاسك_تاليسمان_تاليسمان_تيست_تيست_تاليسمان_يكستينسيون_ضبط_وب": "flask_talisman.talisman_test.TestTalismanExtension.setUp",
    "فلاسك_تاليسمان_تاليسمان_تيست_هيلو_ورلد": "flask_talisman.talisman_test.hello_world",
    "فلاسك_تاليسمان_تاليسمان_تيست_ويث_نونك": "flask_talisman.talisman_test.with_nonce",
    "فلاسك_تاليسمان_تاليسمان_جلب_عشوائي_نص": "flask_talisman.talisman.get_random_string",
}

FLASK_TALISMAN_CONSTS = {
    "فلاسك_تاليسمان_ALLOW_FROM": "flask_talisman.ALLOW_FROM",
    "فلاسك_تاليسمان_DENY": "flask_talisman.DENY",
    "فلاسك_تاليسمان_NONCE_طول": "flask_talisman.NONCE_LENGTH",
    "فلاسك_تاليسمان_تاليسمان_ALLOW_FROM": "flask_talisman.talisman.ALLOW_FROM",
    "فلاسك_تاليسمان_تاليسمان_DENY": "flask_talisman.talisman.DENY",
    "فلاسك_تاليسمان_تاليسمان_NONCE_طول": "flask_talisman.talisman.NONCE_LENGTH",
    "فلاسك_تاليسمان_تاليسمان_ONE_YEAR_IN_SECS": "flask_talisman.talisman.ONE_YEAR_IN_SECS",
    "فلاسك_تاليسمان_تاليسمان_افتراضي_ريفيرير_بوليسي": "flask_talisman.talisman.DEFAULT_REFERRER_POLICY",
    "فلاسك_تاليسمان_تاليسمان_افتراضي_سيسيون_كوكي_ساميسيت": "flask_talisman.talisman.DEFAULT_SESSION_COOKIE_SAMESITE",
    "فلاسك_تاليسمان_تاليسمان_تيست_ALLOW_FROM": "flask_talisman.talisman_test.ALLOW_FROM",
    "فلاسك_تاليسمان_تاليسمان_تيست_DENY": "flask_talisman.talisman_test.DENY",
    "فلاسك_تاليسمان_تاليسمان_تيست_NONCE_طول": "flask_talisman.talisman_test.NONCE_LENGTH",
    "فلاسك_تاليسمان_تاليسمان_ساميوريجين": "flask_talisman.talisman.SAMEORIGIN",
    "فلاسك_تاليسمان_ساميوريجين": "flask_talisman.SAMEORIGIN",
}

IMPORT_MODULES = ['flask_talisman', 'flask_talisman.talisman', 'flask_talisman.talisman_test']
IMPORT_CHECK = r"(?<![\w.])(?:flask_talisman)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_TALISMAN_HELP = [
    "# flask_talisman - مكتبة flask_talisman للغة APL",
]

_FLASK_TALISMAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_talisman_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_TALISMAN_CONSTS:
        return FLASK_TALISMAN_CONSTS[word]
    if word in FLASK_TALISMAN_FUNCS:
        return FLASK_TALISMAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_TALISMAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_TALISMAN_TOKEN.sub(_flask_talisman_replace, text)
