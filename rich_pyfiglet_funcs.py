"""مولّد تلقائياً — مكتبة rich_pyfiglet لـ APL.

مكتبة rich_pyfiglet للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rich_pyfiglet، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RICH_PYFIGLET_FUNCS = {
    "ريتش_فيجليت_ديمو_انيماتيونس_ديمو": "rich_pyfiglet.demo.animations_demo",
    "ريتش_فيجليت_ديمو_اوترو": "rich_pyfiglet.demo.outro",
    "ريتش_فيجليت_ديمو_باوس": "rich_pyfiglet.demo.pause",
    "ريتش_فيجليت_ديمو_براكتيكال_ديمو": "rich_pyfiglet.demo.practical_demo",
    "ريتش_فيجليت_ديمو_برينت_كود": "rich_pyfiglet.demo.print_code",
    "ريتش_فيجليت_ديمو_بورديرس_ديمو": "rich_pyfiglet.demo.borders_demo",
    "ريتش_فيجليت_ديمو_جرادينتس_ديمو": "rich_pyfiglet.demo.gradients_demo",
    "ريتش_فيجليت_ديمو_سيكتيون": "rich_pyfiglet.demo.section",
    "ريتش_فيجليت_ديمو_شغّل": "rich_pyfiglet.demo.run",
    "ريتش_فيجليت_ديمو_فونتس_ديمو": "rich_pyfiglet.demo.fonts_demo",
    "ريتش_فيجليت_ديمو_مولتيكولور_ديمو": "rich_pyfiglet.demo.multicolor_demo",
    "ريتش_فيجليت_ديمو_ينترو": "rich_pyfiglet.demo.intro",
    "ريتش_فيجليت_ريتش_فيجليت_ريتش_فيجليت": "rich_pyfiglet.rich_figlet.RichFiglet",
    "ريتش_فيجليت_ريتش_فيجليت_ريتش_فيجليت_بارس_كولور": "rich_pyfiglet.rich_figlet.RichFiglet.parse_color",
    "ريتش_فيجليت_ريتش_فيجليت_ريتش_فيجليت_جلب_تيرمينال_ويدث": "rich_pyfiglet.rich_figlet.RichFiglet.get_terminal_width",
    "ريتش_فيجليت_ريتش_فيجليت_ريتش_فيجليت_ماك_جرادينت": "rich_pyfiglet.rich_figlet.RichFiglet.make_gradient",
    "ريتش_فيجليت_كلي_افتراضي_ريتش_جمّع": "rich_pyfiglet.cli.DefaultRichGroup",
    "ريتش_فيجليت_كلي_افتراضي_ريتش_جمّع_بارس_ارجس": "rich_pyfiglet.cli.DefaultRichGroup.parse_args",
    "ريتش_فيجليت_كلي_افتراضي_ريتش_جمّع_ريسولف_كوماند": "rich_pyfiglet.cli.DefaultRichGroup.resolve_command",
}

RICH_PYFIGLET_CONSTS = {
}

IMPORT_MODULES = ['rich_pyfiglet', 'rich_pyfiglet.cli', 'rich_pyfiglet.demo', 'rich_pyfiglet.rich_figlet']
IMPORT_CHECK = r"(?<![\w.])(?:rich_pyfiglet)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RICH_PYFIGLET_HELP = [
    "# rich_pyfiglet - مكتبة rich_pyfiglet للغة APL",
]

_RICH_PYFIGLET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rich_pyfiglet_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RICH_PYFIGLET_CONSTS:
        return RICH_PYFIGLET_CONSTS[word]
    if word in RICH_PYFIGLET_FUNCS:
        return RICH_PYFIGLET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RICH_PYFIGLET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RICH_PYFIGLET_TOKEN.sub(_rich_pyfiglet_replace, text)
