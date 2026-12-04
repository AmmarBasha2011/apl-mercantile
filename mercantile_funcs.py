"""مولّد تلقائياً — مكتبة mercantile لـ APL.

مكتبة mercantile للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mercantile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MERCANTILE_FUNCS = {
    "ميركانتيل_بارينت": "mercantile.parent",
    "ميركانتيل_بارينت_تيل_خطأ": "mercantile.ParentTileError",
    "ميركانتيل_باوندس": "mercantile.bounds",
    "ميركانتيل_باوندينج_تيل": "mercantile.bounding_tile",
    "ميركانتيل_بوكس": "mercantile.Bbox",
    "ميركانتيل_ترونكات_لنجلات": "mercantile.truncate_lnglat",
    "ميركانتيل_تشيلدرين": "mercantile.children",
    "ميركانتيل_تيل": "mercantile.Tile",
    "ميركانتيل_تيل_2": "mercantile.tile",
    "ميركانتيل_تيل_ارج_بارسينج_خطأ": "mercantile.TileArgParsingError",
    "ميركانتيل_تيل_خطأ": "mercantile.TileError",
    "ميركانتيل_تيليس": "mercantile.tiles",
    "ميركانتيل_جيوجسون_باوندس": "mercantile.geojson_bounds",
    "ميركانتيل_رشيفت": "mercantile.rshift",
    "ميركانتيل_سكريبتس_تكرار_أسطر": "mercantile.scripts.iter_lines",
    "ميركانتيل_سكريبتس_كونفيجور_تسجيل": "mercantile.scripts.configure_logging",
    "ميركانتيل_سكريبتس_نورماليز_ينبوت": "mercantile.scripts.normalize_input",
    "ميركانتيل_سيمبليفي": "mercantile.simplify",
    "ميركانتيل_فيتور": "mercantile.feature",
    "ميركانتيل_كسي": "mercantile.xy",
    "ميركانتيل_كسي_باوندس": "mercantile.xy_bounds",
    "ميركانتيل_كواد_مفتاح_خطأ": "mercantile.QuadKeyError",
    "ميركانتيل_كوادكي": "mercantile.quadkey",
    "ميركانتيل_كوادكي_إلى_تيل": "mercantile.quadkey_to_tile",
    "ميركانتيل_لنج_لات": "mercantile.LngLat",
    "ميركانتيل_لنج_لات_بوكس": "mercantile.LngLatBbox",
    "ميركانتيل_لنجلات": "mercantile.lnglat",
    "ميركانتيل_ميركانتيل_خطأ": "mercantile.MercantileError",
    "ميركانتيل_نيغبورس": "mercantile.neighbors",
    "ميركانتيل_ول": "mercantile.ul",
    "ميركانتيل_ينفاليد_زوم_خطأ": "mercantile.InvalidZoomError",
    "ميركانتيل_ينفاليد_لاتيتود_خطأ": "mercantile.InvalidLatitudeError",
}

MERCANTILE_CONSTS = {
    "ميركانتيل_CE": "mercantile.CE",
    "ميركانتيل_LL_يبسيلون": "mercantile.LL_EPSILON",
    "ميركانتيل_R2D": "mercantile.R2D",
    "ميركانتيل_RE": "mercantile.RE",
    "ميركانتيل_سكريبتس_RS": "mercantile.scripts.RS",
    "ميركانتيل_يبسيلون": "mercantile.EPSILON",
}

IMPORT_MODULES = ['mercantile', 'mercantile.scripts']
IMPORT_CHECK = r"(?<![\w.])(?:mercantile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MERCANTILE_HELP = [
    "# mercantile - مكتبة mercantile للغة APL",
]

_MERCANTILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mercantile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MERCANTILE_CONSTS:
        return MERCANTILE_CONSTS[word]
    if word in MERCANTILE_FUNCS:
        return MERCANTILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MERCANTILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MERCANTILE_TOKEN.sub(_mercantile_replace, text)
