"""مولّد تلقائياً — مكتبة c64tools لـ APL.

مكتبة c64tools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية c64tools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

C64TOOLS_FUNCS = {
    "ك_64_تولس_تشارباكير_تشارباك": "c64tools.charpacker.charpack",
    "ك_64_تولس_تشارباكير_مين": "c64tools.charpacker.main",
    "ك_64_تولس_تشارسيت_2_بنج_كونفيرت_كولور": "c64tools.charset2png.convert_color",
    "ك_64_تولس_تشارسيت_2_بنج_مين": "c64tools.charset2png.main",
    "ك_64_تولس_ستروكتوريس_بيتماب": "c64tools.structures.Bitmap",
    "ك_64_تولس_ستروكتوريس_بيتماب_حرف_عند": "c64tools.structures.Bitmap.char_at",
    "ك_64_تولس_ستروكتوريس_بيتماب_دراو_عند": "c64tools.structures.Bitmap.draw_at",
    "ك_64_تولس_ستروكتوريس_بيتماب_فروم_سورفاك": "c64tools.structures.Bitmap.from_surface",
    "ك_64_تولس_ستروكتوريس_بيتماب_فروم_ك_64_سكرين": "c64tools.structures.Bitmap.from_c64_screen",
    "ك_64_تولس_ستروكتوريس_حرف": "c64tools.structures.Char",
    "ك_64_تولس_ستروكتوريس_حرف_اكتب": "c64tools.structures.Char.write",
    "ك_64_تولس_ستروكتوريس_حرف_دراو_عند": "c64tools.structures.Char.draw_at",
    "ك_64_تولس_ستروكتوريس_حرف_دراو_عند_مولتيكولور": "c64tools.structures.Char.draw_at_multicolor",
    "ك_64_تولس_ستروكتوريس_حرف_سام": "c64tools.structures.Char.same",
    "ك_64_تولس_ستروكتوريس_حرف_ينفيرس": "c64tools.structures.Char.inverse",
    "ك_64_تولس_ستروكتوريس_سكرين": "c64tools.structures.Screen",
    "ك_64_تولس_ستروكتوريس_سكرين_حرف_عند": "c64tools.structures.Screen.char_at",
    "ك_64_تولس_ستروكتوريس_سكرين_ضبط_حرف_عند": "c64tools.structures.Screen.set_char_at",
    "ك_64_تولس_ستروكتوريس_ميموري": "c64tools.structures.Memory",
    "ك_64_تولس_ستروكتوريس_ميموري_حرف_عند": "c64tools.structures.Memory.char_at",
    "ك_64_تولس_ستروكتوريس_ميموري_حمّل": "c64tools.structures.Memory.load",
    "ك_64_تولس_ستروكتوريس_ميموري_دراو_عند": "c64tools.structures.Memory.draw_at",
    "ك_64_تولس_ستروكتوريس_نافذة": "c64tools.structures.Window",
    "ك_64_تولس_ستروكتوريس_نافذة_شغّل": "c64tools.structures.Window.run",
    "ك_64_تولس_فيليميرج_مين": "c64tools.filemerge.main",
    "ك_64_تولس_ميم_2_بنج_مين": "c64tools.mem2png.main",
}

C64TOOLS_CONSTS = {
}

IMPORT_MODULES = ['c64tools', 'c64tools.charpacker', 'c64tools.charset2png', 'c64tools.filemerge', 'c64tools.mem2png', 'c64tools.structures']
IMPORT_CHECK = r"(?<![\w.])(?:c64tools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

C64TOOLS_HELP = [
    "# c64tools - مكتبة c64tools للغة APL",
]

_C64TOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _c64tools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in C64TOOLS_CONSTS:
        return C64TOOLS_CONSTS[word]
    if word in C64TOOLS_FUNCS:
        return C64TOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def C64TOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _C64TOOLS_TOKEN.sub(_c64tools_replace, text)
