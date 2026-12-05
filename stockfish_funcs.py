"""مولّد تلقائياً — مكتبة stockfish لـ APL.

مكتبة stockfish للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stockfish، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STOCKFISH_FUNCS = {
    "ستوكفيش_أنواع_ستوكفيش_استثناء": "stockfish.types.StockfishException",
    "ستوكفيش_أنواع_ستوكفيش_باراميتيرس": "stockfish.types.StockfishParameters",
    "ستوكفيش_أنواع_ستوكفيش_باراميتيرس_إلى_قاموس": "stockfish.types.StockfishParameters.to_dict",
    "ستوكفيش_أنواع_ستوكفيش_باراميتيرس_حدّث": "stockfish.types.StockfishParameters.update",
    "ستوكفيش_أنواع_ستوكفيش_فيرسيون": "stockfish.types.StockfishVersion",
    "ستوكفيش_أنواع_موف_يفالواتيون": "stockfish.types.MoveEvaluation",
    "ستوكفيش_أنواع_موف_يفالواتيون_إلى_قاموس": "stockfish.types.MoveEvaluation.to_dict",
    "ستوكفيش_موديلس_ستوكفيش": "stockfish.models.Stockfish",
    "ستوكفيش_موديلس_ستوكفيش_بينتشمارك": "stockfish.models.Stockfish.benchmark",
    "ستوكفيش_موديلس_ستوكفيش_جلب_باراميتيرس": "stockfish.models.Stockfish.get_parameters",
    "ستوكفيش_موديلس_ستوكفيش_جلب_بورد_فيسوال": "stockfish.models.Stockfish.get_board_visual",
    "ستوكفيش_موديلس_ستوكفيش_جلب_بيرفت": "stockfish.models.Stockfish.get_perft",
    "ستوكفيش_موديلس_ستوكفيش_جلب_بيست_موف": "stockfish.models.Stockfish.get_best_move",
    "ستوكفيش_موديلس_ستوكفيش_جلب_بيست_موف_وقت": "stockfish.models.Stockfish.get_best_move_time",
    "ستوكفيش_موديلس_ستوكفيش_جلب_توب_موفيس": "stockfish.models.Stockfish.get_top_moves",
    "ستوكفيش_موديلس_ستوكفيش_جلب_تورن_بيرسبيكتيف": "stockfish.models.Stockfish.get_turn_perspective",
    "ستوكفيش_موديلس_ستوكفيش_جلب_ديبث": "stockfish.models.Stockfish.get_depth",
    "ستوكفيش_موديلس_ستوكفيش_جلب_ستاتيك_يفال": "stockfish.models.Stockfish.get_static_eval",
    "ستوكفيش_موديلس_ستوكفيش_جلب_ستوكفيش_باتش_فيرسيون": "stockfish.models.Stockfish.get_stockfish_patch_version",
    "ستوكفيش_موديلس_ستوكفيش_جلب_ستوكفيش_شا_فيرسيون": "stockfish.models.Stockfish.get_stockfish_sha_version",
    "ستوكفيش_موديلس_ستوكفيش_جلب_ستوكفيش_ماجور_فيرسيون": "stockfish.models.Stockfish.get_stockfish_major_version",
    "ستوكفيش_موديلس_ستوكفيش_جلب_ستوكفيش_ماجور_مينور_فيرسيون": "stockfish.models.Stockfish.get_stockfish_major_minor_version",
    "ستوكفيش_موديلس_ستوكفيش_جلب_ستوكفيش_مينور_فيرسيون": "stockfish.models.Stockfish.get_stockfish_minor_version",
    "ستوكفيش_موديلس_ستوكفيش_جلب_فين_بوسيتيون": "stockfish.models.Stockfish.get_fen_position",
    "ستوكفيش_موديلس_ستوكفيش_جلب_نوم_نوديس": "stockfish.models.Stockfish.get_num_nodes",
    "ستوكفيش_موديلس_ستوكفيش_جلب_ودل_إحصاءات": "stockfish.models.Stockfish.get_wdl_stats",
    "ستوكفيش_موديلس_ستوكفيش_جلب_وهات_هل_عند_سكوار": "stockfish.models.Stockfish.get_what_is_on_square",
    "ستوكفيش_موديلس_ستوكفيش_جلب_يفالواتيون": "stockfish.models.Stockfish.get_evaluation",
    "ستوكفيش_موديلس_ستوكفيش_جلب_ينجين_باراميتيرس": "stockfish.models.Stockfish.get_engine_parameters",
    "ستوكفيش_موديلس_ستوكفيش_حدّث_ينجين_باراميتيرس": "stockfish.models.Stockfish.update_engine_parameters",
    "ستوكفيش_موديلس_ستوكفيش_دويس_كورينت_ينجين_فيرسيون_هاف_ودل_خيار": "stockfish.models.Stockfish.does_current_engine_version_have_wdl_option",
    "ستوكفيش_موديلس_ستوكفيش_راو_ستوكفيش_اوتبوت": "stockfish.models.Stockfish.raw_stockfish_output",
    "ستوكفيش_موديلس_ستوكفيش_ريسوم_فول_سترينجث": "stockfish.models.Stockfish.resume_full_strength",
    "ستوكفيش_موديلس_ستوكفيش_ريسيت_ينجين_باراميتيرس": "stockfish.models.Stockfish.reset_engine_parameters",
    "ستوكفيش_موديلس_ستوكفيش_سيند_كويت_كوماند": "stockfish.models.Stockfish.send_quit_command",
    "ستوكفيش_موديلس_ستوكفيش_سيند_وسينيوجام_كوماند": "stockfish.models.Stockfish.send_ucinewgame_command",
    "ستوكفيش_موديلس_ستوكفيش_ضبط_تورن_بيرسبيكتيف": "stockfish.models.Stockfish.set_turn_perspective",
    "ستوكفيش_موديلس_ستوكفيش_ضبط_ديبث": "stockfish.models.Stockfish.set_depth",
    "ستوكفيش_موديلس_ستوكفيش_ضبط_ديبوج_عرض": "stockfish.models.Stockfish.set_debug_view",
    "ستوكفيش_موديلس_ستوكفيش_ضبط_سكيل_ليفيل": "stockfish.models.Stockfish.set_skill_level",
    "ستوكفيش_موديلس_ستوكفيش_ضبط_فين_بوسيتيون": "stockfish.models.Stockfish.set_fen_position",
    "ستوكفيش_موديلس_ستوكفيش_ضبط_نوم_نوديس": "stockfish.models.Stockfish.set_num_nodes",
    "ستوكفيش_موديلس_ستوكفيش_ضبط_يلو_راتينج": "stockfish.models.Stockfish.set_elo_rating",
    "ستوكفيش_موديلس_ستوكفيش_فليب": "stockfish.models.Stockfish.flip",
    "ستوكفيش_موديلس_ستوكفيش_ماك_موفيس_فروم_بدء": "stockfish.models.Stockfish.make_moves_from_start",
    "ستوكفيش_موديلس_ستوكفيش_ماك_موفيس_فروم_كورينت_بوسيتيون": "stockfish.models.Stockfish.make_moves_from_current_position",
    "ستوكفيش_موديلس_ستوكفيش_معلومات": "stockfish.models.Stockfish.info",
    "ستوكفيش_موديلس_ستوكفيش_هل_ديفيلوبمينت_بويلد_من_ينجين": "stockfish.models.Stockfish.is_development_build_of_engine",
    "ستوكفيش_موديلس_ستوكفيش_هل_فين_فاليد": "stockfish.models.Stockfish.is_fen_valid",
    "ستوكفيش_موديلس_ستوكفيش_هل_موف_ليجال": "stockfish.models.Stockfish.is_move_legal",
    "ستوكفيش_موديلس_ستوكفيش_ويل_موف_بي_ا_كابتور": "stockfish.models.Stockfish.will_move_be_a_capture",
}

STOCKFISH_CONSTS = {
}

IMPORT_MODULES = ['stockfish', 'stockfish.models', 'stockfish.types']
IMPORT_CHECK = r"(?<![\w.])(?:stockfish)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STOCKFISH_HELP = [
    "# stockfish - مكتبة stockfish للغة APL",
]

_STOCKFISH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stockfish_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STOCKFISH_CONSTS:
        return STOCKFISH_CONSTS[word]
    if word in STOCKFISH_FUNCS:
        return STOCKFISH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STOCKFISH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STOCKFISH_TOKEN.sub(_stockfish_replace, text)
