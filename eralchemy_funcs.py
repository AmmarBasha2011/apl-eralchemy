"""مولّد تلقائياً — مكتبة eralchemy لـ APL.

مكتبة eralchemy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية eralchemy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ERALCHEMY_FUNCS = {
    "يرالتشيمي_بارسير_احذف_كومينتس_فروم_سطر": "eralchemy.parser.remove_comments_from_line",
    "يرالتشيمي_بارسير_بارس_سطر": "eralchemy.parser.parse_line",
    "يرالتشيمي_بارسير_بارسينج_استثناء": "eralchemy.parser.ParsingException",
    "يرالتشيمي_بارسير_حدّث_موديلس": "eralchemy.parser.update_models",
    "يرالتشيمي_بارسير_دوبليكات_تابل_استثناء": "eralchemy.parser.DuplicateTableException",
    "يرالتشيمي_بارسير_دوبليكات_كولومن_استثناء": "eralchemy.parser.DuplicateColumnException",
    "يرالتشيمي_بارسير_ريلاتيون_نو_كول_استثناء": "eralchemy.parser.RelationNoColException",
    "يرالتشيمي_بارسير_سطر_مكرر_إلى_ينتيرميدياري": "eralchemy.parser.line_iterator_to_intermediary",
    "يرالتشيمي_بارسير_صفّي_أسطر_فروم_كومينتس": "eralchemy.parser.filter_lines_from_comments",
    "يرالتشيمي_بارسير_ماركدون_ملف_إلى_ينتيرميدياري": "eralchemy.parser.markdown_file_to_intermediary",
    "يرالتشيمي_بارسير_نو_كورينت_تابل_استثناء": "eralchemy.parser.NoCurrentTableException",
    "يرالتشيمي_سقلا_اسم_فور_سكالار_ريلاتيونشيب": "eralchemy.sqla.name_for_scalar_relationship",
    "يرالتشيمي_سقلا_تابل_إلى_ينتيرميدياري": "eralchemy.sqla.table_to_intermediary",
    "يرالتشيمي_سقلا_تشيك_كل_كومباوند_سام_بارينت": "eralchemy.sqla.check_all_compound_same_parent",
    "يرالتشيمي_سقلا_داتاباس_إلى_ينتيرميدياري": "eralchemy.sqla.database_to_intermediary",
    "يرالتشيمي_سقلا_ديكلاراتيف_إلى_ينتيرميدياري": "eralchemy.sqla.declarative_to_intermediary",
    "يرالتشيمي_سقلا_ريلاتيون_إلى_ينتيرميدياري": "eralchemy.sqla.relation_to_intermediary",
    "يرالتشيمي_سقلا_فورمات_اسم": "eralchemy.sqla.format_name",
    "يرالتشيمي_سقلا_فورمات_نوع": "eralchemy.sqla.format_type",
    "يرالتشيمي_سقلا_كولومن_إلى_ينتيرميدياري": "eralchemy.sqla.column_to_intermediary",
    "يرالتشيمي_سقلا_ميتاداتا_إلى_ينتيرميدياري": "eralchemy.sqla.metadata_to_intermediary",
    "يرالتشيمي_كست_دوت_توب_دون": "eralchemy.cst.dot_top_down",
    "يرالتشيمي_كست_دوت_ديجراف": "eralchemy.cst.dot_digraph",
    "يرالتشيمي_كست_دوت_ستار_بريماري": "eralchemy.cst.dot_star_primary",
    "يرالتشيمي_كست_دوت_ستار_ونديرلين": "eralchemy.cst.dot_star_underline",
    "يرالتشيمي_كست_دوت_كروفوت": "eralchemy.cst.dot_crowfoot",
    "يرالتشيمي_كست_دوت_يسار_يمين": "eralchemy.cst.dot_left_right",
    "يرالتشيمي_كست_ريسيت_إعداد": "eralchemy.cst.reset_config",
    "يرالتشيمي_موديلس_تابل": "eralchemy.models.Table",
    "يرالتشيمي_موديلس_تابل_إلى_بومل": "eralchemy.models.Table.to_puml",
    "يرالتشيمي_موديلس_تابل_إلى_دوت": "eralchemy.models.Table.to_dot",
    "يرالتشيمي_موديلس_تابل_إلى_ماركدون": "eralchemy.models.Table.to_markdown",
    "يرالتشيمي_موديلس_تابل_إلى_ميرميد": "eralchemy.models.Table.to_mermaid",
    "يرالتشيمي_موديلس_تابل_إلى_ميرميد_ير": "eralchemy.models.Table.to_mermaid_er",
    "يرالتشيمي_موديلس_تابل_ماك_فروم_طابق": "eralchemy.models.Table.make_from_match",
    "يرالتشيمي_موديلس_دراوابل": "eralchemy.models.Drawable",
    "يرالتشيمي_موديلس_دراوابل_إلى_بومل": "eralchemy.models.Drawable.to_puml",
    "يرالتشيمي_موديلس_دراوابل_إلى_دوت": "eralchemy.models.Drawable.to_dot",
    "يرالتشيمي_موديلس_دراوابل_إلى_ماركدون": "eralchemy.models.Drawable.to_markdown",
    "يرالتشيمي_موديلس_دراوابل_ماك_فروم_طابق": "eralchemy.models.Drawable.make_from_match",
    "يرالتشيمي_موديلس_ريلاتيون": "eralchemy.models.Relation",
    "يرالتشيمي_موديلس_ريلاتيون_إلى_بومل": "eralchemy.models.Relation.to_puml",
    "يرالتشيمي_موديلس_ريلاتيون_إلى_دوت": "eralchemy.models.Relation.to_dot",
    "يرالتشيمي_موديلس_ريلاتيون_إلى_ماركدون": "eralchemy.models.Relation.to_markdown",
    "يرالتشيمي_موديلس_ريلاتيون_إلى_ميرميد": "eralchemy.models.Relation.to_mermaid",
    "يرالتشيمي_موديلس_ريلاتيون_إلى_ميرميد_ير": "eralchemy.models.Relation.to_mermaid_er",
    "يرالتشيمي_موديلس_ريلاتيون_جرافيز_كارديناليتيس": "eralchemy.models.Relation.graphviz_cardinalities",
    "يرالتشيمي_موديلس_ريلاتيون_جرافيز_كرو_اروهيدس": "eralchemy.models.Relation.graphviz_crow_arrowheads",
    "يرالتشيمي_موديلس_ريلاتيون_ماك_فروم_طابق": "eralchemy.models.Relation.make_from_match",
    "يرالتشيمي_موديلس_سانيتيز_ميرميد": "eralchemy.models.sanitize_mermaid",
    "يرالتشيمي_موديلس_كولومن": "eralchemy.models.Column",
    "يرالتشيمي_موديلس_كولومن_إلى_بومل": "eralchemy.models.Column.to_puml",
    "يرالتشيمي_موديلس_كولومن_إلى_دوت": "eralchemy.models.Column.to_dot",
    "يرالتشيمي_موديلس_كولومن_إلى_ماركدون": "eralchemy.models.Column.to_markdown",
    "يرالتشيمي_موديلس_كولومن_إلى_ميرميد": "eralchemy.models.Column.to_mermaid",
    "يرالتشيمي_موديلس_كولومن_إلى_ميرميد_ير": "eralchemy.models.Column.to_mermaid_er",
    "يرالتشيمي_موديلس_كولومن_ماك_فروم_طابق": "eralchemy.models.Column.make_from_match",
    "يرالتشيمي_مين_جلب_ارجبارسير": "eralchemy.main.get_argparser",
    "يرالتشيمي_مين_جلب_اوتبوت_نمط": "eralchemy.main.get_output_mode",
    "يرالتشيمي_مين_ريندير_ير": "eralchemy.main.render_er",
    "يرالتشيمي_مين_صفّي_ريساورسيس": "eralchemy.main.filter_resources",
    "يرالتشيمي_مين_كل_إلى_ينتيرميدياري": "eralchemy.main.all_to_intermediary",
    "يرالتشيمي_مين_كلي": "eralchemy.main.cli",
    "يرالتشيمي_مين_ينتيرميدياري_إلى_بومل": "eralchemy.main.intermediary_to_puml",
    "يرالتشيمي_مين_ينتيرميدياري_إلى_دوت": "eralchemy.main.intermediary_to_dot",
    "يرالتشيمي_مين_ينتيرميدياري_إلى_ستشيما": "eralchemy.main.intermediary_to_schema",
    "يرالتشيمي_مين_ينتيرميدياري_إلى_ماركدون": "eralchemy.main.intermediary_to_markdown",
    "يرالتشيمي_مين_ينتيرميدياري_إلى_ميرميد": "eralchemy.main.intermediary_to_mermaid",
    "يرالتشيمي_مين_ينتيرميدياري_إلى_ميرميد_ير": "eralchemy.main.intermediary_to_mermaid_er",
    "يرالتشيمي_هيلبيرس_بلانتومل_كونفيرت": "eralchemy.helpers.plantuml_convert",
    "يرالتشيمي_هيلبيرس_تشيك_ارجس": "eralchemy.helpers.check_args",
    "يرالتشيمي_هيلبيرس_تشيك_ارجس_يملك_اتريبوت": "eralchemy.helpers.check_args_has_attribute",
    "يرالتشيمي_هيلبيرس_تشيك_ارجس_يملك_اتريبوتيس": "eralchemy.helpers.check_args_has_attributes",
    "يرالتشيمي_هيلبيرس_فيل": "eralchemy.helpers.fail",
    "يرالتشيمي_هيلبيرس_وريجينال_وردير_مفاتيح_أول": "eralchemy.helpers.original_order_keys_first",
}

ERALCHEMY_CONSTS = {
    "يرالتشيمي_سقلا_TYPE_تشيكينج": "eralchemy.sqla.TYPE_CHECKING",
    "يرالتشيمي_كست_DOT_FONT_TAGS": "eralchemy.cst.DOT_FONT_TAGS",
    "يرالتشيمي_كست_DOT_GRAPH_بيجينينج": "eralchemy.cst.DOT_GRAPH_BEGINNING",
    "يرالتشيمي_كست_DOT_ROW_TAGS": "eralchemy.cst.DOT_ROW_TAGS",
    "يرالتشيمي_كست_DOT_TABLE": "eralchemy.cst.DOT_TABLE",
    "يرالتشيمي_كست_ماركدون_TITLE": "eralchemy.cst.MARKDOWN_TITLE",
    "يرالتشيمي_مين_USE_بيجرافيز": "eralchemy.main.USE_PYGRAPHVIZ",
    "يرالتشيمي_مين_جرافيز_افيلابل": "eralchemy.main.GRAPHVIZ_AVAILABLE",
    "يرالتشيمي_هيلبيرس_TYPE_تشيكينج": "eralchemy.helpers.TYPE_CHECKING",
}

IMPORT_MODULES = ['eralchemy', 'eralchemy.cst', 'eralchemy.helpers', 'eralchemy.main', 'eralchemy.models', 'eralchemy.parser', 'eralchemy.sqla']
IMPORT_CHECK = r"(?<![\w.])(?:eralchemy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ERALCHEMY_HELP = [
    "# eralchemy - مكتبة eralchemy للغة APL",
]

_ERALCHEMY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _eralchemy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ERALCHEMY_CONSTS:
        return ERALCHEMY_CONSTS[word]
    if word in ERALCHEMY_FUNCS:
        return ERALCHEMY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ERALCHEMY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ERALCHEMY_TOKEN.sub(_eralchemy_replace, text)
