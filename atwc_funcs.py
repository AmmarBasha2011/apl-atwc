"""مولّد تلقائياً — مكتبة atwc لـ APL.

مكتبة atwc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية atwc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ATWC_FUNCS = {
    "اتوك_بروسيرس_ريساورك_بروسير": "atwc.browsers.ResourceBrowser",
    "اتوك_بروسيرس_ريساورك_بروسير_جلب_كاتيجوري_تسلسل": "atwc.browsers.ResourceBrowser.get_category_sequence",
    "اتوك_بروسيرس_ريساورك_بروسير_جلب_كاتيجوري_مسار": "atwc.browsers.ResourceBrowser.get_category_path",
    "اتوك_بروسيرس_ريساورك_بروسير_فيتش": "atwc.browsers.ResourceBrowser.fetch",
    "اتوك_بروسيرس_موديل_بروسير": "atwc.browsers.ModelBrowser",
    "اتوك_بروسيرس_موديل_بروسير_جد_ستيريوتيب": "atwc.browsers.ModelBrowser.find_stereotype",
    "اتوك_بروسيرس_موديل_بروسير_جلب_تاجيد_قيم": "atwc.browsers.ModelBrowser.get_tagged_values",
    "اتوك_بروسيرس_موديل_بروسير_جلب_ريفيسيون_معلومات": "atwc.browsers.ModelBrowser.get_revision_info",
    "اتوك_بروسيرس_موديل_بروسير_جلب_كل_انسيستورس": "atwc.browsers.ModelBrowser.get_all_ancestors",
    "اتوك_بروسيرس_موديل_بروسير_جلب_كواليفيد_اسم": "atwc.browsers.ModelBrowser.get_qualified_name",
    "اتوك_بروسيرس_موديل_بروسير_جلب_موديل_روت": "atwc.browsers.ModelBrowser.get_model_root",
    "اتوك_بروسيرس_موديل_بروسير_جلب_يليمينت": "atwc.browsers.ModelBrowser.get_element",
    "اتوك_بروسيرس_موديل_بروسير_جلب_يليمينتس_باتش": "atwc.browsers.ModelBrowser.get_elements_batch",
    "اتوك_بروسيرس_موديل_بروسير_حمّل": "atwc.browsers.ModelBrowser.load",
    "اتوك_كلينت_كلينت": "atwc.client.Client",
    "اتوك_كلينت_كلينت_إنشاء_سيسيون": "atwc.client.Client.create_session",
    "اتوك_كلينت_كلينت_بوست": "atwc.client.Client.post",
    "اتوك_كلينت_كلينت_جلب": "atwc.client.Client.get",
    "اتوك_وتيلس_فرّغ": "atwc.utils.dump",
    "اتوك_وتيلس_يكستراكت_يدس": "atwc.utils.extract_ids",
}

ATWC_CONSTS = {
}

IMPORT_MODULES = ['atwc', 'atwc.browsers', 'atwc.client', 'atwc.utils']
IMPORT_CHECK = r"(?<![\w.])(?:atwc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ATWC_HELP = [
    "# atwc - مكتبة atwc للغة APL",
]

_ATWC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _atwc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ATWC_CONSTS:
        return ATWC_CONSTS[word]
    if word in ATWC_FUNCS:
        return ATWC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ATWC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ATWC_TOKEN.sub(_atwc_replace, text)
