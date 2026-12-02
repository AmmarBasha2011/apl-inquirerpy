"""مولّد تلقائياً — مكتبة inquirerpy لـ APL.

أسئلة تفاعلية في الطرفية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية InquirerPy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INQUIRERPY_FUNCS = {
    "إنكويرر_أساس_سيمبل_أساس_سيمبل_برومبت": "InquirerPy.base.simple.BaseSimplePrompt",
    "إنكويرر_أساس_سيمبل_أساس_سيمبل_برومبت_ريجيستير_كب": "InquirerPy.base.simple.BaseSimplePrompt.register_kb",
    "إنكويرر_أساس_سيمبل_أساس_سيمبل_برومبت_يكسيكوت": "InquirerPy.base.simple.BaseSimplePrompt.execute",
    "إنكويرر_أساس_سيمبل_أساس_سيمبل_برومبت_يكسيكوت_اسينك": "InquirerPy.base.simple.BaseSimplePrompt.execute_async",
    "إنكويرر_أساس_قائمة_أساس_قائمة_برومبت": "InquirerPy.base.list.BaseListPrompt",
    "إنكويرر_أساس_كومبليكس_أساس_كومبليكس_برومبت": "InquirerPy.base.complex.BaseComplexPrompt",
    "إنكويرر_أساس_كومبليكس_أساس_كومبليكس_برومبت_ريجيستير_كب": "InquirerPy.base.complex.BaseComplexPrompt.register_kb",
    "إنكويرر_أساس_كومبليكس_فاك_دوكومينت": "InquirerPy.base.complex.FakeDocument",
    "إنكويرر_أساس_كونترول_تشويك": "InquirerPy.base.control.Choice",
    "إنكويرر_أساس_كونترول_ينكويرير_بي_UI_قائمة_كونترول": "InquirerPy.base.control.InquirerPyUIListControl",
    "إنكويرر_برومبتس_تشيكبوكس_تشيكبوكس_برومبت": "InquirerPy.prompts.checkbox.CheckboxPrompt",
    "إنكويرر_برومبتس_تشيكبوكس_ينكويرير_بي_تشيكبوكس_كونترول": "InquirerPy.prompts.checkbox.InquirerPyCheckboxControl",
    "إنكويرر_برومبتس_راوليست_راوليست_برومبت": "InquirerPy.prompts.rawlist.RawlistPrompt",
    "إنكويرر_برومبتس_راوليست_ينكويرير_بي_راوليست_كونترول": "InquirerPy.prompts.rawlist.InquirerPyRawlistControl",
    "إنكويرر_برومبتس_رقم_رقم_برومبت": "InquirerPy.prompts.number.NumberPrompt",
    "إنكويرر_برومبتس_سيكريت_سيكريت_برومبت": "InquirerPy.prompts.secret.SecretPrompt",
    "إنكويرر_برومبتس_فوزي_فوزي_برومبت": "InquirerPy.prompts.fuzzy.FuzzyPrompt",
    "إنكويرر_برومبتس_فوزي_ينكويرير_بي_فوزي_كونترول": "InquirerPy.prompts.fuzzy.InquirerPyFuzzyControl",
    "إنكويرر_برومبتس_فيليباث_ملف_مسار_برومبت": "InquirerPy.prompts.filepath.FilePathPrompt",
    "إنكويرر_برومبتس_فيليباث_ملف_مسار_كومبليتير": "InquirerPy.prompts.filepath.FilePathCompleter",
    "إنكويرر_برومبتس_فيليباث_ملف_مسار_كومبليتير_جلب_كومبليتيونس": "InquirerPy.prompts.filepath.FilePathCompleter.get_completions",
    "إنكويرر_برومبتس_قائمة_قائمة_برومبت": "InquirerPy.prompts.list.ListPrompt",
    "إنكويرر_برومبتس_قائمة_ينكويرير_بي_قائمة_كونترول": "InquirerPy.prompts.list.InquirerPyListControl",
    "إنكويرر_برومبتس_كونفيرم_كونفيرم_برومبت": "InquirerPy.prompts.confirm.ConfirmPrompt",
    "إنكويرر_برومبتس_يكسباند_يكسباند_برومبت": "InquirerPy.prompts.expand.ExpandPrompt",
    "إنكويرر_برومبتس_يكسباند_يكسباند_تشويك": "InquirerPy.prompts.expand.ExpandChoice",
    "إنكويرر_برومبتس_يكسباند_يكسباند_هيلب": "InquirerPy.prompts.expand.ExpandHelp",
    "إنكويرر_برومبتس_يكسباند_ينكويرير_بي_يكسباند_كونترول": "InquirerPy.prompts.expand.InquirerPyExpandControl",
    "إنكويرر_برومبتس_ينبوت_ينبوت_برومبت": "InquirerPy.prompts.input.InputPrompt",
    "إنكويرر_ريسولفير_برومبت": "InquirerPy.resolver.prompt",
    "إنكويرر_ريسولفير_برومبت_اسينك": "InquirerPy.resolver.prompt_async",
    "إنكويرر_سيباراتور_سيباراتور": "InquirerPy.separator.Separator",
    "إنكويرر_فاليداتور_باسورد_فاليداتور": "InquirerPy.validator.PasswordValidator",
    "إنكويرر_فاليداتور_باسورد_فاليداتور_فاليدات": "InquirerPy.validator.PasswordValidator.validate",
    "إنكويرر_فاليداتور_رقم_فاليداتور": "InquirerPy.validator.NumberValidator",
    "إنكويرر_فاليداتور_رقم_فاليداتور_فاليدات": "InquirerPy.validator.NumberValidator.validate",
    "إنكويرر_فاليداتور_مسار_فاليداتور": "InquirerPy.validator.PathValidator",
    "إنكويرر_فاليداتور_مسار_فاليداتور_فاليدات": "InquirerPy.validator.PathValidator.validate",
    "إنكويرر_فاليداتور_يمبتي_ينبوت_فاليداتور": "InquirerPy.validator.EmptyInputValidator",
    "إنكويرر_فاليداتور_يمبتي_ينبوت_فاليداتور_فاليدات": "InquirerPy.validator.EmptyInputValidator.validate",
    "إنكويرر_كونتينيرس_سبينير_سبينير_نافذة": "InquirerPy.containers.spinner.SpinnerWindow",
    "إنكويرر_كونتينيرس_سبينير_سبينير_نافذة_بدء": "InquirerPy.containers.spinner.SpinnerWindow.start",
    "إنكويرر_كونتينيرس_سبينير_سبينيرس": "InquirerPy.containers.spinner.SPINNERS",
    "إنكويرر_كونتينيرس_فاليداتيون_فاليداتيون_عشري": "InquirerPy.containers.validation.ValidationFloat",
    "إنكويرر_كونتينيرس_فاليداتيون_فاليداتيون_نافذة": "InquirerPy.containers.validation.ValidationWindow",
    "إنكويرر_كونتينيرس_ميساج_ميساج_نافذة": "InquirerPy.containers.message.MessageWindow",
    "إنكويرر_كونتينيرس_ينستروكتيون_ينستروكتيون_نافذة": "InquirerPy.containers.instruction.InstructionWindow",
    "إنكويرر_وتيلس_باتشيد_برينت": "InquirerPy.utils.patched_print",
    "إنكويرر_وتيلس_جلب_ستيل": "InquirerPy.utils.get_style",
    "إنكويرر_وتيلس_كالكولات_هيغت": "InquirerPy.utils.calculate_height",
    "إنكويرر_وتيلس_كولور_برينت": "InquirerPy.utils.color_print",
    "إنكويرر_وتيلس_ينكويرير_بي_ستيل": "InquirerPy.utils.InquirerPyStyle",
    "إنكويرر_يكسيبتيونس_ريكويريد_مفتاح_نوت_فاوند": "InquirerPy.exceptions.RequiredKeyNotFound",
    "إنكويرر_يكسيبتيونس_ينفاليد_ارجومينت": "InquirerPy.exceptions.InvalidArgument",
}

INQUIRERPY_CONSTS = {
    "إنكويرر_أساس_سيمبل_TYPE_تشيكينج": "InquirerPy.base.simple.TYPE_CHECKING",
    "إنكويرر_أساس_سيمبل_ينكويريربي_كيبورد_ينتيروبت": "InquirerPy.base.simple.INQUIRERPY_KEYBOARD_INTERRUPT",
    "إنكويرر_أساس_كومبليكس_ينكويريربي_كيبورد_ينتيروبت": "InquirerPy.base.complex.INQUIRERPY_KEYBOARD_INTERRUPT",
    "إنكويرر_برومبتس_تشيكبوكس_ينكويريربي_EMPTY_سيركل_تسلسل": "InquirerPy.prompts.checkbox.INQUIRERPY_EMPTY_CIRCLE_SEQUENCE",
    "إنكويرر_برومبتس_تشيكبوكس_ينكويريربي_FILL_سيركل_تسلسل": "InquirerPy.prompts.checkbox.INQUIRERPY_FILL_CIRCLE_SEQUENCE",
    "إنكويرر_برومبتس_تشيكبوكس_ينكويريربي_بوينتير_تسلسل": "InquirerPy.prompts.checkbox.INQUIRERPY_POINTER_SEQUENCE",
    "إنكويرر_برومبتس_راوليست_ينكويريربي_بوينتير_تسلسل": "InquirerPy.prompts.rawlist.INQUIRERPY_POINTER_SEQUENCE",
    "إنكويرر_برومبتس_رقم_TYPE_تشيكينج": "InquirerPy.prompts.number.TYPE_CHECKING",
    "إنكويرر_برومبتس_رقم_ينكويريربي_QMARK_تسلسل": "InquirerPy.prompts.number.INQUIRERPY_QMARK_SEQUENCE",
    "إنكويرر_برومبتس_سيكريت_TYPE_تشيكينج": "InquirerPy.prompts.secret.TYPE_CHECKING",
    "إنكويرر_برومبتس_فوزي_TYPE_تشيكينج": "InquirerPy.prompts.fuzzy.TYPE_CHECKING",
    "إنكويرر_برومبتس_فوزي_ينكويريربي_بوينتير_تسلسل": "InquirerPy.prompts.fuzzy.INQUIRERPY_POINTER_SEQUENCE",
    "إنكويرر_برومبتس_فيليباث_TYPE_تشيكينج": "InquirerPy.prompts.filepath.TYPE_CHECKING",
    "إنكويرر_برومبتس_قائمة_TYPE_تشيكينج": "InquirerPy.prompts.list.TYPE_CHECKING",
    "إنكويرر_برومبتس_قائمة_ينكويريربي_بوينتير_تسلسل": "InquirerPy.prompts.list.INQUIRERPY_POINTER_SEQUENCE",
    "إنكويرر_برومبتس_كونفيرم_TYPE_تشيكينج": "InquirerPy.prompts.confirm.TYPE_CHECKING",
    "إنكويرر_برومبتس_يكسباند_ينكويريربي_بوينتير_تسلسل": "InquirerPy.prompts.expand.INQUIRERPY_POINTER_SEQUENCE",
    "إنكويرر_برومبتس_ينبوت_TYPE_تشيكينج": "InquirerPy.prompts.input.TYPE_CHECKING",
    "إنكويرر_برومبتس_ينبوت_ينكويريربي_بوينتير_تسلسل": "InquirerPy.prompts.input.INQUIRERPY_POINTER_SEQUENCE",
    "إنكويرر_كونتينيرس_سبينير_TYPE_تشيكينج": "InquirerPy.containers.spinner.TYPE_CHECKING",
    "إنكويرر_كونتينيرس_ميساج_TYPE_تشيكينج": "InquirerPy.containers.message.TYPE_CHECKING",
    "إنكويرر_كونتينيرس_ينستروكتيون_TYPE_تشيكينج": "InquirerPy.containers.instruction.TYPE_CHECKING",
    "إنكويرر_وتيلس_TYPE_تشيكينج": "InquirerPy.utils.TYPE_CHECKING",
    "إنكويرر_ينوم_ينكويريربي_EMPTY_سيركل_تسلسل": "InquirerPy.enum.INQUIRERPY_EMPTY_CIRCLE_SEQUENCE",
    "إنكويرر_ينوم_ينكويريربي_FILL_سيركل_تسلسل": "InquirerPy.enum.INQUIRERPY_FILL_CIRCLE_SEQUENCE",
    "إنكويرر_ينوم_ينكويريربي_QMARK_تسلسل": "InquirerPy.enum.INQUIRERPY_QMARK_SEQUENCE",
    "إنكويرر_ينوم_ينكويريربي_بوينتير_تسلسل": "InquirerPy.enum.INQUIRERPY_POINTER_SEQUENCE",
    "إنكويرر_ينوم_ينكويريربي_كيبورد_ينتيروبت": "InquirerPy.enum.INQUIRERPY_KEYBOARD_INTERRUPT",
}

IMPORT_MODULES = ['InquirerPy', 'InquirerPy.base.complex', 'InquirerPy.base.control', 'InquirerPy.base.list', 'InquirerPy.base.simple', 'InquirerPy.containers.instruction', 'InquirerPy.containers.message', 'InquirerPy.containers.spinner', 'InquirerPy.containers.validation', 'InquirerPy.enum', 'InquirerPy.exceptions', 'InquirerPy.prompts.checkbox', 'InquirerPy.prompts.confirm', 'InquirerPy.prompts.expand', 'InquirerPy.prompts.filepath', 'InquirerPy.prompts.fuzzy', 'InquirerPy.prompts.input', 'InquirerPy.prompts.list', 'InquirerPy.prompts.number', 'InquirerPy.prompts.rawlist', 'InquirerPy.prompts.secret', 'InquirerPy.resolver', 'InquirerPy.separator', 'InquirerPy.utils', 'InquirerPy.validator']
IMPORT_CHECK = r"(?<![\w.])(?:InquirerPy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INQUIRERPY_HELP = [
    "# inquirerpy - أسئلة تفاعلية في الطرفية",
]

_INQUIRERPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _inquirerpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INQUIRERPY_CONSTS:
        return INQUIRERPY_CONSTS[word]
    if word in INQUIRERPY_FUNCS:
        return INQUIRERPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INQUIRERPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INQUIRERPY_TOKEN.sub(_inquirerpy_replace, text)
