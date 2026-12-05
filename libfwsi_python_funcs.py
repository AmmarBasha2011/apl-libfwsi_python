"""مولّد تلقائياً — مكتبة libfwsi_python لـ APL.

مكتبة pyfwsi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyfwsi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIBFWSI_PYTHON_FUNCS = {
    "بيفوسي_جلب_فيرسيون": "pyfwsi.get_version",
    "بيفوسي_روت_فولدير": "pyfwsi.root_folder",
    "بيفوسي_روت_فولدير_جلب_شيل_فولدير_يدينتيفير": "pyfwsi.root_folder.get_shell_folder_identifier",
    "بيفوسي_عناصر": "pyfwsi.items",
    "بيفوسي_عنصر": "pyfwsi.item",
    "بيفوسي_عنصر_انسخ_فروم_بيت_تدفق": "pyfwsi.item.copy_from_byte_stream",
    "بيفوسي_عنصر_جلب_بيانات_حجم": "pyfwsi.item.get_data_size",
    "بيفوسي_عنصر_جلب_ديليجات_فولدير_يدينتيفير": "pyfwsi.item.get_delegate_folder_identifier",
    "بيفوسي_عنصر_جلب_رقم_من_يكستينسيون_بلوكس": "pyfwsi.item.get_number_of_extension_blocks",
    "بيفوسي_عنصر_جلب_كلاس_نوع": "pyfwsi.item.get_class_type",
    "بيفوسي_عنصر_جلب_يكستينسيون_بلوك": "pyfwsi.item.get_extension_block",
    "بيفوسي_عنصر_قائمة": "pyfwsi.item_list",
    "بيفوسي_عنصر_قائمة_انسخ_فروم_بيت_تدفق": "pyfwsi.item_list.copy_from_byte_stream",
    "بيفوسي_عنصر_قائمة_جلب_رقم_من_عناصر": "pyfwsi.item_list.get_number_of_items",
    "بيفوسي_عنصر_قائمة_جلب_عنصر": "pyfwsi.item_list.get_item",
    "بيفوسي_فولوم": "pyfwsi.volume",
    "بيفوسي_فولوم_جلب_اسم": "pyfwsi.volume.get_name",
    "بيفوسي_فولوم_جلب_شيل_فولدير_يدينتيفير": "pyfwsi.volume.get_shell_folder_identifier",
    "بيفوسي_فولوم_جلب_يدينتيفير": "pyfwsi.volume.get_identifier",
    "بيفوسي_كومبريسيد_فولدير": "pyfwsi.compressed_folder",
    "بيفوسي_كومبريسيد_فولدير_جلب_اسم": "pyfwsi.compressed_folder.get_name",
    "بيفوسي_كونترول_بانيل_عنصر": "pyfwsi.control_panel_item",
    "بيفوسي_كونترول_بانيل_عنصر_جلب_يدينتيفير": "pyfwsi.control_panel_item.get_identifier",
    "بيفوسي_كونترول_بانيل_كاتيجوري": "pyfwsi.control_panel_category",
    "بيفوسي_كونترول_بانيل_كاتيجوري_جلب_يدينتيفير": "pyfwsi.control_panel_category.get_identifier",
    "بيفوسي_ملف_ينتري": "pyfwsi.file_entry",
    "بيفوسي_ملف_ينتري_جلب_اسم": "pyfwsi.file_entry.get_name",
    "بيفوسي_ملف_ينتري_جلب_ملف_اتريبوت_أعلام": "pyfwsi.file_entry.get_file_attribute_flags",
    "بيفوسي_ملف_ينتري_جلب_ملف_حجم": "pyfwsi.file_entry.get_file_size",
    "بيفوسي_ملف_ينتري_جلب_موديفيكاتيون_وقت": "pyfwsi.file_entry.get_modification_time",
    "بيفوسي_ملف_ينتري_جلب_موديفيكاتيون_وقت_اس_ينتيجير": "pyfwsi.file_entry.get_modification_time_as_integer",
    "بيفوسي_ملف_ينتري_يكستينسيون": "pyfwsi.file_entry_extension",
    "بيفوسي_ملف_ينتري_يكستينسيون_جلب_اكسيس_وقت": "pyfwsi.file_entry_extension.get_access_time",
    "بيفوسي_ملف_ينتري_يكستينسيون_جلب_اكسيس_وقت_اس_ينتيجير": "pyfwsi.file_entry_extension.get_access_time_as_integer",
    "بيفوسي_ملف_ينتري_يكستينسيون_جلب_كريتيون_وقت": "pyfwsi.file_entry_extension.get_creation_time",
    "بيفوسي_ملف_ينتري_يكستينسيون_جلب_كريتيون_وقت_اس_ينتيجير": "pyfwsi.file_entry_extension.get_creation_time_as_integer",
    "بيفوسي_ملف_ينتري_يكستينسيون_جلب_لوكاليزيد_اسم": "pyfwsi.file_entry_extension.get_localized_name",
    "بيفوسي_ملف_ينتري_يكستينسيون_جلب_لونج_اسم": "pyfwsi.file_entry_extension.get_long_name",
    "بيفوسي_ملف_ينتري_يكستينسيون_جلب_ملف_ريفيرينك": "pyfwsi.file_entry_extension.get_file_reference",
    "بيفوسي_نيتورك_لوكاتيون": "pyfwsi.network_location",
    "بيفوسي_نيتورك_لوكاتيون_جلب_ديسكريبتيون": "pyfwsi.network_location.get_description",
    "بيفوسي_نيتورك_لوكاتيون_جلب_كومينتس": "pyfwsi.network_location.get_comments",
    "بيفوسي_نيتورك_لوكاتيون_جلب_لوكاتيون": "pyfwsi.network_location.get_location",
    "بيفوسي_وسيرس_بروبيرتي_عرض": "pyfwsi.users_property_view",
    "بيفوسي_وسيرس_بروبيرتي_عرض_جلب_بروبيرتي_ستور_بيانات": "pyfwsi.users_property_view.get_property_store_data",
    "بيفوسي_وسيرس_بروبيرتي_عرض_جلب_كنون_فولدير_يدينتيفير": "pyfwsi.users_property_view.get_known_folder_identifier",
    "بيفوسي_يكستينسيون_بلوك": "pyfwsi.extension_block",
    "بيفوسي_يكستينسيون_بلوك_جلب_بيانات_حجم": "pyfwsi.extension_block.get_data_size",
    "بيفوسي_يكستينسيون_بلوك_جلب_سيجناتور": "pyfwsi.extension_block.get_signature",
    "بيفوسي_يكستينسيون_بلوكس": "pyfwsi.extension_blocks",
}

LIBFWSI_PYTHON_CONSTS = {
}

IMPORT_MODULES = ['pyfwsi']
IMPORT_CHECK = r"(?<![\w.])(?:pyfwsi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIBFWSI_PYTHON_HELP = [
    "# libfwsi_python - مكتبة pyfwsi للغة APL",
]

_LIBFWSI_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _libfwsi_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIBFWSI_PYTHON_CONSTS:
        return LIBFWSI_PYTHON_CONSTS[word]
    if word in LIBFWSI_PYTHON_FUNCS:
        return LIBFWSI_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIBFWSI_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIBFWSI_PYTHON_TOKEN.sub(_libfwsi_python_replace, text)
