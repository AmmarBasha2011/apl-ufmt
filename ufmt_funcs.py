"""مولّد تلقائياً — مكتبة ufmt لـ APL.

مكتبة ufmt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ufmt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UFMT_FUNCS = {
    "وفمت_أنواع_بروسيسور": "ufmt.types.Processor",
    "وفمت_أنواع_خيارات": "ufmt.types.Options",
    "وفمت_أنواع_سكيب_فورماتينج": "ufmt.types.SkipFormatting",
    "وفمت_أنواع_سورتير": "ufmt.types.Sorter",
    "وفمت_أنواع_فورماتير": "ufmt.types.Formatter",
    "وفمت_أنواع_نتيجة": "ufmt.types.Result",
    "وفمت_أنواع_وفمت_إعداد": "ufmt.types.UfmtConfig",
    "وفمت_كلي_يتشو_ريسولتس": "ufmt.cli.echo_results",
    "وفمت_كلي_ينيت_تسجيل": "ufmt.cli.init_logging",
    "وفمت_كور_وفمت_باثس": "ufmt.core.ufmt_paths",
    "وفمت_كور_وفمت_بايتات": "ufmt.core.ufmt_bytes",
    "وفمت_كور_وفمت_ستدين": "ufmt.core.ufmt_stdin",
    "وفمت_كور_وفمت_ملف": "ufmt.core.ufmt_file",
    "وفمت_كور_وفمت_نص": "ufmt.core.ufmt_string",
    "وفمت_لسب_وفمت_لسب": "ufmt.lsp.ufmt_lsp",
    "وفمت_وتيل_اقرأ_ملف": "ufmt.util.read_file",
    "وفمت_وتيل_اكتب_ملف": "ufmt.util.write_file",
    "وفمت_وتيل_ماك_بلاك_إعداد": "ufmt.util.make_black_config",
    "وفمت_وتيل_نورماليز_كونتينت": "ufmt.util.normalize_content",
    "وفمت_وتيل_نورماليز_نتيجة": "ufmt.util.normalize_result",
    "وفمت_وتيل_ينابل_ليبكست_ناتيف": "ufmt.util.enable_libcst_native",
}

UFMT_CONSTS = {
    "وفمت_كور_CAT_FIRST_PARTY": "ufmt.core.CAT_FIRST_PARTY",
    "وفمت_كور_CAT_ستاندارد_ليبراري": "ufmt.core.CAT_STANDARD_LIBRARY",
    "وفمت_لسب_TEXT_دوكومينت_فورماتينج": "ufmt.lsp.TEXT_DOCUMENT_FORMATTING",
}

IMPORT_MODULES = ['ufmt', 'ufmt.cli', 'ufmt.core', 'ufmt.lsp', 'ufmt.types', 'ufmt.util']
IMPORT_CHECK = r"(?<![\w.])(?:ufmt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UFMT_HELP = [
    "# ufmt - مكتبة ufmt للغة APL",
]

_UFMT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ufmt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UFMT_CONSTS:
        return UFMT_CONSTS[word]
    if word in UFMT_FUNCS:
        return UFMT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UFMT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UFMT_TOKEN.sub(_ufmt_replace, text)
