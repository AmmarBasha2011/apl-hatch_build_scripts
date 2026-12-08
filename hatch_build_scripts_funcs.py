"""مولّد تلقائياً — مكتبة hatch_build_scripts لـ APL.

مكتبة hatch_build_scripts للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hatch_build_scripts، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HATCH_BUILD_SCRIPTS_FUNCS = {
    "هاتش_بويلد_سكريبتس_بلوجين_بويلد_سكريبتس_هوك": "hatch_build_scripts.plugin.BuildScriptsHook",
    "هاتش_بويلد_سكريبتس_بلوجين_بويلد_سكريبتس_هوك_فيناليز": "hatch_build_scripts.plugin.BuildScriptsHook.finalize",
    "هاتش_بويلد_سكريبتس_بلوجين_بويلد_سكريبتس_هوك_ينيتياليز": "hatch_build_scripts.plugin.BuildScriptsHook.initialize",
    "هاتش_بويلد_سكريبتس_بلوجين_حمّل_سكريبتس": "hatch_build_scripts.plugin.load_scripts",
    "هاتش_بويلد_سكريبتس_بلوجين_داتاكلاس_ديفاولتس": "hatch_build_scripts.plugin.dataclass_defaults",
    "هاتش_بويلد_سكريبتس_بلوجين_كونف_مسار": "hatch_build_scripts.plugin.conv_path",
    "هاتش_بويلد_سكريبتس_بلوجين_واحد_سكريبت_إعداد": "hatch_build_scripts.plugin.OneScriptConfig",
    "هاتش_بويلد_سكريبتس_بلوجين_واحد_سكريبت_إعداد_ارتيفاكتس_سبيك": "hatch_build_scripts.plugin.OneScriptConfig.artifacts_spec",
    "هاتش_بويلد_سكريبتس_بلوجين_واحد_سكريبت_إعداد_اوت_فيليس": "hatch_build_scripts.plugin.OneScriptConfig.out_files",
    "هاتش_بويلد_سكريبتس_بلوجين_واحد_سكريبت_إعداد_ورك_فيليس": "hatch_build_scripts.plugin.OneScriptConfig.work_files",
    "هاتش_بويلد_سكريبتس_هوكس_هاتش_ريجيستير_بويلد_هوك": "hatch_build_scripts.hooks.hatch_register_build_hook",
}

HATCH_BUILD_SCRIPTS_CONSTS = {
    "هاتش_بويلد_سكريبتس_بلوجين_TYPE_تشيكينج": "hatch_build_scripts.plugin.TYPE_CHECKING",
    "هاتش_بويلد_سكريبتس_بلوجين_بويلد_سكريبتس_هوك_بلوجين_NAME": "hatch_build_scripts.plugin.BuildScriptsHook.PLUGIN_NAME",
}

IMPORT_MODULES = ['hatch_build_scripts', 'hatch_build_scripts.hooks', 'hatch_build_scripts.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:hatch_build_scripts)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HATCH_BUILD_SCRIPTS_HELP = [
    "# hatch_build_scripts - مكتبة hatch_build_scripts للغة APL",
]

_HATCH_BUILD_SCRIPTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hatch_build_scripts_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HATCH_BUILD_SCRIPTS_CONSTS:
        return HATCH_BUILD_SCRIPTS_CONSTS[word]
    if word in HATCH_BUILD_SCRIPTS_FUNCS:
        return HATCH_BUILD_SCRIPTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HATCH_BUILD_SCRIPTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HATCH_BUILD_SCRIPTS_TOKEN.sub(_hatch_build_scripts_replace, text)
