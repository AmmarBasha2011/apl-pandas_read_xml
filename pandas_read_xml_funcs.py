"""مولّد تلقائياً — مكتبة pandas_read_xml لـ APL.

مكتبة pandas_read_xml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pandas_read_xml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PANDAS_READ_XML_FUNCS = {
    "بانداس_اقرأ_كسمل_اقرأ_كسمل": "pandas_read_xml.read_xml",
    "بانداس_اقرأ_كسمل_اقرأ_كسمل_اس_داتافرام": "pandas_read_xml.read_xml_as_dataframe",
    "بانداس_اقرأ_كسمل_اقرأ_كسمل_فروم_مسار": "pandas_read_xml.read_xml_from_path",
    "بانداس_اقرأ_كسمل_اقرأ_كسمل_فروم_ورل": "pandas_read_xml.read_xml_from_url",
    "بانداس_اقرأ_كسمل_اقرأ_كسمل_فيليس_ين_اضمم_اس_داتافرام": "pandas_read_xml.read_xml_files_in_zip_as_dataframe",
    "بانداس_اقرأ_كسمل_اقرأ_كسمل_فيليس_ين_داوبل_اضمم_اس_داتافرام": "pandas_read_xml.read_xml_files_in_double_zip_as_dataframe",
    "بانداس_اقرأ_كسمل_اقرأ_كسمل_ين_اضمم": "pandas_read_xml.read_xml_in_zip",
    "بانداس_اقرأ_كسمل_اكتيون_ريكومينديد": "pandas_read_xml.action_recommended",
    "بانداس_اقرأ_كسمل_اكتيون_ريكويريد": "pandas_read_xml.action_required",
    "بانداس_اقرأ_كسمل_اوتو_سطّح": "pandas_read_xml.auto_flatten",
    "بانداس_اقرأ_كسمل_اوتو_سيبارات_تابليس": "pandas_read_xml.auto_separate_tables",
    "بانداس_اقرأ_كسمل_جلب_إلى_روت_ين_قاموس": "pandas_read_xml.get_to_root_in_dict",
    "بانداس_اقرأ_كسمل_جلب_اضمم_ملف_فروم_مسار": "pandas_read_xml.get_zip_file_from_path",
    "بانداس_اقرأ_كسمل_جلب_اضمم_ملف_فروم_ورل": "pandas_read_xml.get_zip_file_from_url",
    "بانداس_اقرأ_كسمل_جلب_اضمم_ين_اضمم": "pandas_read_xml.get_zip_in_zip",
    "بانداس_اقرأ_كسمل_جلب_فيليس_قائمة_ين_اضمم": "pandas_read_xml.get_files_list_in_zip",
    "بانداس_اقرأ_كسمل_دو_نوثينج": "pandas_read_xml.do_nothing",
    "بانداس_اقرأ_كسمل_ديتيرمين_سطّح_اكتيون_فور_كولومن": "pandas_read_xml.determine_flatten_action_for_column",
    "بانداس_اقرأ_كسمل_سطّح": "pandas_read_xml.flatten",
    "بانداس_اقرأ_كسمل_فولي_سطّح": "pandas_read_xml.fully_flatten",
    "بانداس_اقرأ_كسمل_قائمة_سيبارات_تابليس": "pandas_read_xml.list_separate_tables",
    "بانداس_اقرأ_كسمل_ميكسيد_نورماليس": "pandas_read_xml.mixed_normalise",
    "بانداس_اقرأ_كسمل_ميكسيد_يكسبلود": "pandas_read_xml.mixed_explode",
    "بانداس_اقرأ_كسمل_نورماليس": "pandas_read_xml.normalise",
    "بانداس_اقرأ_كسمل_يكسبلود": "pandas_read_xml.explode",
}

PANDAS_READ_XML_CONSTS = {
}

IMPORT_MODULES = ['pandas_read_xml']
IMPORT_CHECK = r"(?<![\w.])(?:pandas_read_xml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PANDAS_READ_XML_HELP = [
    "# pandas_read_xml - مكتبة pandas_read_xml للغة APL",
]

_PANDAS_READ_XML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pandas_read_xml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PANDAS_READ_XML_CONSTS:
        return PANDAS_READ_XML_CONSTS[word]
    if word in PANDAS_READ_XML_FUNCS:
        return PANDAS_READ_XML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PANDAS_READ_XML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PANDAS_READ_XML_TOKEN.sub(_pandas_read_xml_replace, text)
