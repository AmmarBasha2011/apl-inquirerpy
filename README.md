# مكتبة inquirerpy للغة APL

أسئلة تفاعلية في الطرفية. كلمات عربية للغة APL تلف حزمة Python الحقيقية `InquirerPy`.

## التثبيت

```
عمار مكتبة تحميل inquirerpy
```

أو من داخل مشروعك:

```apl
استورد InquirerPy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `InquirerPy`، فلازم تكون متسطبة:

```
pip install InquirerPy
```

## الكلمات اللي بتضيفها

**82 عنصراً عربياً** (الدوال: 54، الثوابت: 28).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `إنكويرر_أساس_سيمبل_أساس_سيمبل_برومبت` | `InquirerPy.base.simple.BaseSimplePrompt` | دالة |
| `إنكويرر_أساس_سيمبل_أساس_سيمبل_برومبت_ريجيستير_كب` | `InquirerPy.base.simple.BaseSimplePrompt.register_kb` | دالة |
| `إنكويرر_أساس_سيمبل_أساس_سيمبل_برومبت_يكسيكوت` | `InquirerPy.base.simple.BaseSimplePrompt.execute` | دالة |
| `إنكويرر_أساس_سيمبل_أساس_سيمبل_برومبت_يكسيكوت_اسينك` | `InquirerPy.base.simple.BaseSimplePrompt.execute_async` | دالة |
| `إنكويرر_أساس_قائمة_أساس_قائمة_برومبت` | `InquirerPy.base.list.BaseListPrompt` | دالة |
| `إنكويرر_أساس_كومبليكس_أساس_كومبليكس_برومبت` | `InquirerPy.base.complex.BaseComplexPrompt` | دالة |
| `إنكويرر_أساس_كومبليكس_أساس_كومبليكس_برومبت_ريجيستير_كب` | `InquirerPy.base.complex.BaseComplexPrompt.register_kb` | دالة |
| `إنكويرر_أساس_كومبليكس_فاك_دوكومينت` | `InquirerPy.base.complex.FakeDocument` | دالة |
| `إنكويرر_أساس_كونترول_تشويك` | `InquirerPy.base.control.Choice` | دالة |
| `إنكويرر_أساس_كونترول_ينكويرير_بي_UI_قائمة_كونترول` | `InquirerPy.base.control.InquirerPyUIListControl` | دالة |
| `إنكويرر_برومبتس_تشيكبوكس_تشيكبوكس_برومبت` | `InquirerPy.prompts.checkbox.CheckboxPrompt` | دالة |
| `إنكويرر_برومبتس_تشيكبوكس_ينكويرير_بي_تشيكبوكس_كونترول` | `InquirerPy.prompts.checkbox.InquirerPyCheckboxControl` | دالة |
| `إنكويرر_برومبتس_راوليست_راوليست_برومبت` | `InquirerPy.prompts.rawlist.RawlistPrompt` | دالة |
| `إنكويرر_برومبتس_راوليست_ينكويرير_بي_راوليست_كونترول` | `InquirerPy.prompts.rawlist.InquirerPyRawlistControl` | دالة |
| `إنكويرر_برومبتس_رقم_رقم_برومبت` | `InquirerPy.prompts.number.NumberPrompt` | دالة |
| `إنكويرر_برومبتس_سيكريت_سيكريت_برومبت` | `InquirerPy.prompts.secret.SecretPrompt` | دالة |
| `إنكويرر_برومبتس_فوزي_فوزي_برومبت` | `InquirerPy.prompts.fuzzy.FuzzyPrompt` | دالة |
| `إنكويرر_برومبتس_فوزي_ينكويرير_بي_فوزي_كونترول` | `InquirerPy.prompts.fuzzy.InquirerPyFuzzyControl` | دالة |
| `إنكويرر_برومبتس_فيليباث_ملف_مسار_برومبت` | `InquirerPy.prompts.filepath.FilePathPrompt` | دالة |
| `إنكويرر_برومبتس_فيليباث_ملف_مسار_كومبليتير` | `InquirerPy.prompts.filepath.FilePathCompleter` | دالة |
| `إنكويرر_برومبتس_فيليباث_ملف_مسار_كومبليتير_جلب_كومبليتيونس` | `InquirerPy.prompts.filepath.FilePathCompleter.get_completions` | دالة |
| `إنكويرر_برومبتس_قائمة_قائمة_برومبت` | `InquirerPy.prompts.list.ListPrompt` | دالة |
| `إنكويرر_برومبتس_قائمة_ينكويرير_بي_قائمة_كونترول` | `InquirerPy.prompts.list.InquirerPyListControl` | دالة |
| `إنكويرر_برومبتس_كونفيرم_كونفيرم_برومبت` | `InquirerPy.prompts.confirm.ConfirmPrompt` | دالة |
| `إنكويرر_برومبتس_يكسباند_يكسباند_برومبت` | `InquirerPy.prompts.expand.ExpandPrompt` | دالة |
| `إنكويرر_برومبتس_يكسباند_يكسباند_تشويك` | `InquirerPy.prompts.expand.ExpandChoice` | دالة |
| `إنكويرر_برومبتس_يكسباند_يكسباند_هيلب` | `InquirerPy.prompts.expand.ExpandHelp` | دالة |
| `إنكويرر_برومبتس_يكسباند_ينكويرير_بي_يكسباند_كونترول` | `InquirerPy.prompts.expand.InquirerPyExpandControl` | دالة |
| `إنكويرر_برومبتس_ينبوت_ينبوت_برومبت` | `InquirerPy.prompts.input.InputPrompt` | دالة |
| `إنكويرر_ريسولفير_برومبت` | `InquirerPy.resolver.prompt` | دالة |
| `إنكويرر_ريسولفير_برومبت_اسينك` | `InquirerPy.resolver.prompt_async` | دالة |
| `إنكويرر_سيباراتور_سيباراتور` | `InquirerPy.separator.Separator` | دالة |
| `إنكويرر_فاليداتور_باسورد_فاليداتور` | `InquirerPy.validator.PasswordValidator` | دالة |
| `إنكويرر_فاليداتور_باسورد_فاليداتور_فاليدات` | `InquirerPy.validator.PasswordValidator.validate` | دالة |
| `إنكويرر_فاليداتور_رقم_فاليداتور` | `InquirerPy.validator.NumberValidator` | دالة |
| `إنكويرر_فاليداتور_رقم_فاليداتور_فاليدات` | `InquirerPy.validator.NumberValidator.validate` | دالة |
| `إنكويرر_فاليداتور_مسار_فاليداتور` | `InquirerPy.validator.PathValidator` | دالة |
| `إنكويرر_فاليداتور_مسار_فاليداتور_فاليدات` | `InquirerPy.validator.PathValidator.validate` | دالة |
| `إنكويرر_فاليداتور_يمبتي_ينبوت_فاليداتور` | `InquirerPy.validator.EmptyInputValidator` | دالة |
| `إنكويرر_فاليداتور_يمبتي_ينبوت_فاليداتور_فاليدات` | `InquirerPy.validator.EmptyInputValidator.validate` | دالة |
| `إنكويرر_كونتينيرس_سبينير_سبينير_نافذة` | `InquirerPy.containers.spinner.SpinnerWindow` | دالة |
| `إنكويرر_كونتينيرس_سبينير_سبينير_نافذة_بدء` | `InquirerPy.containers.spinner.SpinnerWindow.start` | دالة |
| `إنكويرر_كونتينيرس_سبينير_سبينيرس` | `InquirerPy.containers.spinner.SPINNERS` | دالة |
| `إنكويرر_كونتينيرس_فاليداتيون_فاليداتيون_عشري` | `InquirerPy.containers.validation.ValidationFloat` | دالة |
| `إنكويرر_كونتينيرس_فاليداتيون_فاليداتيون_نافذة` | `InquirerPy.containers.validation.ValidationWindow` | دالة |
| `إنكويرر_كونتينيرس_ميساج_ميساج_نافذة` | `InquirerPy.containers.message.MessageWindow` | دالة |
| `إنكويرر_كونتينيرس_ينستروكتيون_ينستروكتيون_نافذة` | `InquirerPy.containers.instruction.InstructionWindow` | دالة |
| `إنكويرر_وتيلس_باتشيد_برينت` | `InquirerPy.utils.patched_print` | دالة |
| `إنكويرر_وتيلس_جلب_ستيل` | `InquirerPy.utils.get_style` | دالة |
| `إنكويرر_وتيلس_كالكولات_هيغت` | `InquirerPy.utils.calculate_height` | دالة |
| `إنكويرر_وتيلس_كولور_برينت` | `InquirerPy.utils.color_print` | دالة |
| `إنكويرر_وتيلس_ينكويرير_بي_ستيل` | `InquirerPy.utils.InquirerPyStyle` | دالة |
| `إنكويرر_يكسيبتيونس_ريكويريد_مفتاح_نوت_فاوند` | `InquirerPy.exceptions.RequiredKeyNotFound` | دالة |
| `إنكويرر_يكسيبتيونس_ينفاليد_ارجومينت` | `InquirerPy.exceptions.InvalidArgument` | دالة |
| `إنكويرر_أساس_سيمبل_TYPE_تشيكينج` | `InquirerPy.base.simple.TYPE_CHECKING` | ثابت |
| `إنكويرر_أساس_سيمبل_ينكويريربي_كيبورد_ينتيروبت` | `InquirerPy.base.simple.INQUIRERPY_KEYBOARD_INTERRUPT` | ثابت |
| `إنكويرر_أساس_كومبليكس_ينكويريربي_كيبورد_ينتيروبت` | `InquirerPy.base.complex.INQUIRERPY_KEYBOARD_INTERRUPT` | ثابت |
| `إنكويرر_برومبتس_تشيكبوكس_ينكويريربي_EMPTY_سيركل_تسلسل` | `InquirerPy.prompts.checkbox.INQUIRERPY_EMPTY_CIRCLE_SEQUENCE` | ثابت |
| `إنكويرر_برومبتس_تشيكبوكس_ينكويريربي_FILL_سيركل_تسلسل` | `InquirerPy.prompts.checkbox.INQUIRERPY_FILL_CIRCLE_SEQUENCE` | ثابت |
| `إنكويرر_برومبتس_تشيكبوكس_ينكويريربي_بوينتير_تسلسل` | `InquirerPy.prompts.checkbox.INQUIRERPY_POINTER_SEQUENCE` | ثابت |
| `إنكويرر_برومبتس_راوليست_ينكويريربي_بوينتير_تسلسل` | `InquirerPy.prompts.rawlist.INQUIRERPY_POINTER_SEQUENCE` | ثابت |
| `إنكويرر_برومبتس_رقم_TYPE_تشيكينج` | `InquirerPy.prompts.number.TYPE_CHECKING` | ثابت |
| `إنكويرر_برومبتس_رقم_ينكويريربي_QMARK_تسلسل` | `InquirerPy.prompts.number.INQUIRERPY_QMARK_SEQUENCE` | ثابت |
| `إنكويرر_برومبتس_سيكريت_TYPE_تشيكينج` | `InquirerPy.prompts.secret.TYPE_CHECKING` | ثابت |
| `إنكويرر_برومبتس_فوزي_TYPE_تشيكينج` | `InquirerPy.prompts.fuzzy.TYPE_CHECKING` | ثابت |
| `إنكويرر_برومبتس_فوزي_ينكويريربي_بوينتير_تسلسل` | `InquirerPy.prompts.fuzzy.INQUIRERPY_POINTER_SEQUENCE` | ثابت |
| `إنكويرر_برومبتس_فيليباث_TYPE_تشيكينج` | `InquirerPy.prompts.filepath.TYPE_CHECKING` | ثابت |
| `إنكويرر_برومبتس_قائمة_TYPE_تشيكينج` | `InquirerPy.prompts.list.TYPE_CHECKING` | ثابت |
| `إنكويرر_برومبتس_قائمة_ينكويريربي_بوينتير_تسلسل` | `InquirerPy.prompts.list.INQUIRERPY_POINTER_SEQUENCE` | ثابت |
| `إنكويرر_برومبتس_كونفيرم_TYPE_تشيكينج` | `InquirerPy.prompts.confirm.TYPE_CHECKING` | ثابت |
| `إنكويرر_برومبتس_يكسباند_ينكويريربي_بوينتير_تسلسل` | `InquirerPy.prompts.expand.INQUIRERPY_POINTER_SEQUENCE` | ثابت |
| `إنكويرر_برومبتس_ينبوت_TYPE_تشيكينج` | `InquirerPy.prompts.input.TYPE_CHECKING` | ثابت |
| `إنكويرر_برومبتس_ينبوت_ينكويريربي_بوينتير_تسلسل` | `InquirerPy.prompts.input.INQUIRERPY_POINTER_SEQUENCE` | ثابت |
| `إنكويرر_كونتينيرس_سبينير_TYPE_تشيكينج` | `InquirerPy.containers.spinner.TYPE_CHECKING` | ثابت |
| `إنكويرر_كونتينيرس_ميساج_TYPE_تشيكينج` | `InquirerPy.containers.message.TYPE_CHECKING` | ثابت |
| `إنكويرر_كونتينيرس_ينستروكتيون_TYPE_تشيكينج` | `InquirerPy.containers.instruction.TYPE_CHECKING` | ثابت |
| `إنكويرر_وتيلس_TYPE_تشيكينج` | `InquirerPy.utils.TYPE_CHECKING` | ثابت |
| `إنكويرر_ينوم_ينكويريربي_EMPTY_سيركل_تسلسل` | `InquirerPy.enum.INQUIRERPY_EMPTY_CIRCLE_SEQUENCE` | ثابت |
| `إنكويرر_ينوم_ينكويريربي_FILL_سيركل_تسلسل` | `InquirerPy.enum.INQUIRERPY_FILL_CIRCLE_SEQUENCE` | ثابت |
| `إنكويرر_ينوم_ينكويريربي_QMARK_تسلسل` | `InquirerPy.enum.INQUIRERPY_QMARK_SEQUENCE` | ثابت |
| `إنكويرر_ينوم_ينكويريربي_بوينتير_تسلسل` | `InquirerPy.enum.INQUIRERPY_POINTER_SEQUENCE` | ثابت |
| `إنكويرر_ينوم_ينكويريربي_كيبورد_ينتيروبت` | `InquirerPy.enum.INQUIRERPY_KEYBOARD_INTERRUPT` | ثابت |
