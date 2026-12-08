"""مولّد تلقائياً — مكتبة snappify لـ APL.

مكتبة snapify للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية snapify، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SNAPPIFY_FUNCS = {
    "سنابيفي_إنشاء_اضمم": "snapify.create_zip",
    "سنابيفي_بروسيس_وسيرنام": "snapify.process_username",
    "سنابيفي_تشيك_لوب_سبوتليغتس": "snapify.check_loop_spotlights",
    "سنابيفي_تشيك_لوب_كل": "snapify.check_loop_all",
    "سنابيفي_تشيك_لوب_هيغليغتس": "snapify.check_loop_highlights",
    "سنابيفي_جلب_جسون": "snapify.get_json",
    "سنابيفي_حمّل_بيانات": "snapify.load_data",
    "سنابيفي_دونلود_سبوتليغتس_فقط": "snapify.download_spotlights_only",
    "سنابيفي_دونلود_ميديا_إلى_دير": "snapify.download_media_to_dir",
    "سنابيفي_دونلود_هيغليغتس_فقط": "snapify.download_highlights_only",
    "سنابيفي_ساف_بيانات": "snapify.save_data",
    "سنابيفي_سلوجيفي": "snapify.slugify",
    "سنابيفي_مين": "snapify.main",
    "سنابيفي_يكستراكت_ميديا_ورلس": "snapify.extract_media_urls",
}

SNAPPIFY_CONSTS = {
    "سنابيفي_افتراضي_ينتيرفال": "snapify.DEFAULT_INTERVAL",
    "سنابيفي_اوتوبوستس_FILE": "snapify.AUTOPOSTS_FILE",
}

IMPORT_MODULES = ['snapify']
IMPORT_CHECK = r"(?<![\w.])(?:snapify)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SNAPPIFY_HELP = [
    "# snappify - مكتبة snapify للغة APL",
]

_SNAPPIFY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _snappify_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SNAPPIFY_CONSTS:
        return SNAPPIFY_CONSTS[word]
    if word in SNAPPIFY_FUNCS:
        return SNAPPIFY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SNAPPIFY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SNAPPIFY_TOKEN.sub(_snappify_replace, text)
