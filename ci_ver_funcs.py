"""مولّد تلقائياً — مكتبة ci_ver لـ APL.

مكتبة ci_ver للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ci_ver، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CI_VER_FUNCS = {
    "سي_فير_اقرأ_شيل": "ci_ver.read_shell",
    "سي_فير_اوت_مسج": "ci_ver.out_msg",
    "سي_فير_اوت_ير": "ci_ver.out_err",
    "سي_فير_جيت_تول": "ci_ver.GitTool",
    "سي_فير_جيت_تول_جلب_تاج": "ci_ver.GitTool.get_tag",
    "سي_فير_جيت_تول_هل_ديف_برانتش": "ci_ver.GitTool.is_dev_branch",
    "سي_فير_سي_فيرسيون_إعداد": "ci_ver.CiVersionConfig",
    "سي_فير_سي_فيرسيون_تول": "ci_ver.CiVersionTool",
    "سي_فير_سي_فيرسيون_تول_بارس_فيرسيون": "ci_ver.CiVersionTool.parse_version",
    "سي_فير_سي_فيرسيون_تول_تري_وب_فيرسيون": "ci_ver.CiVersionTool.try_up_version",
    "سي_فير_سي_فيرسيون_تول_تشيك_فيرسيون": "ci_ver.CiVersionTool.check_version",
    "سي_فير_فكس_تول_P": "ci_ver.VcsToolP",
    "سي_فير_فكس_تول_P_جلب_تاج": "ci_ver.VcsToolP.get_tag",
    "سي_فير_فكس_تول_P_هل_ديف_برانتش": "ci_ver.VcsToolP.is_dev_branch",
    "سي_فير_فيرسيون_T": "ci_ver.VersionT",
    "سي_فير_فيرسيون_T_كومبار": "ci_ver.VersionT.compare",
    "سي_فير_فيرسيون_خطأ": "ci_ver.VersionError",
    "سي_فير_كلي": "ci_ver.cli",
    "سي_فير_كمدس": "ci_ver.Cmds",
}

CI_VER_CONSTS = {
    "سي_فير_كمدس_CHECK": "ci_ver.Cmds.CHECK",
    "سي_فير_كمدس_UP": "ci_ver.Cmds.UP",
}

IMPORT_MODULES = ['ci_ver']
IMPORT_CHECK = r"(?<![\w.])(?:ci_ver)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CI_VER_HELP = [
    "# ci_ver - مكتبة ci_ver للغة APL",
]

_CI_VER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ci_ver_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CI_VER_CONSTS:
        return CI_VER_CONSTS[word]
    if word in CI_VER_FUNCS:
        return CI_VER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CI_VER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CI_VER_TOKEN.sub(_ci_ver_replace, text)
