"""مولّد تلقائياً — مكتبة ddsketch لـ APL.

مكتبة ddsketch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ddsketch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DDSKETCH_FUNCS = {
    "دسكيتش_ب_بروتو_DD_سكيتش_بروتو": "ddsketch.pb.proto.DDSketchProto",
    "دسكيتش_ب_بروتو_DD_سكيتش_بروتو_إلى_بروتو": "ddsketch.pb.proto.DDSketchProto.to_proto",
    "دسكيتش_ب_بروتو_DD_سكيتش_بروتو_فروم_بروتو": "ddsketch.pb.proto.DDSketchProto.from_proto",
    "دسكيتش_ب_بروتو_ستور_بروتو": "ddsketch.pb.proto.StoreProto",
    "دسكيتش_ب_بروتو_ستور_بروتو_إلى_بروتو": "ddsketch.pb.proto.StoreProto.to_proto",
    "دسكيتش_ب_بروتو_ستور_بروتو_فروم_بروتو": "ddsketch.pb.proto.StoreProto.from_proto",
    "دسكيتش_ب_بروتو_مفتاح_مابينج_بروتو": "ddsketch.pb.proto.KeyMappingProto",
    "دسكيتش_ب_بروتو_مفتاح_مابينج_بروتو_إلى_بروتو": "ddsketch.pb.proto.KeyMappingProto.to_proto",
    "دسكيتش_ب_بروتو_مفتاح_مابينج_بروتو_فروم_بروتو": "ddsketch.pb.proto.KeyMappingProto.from_proto",
    "دسكيتش_دسكيتش_DD_سكيتش": "ddsketch.ddsketch.DDSketch",
    "دسكيتش_دسكيتش_أساس_DD_سكيتش": "ddsketch.ddsketch.BaseDDSketch",
    "دسكيتش_دسكيتش_أساس_DD_سكيتش_أضف": "ddsketch.ddsketch.BaseDDSketch.add",
    "دسكيتش_دسكيتش_أساس_DD_سكيتش_جلب_كوانتيل_قيمة": "ddsketch.ddsketch.BaseDDSketch.get_quantile_value",
    "دسكيتش_دسكيتش_أساس_DD_سكيتش_ميرج": "ddsketch.ddsketch.BaseDDSketch.merge",
    "دسكيتش_دسكيتش_سجل_كولابسينج_لويست_دينس_DD_سكيتش": "ddsketch.ddsketch.LogCollapsingLowestDenseDDSketch",
    "دسكيتش_دسكيتش_سجل_كولابسينج_هيغيست_دينس_DD_سكيتش": "ddsketch.ddsketch.LogCollapsingHighestDenseDDSketch",
    "دسكيتش_ستور_دينس_ستور": "ddsketch.store.DenseStore",
    "دسكيتش_ستور_دينس_ستور_أضف": "ddsketch.store.DenseStore.add",
    "دسكيتش_ستور_دينس_ستور_انسخ": "ddsketch.store.DenseStore.copy",
    "دسكيتش_ستور_دينس_ستور_طول": "ddsketch.store.DenseStore.length",
    "دسكيتش_ستور_دينس_ستور_مفتاح_عند_رانك": "ddsketch.store.DenseStore.key_at_rank",
    "دسكيتش_ستور_دينس_ستور_ميرج": "ddsketch.store.DenseStore.merge",
    "دسكيتش_ستور_ستور": "ddsketch.store.Store",
    "دسكيتش_ستور_ستور_أضف": "ddsketch.store.Store.add",
    "دسكيتش_ستور_ستور_انسخ": "ddsketch.store.Store.copy",
    "دسكيتش_ستور_ستور_طول": "ddsketch.store.Store.length",
    "دسكيتش_ستور_ستور_مفتاح_عند_رانك": "ddsketch.store.Store.key_at_rank",
    "دسكيتش_ستور_ستور_ميرج": "ddsketch.store.Store.merge",
    "دسكيتش_ستور_كولابسينج_لويست_دينس_ستور": "ddsketch.store.CollapsingLowestDenseStore",
    "دسكيتش_ستور_كولابسينج_لويست_دينس_ستور_انسخ": "ddsketch.store.CollapsingLowestDenseStore.copy",
    "دسكيتش_ستور_كولابسينج_لويست_دينس_ستور_ميرج": "ddsketch.store.CollapsingLowestDenseStore.merge",
    "دسكيتش_ستور_كولابسينج_هيغيست_دينس_ستور": "ddsketch.store.CollapsingHighestDenseStore",
    "دسكيتش_ستور_كولابسينج_هيغيست_دينس_ستور_انسخ": "ddsketch.store.CollapsingHighestDenseStore.copy",
    "دسكيتش_ستور_كولابسينج_هيغيست_دينس_ستور_ميرج": "ddsketch.store.CollapsingHighestDenseStore.merge",
    "دسكيتش_مابينج_كوبيكالي_ينتيربولاتيد_مابينج": "ddsketch.mapping.CubicallyInterpolatedMapping",
    "دسكيتش_مابينج_لوجاريثميك_مابينج": "ddsketch.mapping.LogarithmicMapping",
    "دسكيتش_مابينج_لينيرلي_ينتيربولاتيد_مابينج": "ddsketch.mapping.LinearlyInterpolatedMapping",
    "دسكيتش_مابينج_مفتاح_مابينج": "ddsketch.mapping.KeyMapping",
    "دسكيتش_مابينج_مفتاح_مابينج_فروم_جاما_وفسيت": "ddsketch.mapping.KeyMapping.from_gamma_offset",
    "دسكيتش_مابينج_مفتاح_مابينج_قيمة": "ddsketch.mapping.KeyMapping.value",
    "دسكيتش_مابينج_مفتاح_مابينج_مفتاح": "ddsketch.mapping.KeyMapping.key",
}

DDSKETCH_CONSTS = {
    "دسكيتش_دسكيتش_افتراضي_BIN_LIMIT": "ddsketch.ddsketch.DEFAULT_BIN_LIMIT",
    "دسكيتش_دسكيتش_افتراضي_REL_ACC": "ddsketch.ddsketch.DEFAULT_REL_ACC",
    "دسكيتش_ستور_CHUNK_SIZE": "ddsketch.store.CHUNK_SIZE",
    "دسكيتش_مابينج_كوبيكالي_ينتيربولاتيد_مابينج_A": "ddsketch.mapping.CubicallyInterpolatedMapping.A",
    "دسكيتش_مابينج_كوبيكالي_ينتيربولاتيد_مابينج_B": "ddsketch.mapping.CubicallyInterpolatedMapping.B",
    "دسكيتش_مابينج_كوبيكالي_ينتيربولاتيد_مابينج_C": "ddsketch.mapping.CubicallyInterpolatedMapping.C",
}

IMPORT_MODULES = ['ddsketch', 'ddsketch.ddsketch', 'ddsketch.mapping', 'ddsketch.pb.proto', 'ddsketch.store']
IMPORT_CHECK = r"(?<![\w.])(?:ddsketch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DDSKETCH_HELP = [
    "# ddsketch - مكتبة ddsketch للغة APL",
]

_DDSKETCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ddsketch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DDSKETCH_CONSTS:
        return DDSKETCH_CONSTS[word]
    if word in DDSKETCH_FUNCS:
        return DDSKETCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DDSKETCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DDSKETCH_TOKEN.sub(_ddsketch_replace, text)
