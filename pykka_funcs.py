"""مولّد تلقائياً — مكتبة pykka لـ APL.

مكتبة pykka للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pykka، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYKKA_FUNCS = {
    "بيكا_تيبينج_اكتور_ميمبير_ميكسين": "pykka.typing.ActorMemberMixin",
    "بيكا_تيبينج_اكتور_ميمبير_ميكسين_إيقاف": "pykka.typing.ActorMemberMixin.stop",
    "بيكا_تيبينج_اكتور_ميمبير_ميكسين_عند_إيقاف": "pykka.typing.ActorMemberMixin.on_stop",
    "بيكا_تيبينج_اكتور_ميمبير_ميكسين_عند_بدء": "pykka.typing.ActorMemberMixin.on_start",
    "بيكا_تيبينج_اكتور_ميمبير_ميكسين_عند_ريسيف": "pykka.typing.ActorMemberMixin.on_receive",
    "بيكا_تيبينج_اكتور_ميمبير_ميكسين_عند_فيلور": "pykka.typing.ActorMemberMixin.on_failure",
    "بيكا_تيبينج_بروكسي_فيلد": "pykka.typing.proxy_field",
    "بيكا_تيبينج_بروكسي_ميثود": "pykka.typing.proxy_method",
    "بيكا_تيبينج_ميثود": "pykka.typing.Method",
    "بيكا_ديبوج_سجل_ثريد_تراسيباكس": "pykka.debug.log_thread_tracebacks",
    "بيكا_ميساجيس_بروكسي_استدعاء": "pykka.messages.ProxyCall",
    "بيكا_ميساجيس_بروكسي_جلب_اتر": "pykka.messages.ProxyGetAttr",
    "بيكا_ميساجيس_بروكسي_ضبط_اتر": "pykka.messages.ProxySetAttr",
}

PYKKA_CONSTS = {
    "بيكا_تيبينج_TYPE_تشيكينج": "pykka.typing.TYPE_CHECKING",
    "بيكا_ميساجيس_TYPE_تشيكينج": "pykka.messages.TYPE_CHECKING",
}

IMPORT_MODULES = ['pykka', 'pykka.debug', 'pykka.messages', 'pykka.typing']
IMPORT_CHECK = r"(?<![\w.])(?:pykka)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYKKA_HELP = [
    "# pykka - مكتبة pykka للغة APL",
]

_PYKKA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pykka_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYKKA_CONSTS:
        return PYKKA_CONSTS[word]
    if word in PYKKA_FUNCS:
        return PYKKA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYKKA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYKKA_TOKEN.sub(_pykka_replace, text)
