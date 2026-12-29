Last updated: 2026-12-04

# مكتبة ufmt للغة APL

مكتبة ufmt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ufmt`.

## التثبيت

```
عمار مكتبة تحميل ufmt
```

أو من داخل مشروعك:

```apl
استورد ufmt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ufmt`، فلازم تكون متسطبة:

```
pip install ufmt
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 21، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وفمت_أنواع_بروسيسور` | `ufmt.types.Processor` | دالة |
| `وفمت_أنواع_خيارات` | `ufmt.types.Options` | دالة |
| `وفمت_أنواع_سكيب_فورماتينج` | `ufmt.types.SkipFormatting` | دالة |
| `وفمت_أنواع_سورتير` | `ufmt.types.Sorter` | دالة |
| `وفمت_أنواع_فورماتير` | `ufmt.types.Formatter` | دالة |
| `وفمت_أنواع_نتيجة` | `ufmt.types.Result` | دالة |
| `وفمت_أنواع_وفمت_إعداد` | `ufmt.types.UfmtConfig` | دالة |
| `وفمت_كلي_يتشو_ريسولتس` | `ufmt.cli.echo_results` | دالة |
| `وفمت_كلي_ينيت_تسجيل` | `ufmt.cli.init_logging` | دالة |
| `وفمت_كور_وفمت_باثس` | `ufmt.core.ufmt_paths` | دالة |
| `وفمت_كور_وفمت_بايتات` | `ufmt.core.ufmt_bytes` | دالة |
| `وفمت_كور_وفمت_ستدين` | `ufmt.core.ufmt_stdin` | دالة |
| `وفمت_كور_وفمت_ملف` | `ufmt.core.ufmt_file` | دالة |
| `وفمت_كور_وفمت_نص` | `ufmt.core.ufmt_string` | دالة |
| `وفمت_لسب_وفمت_لسب` | `ufmt.lsp.ufmt_lsp` | دالة |
| `وفمت_وتيل_اقرأ_ملف` | `ufmt.util.read_file` | دالة |
| `وفمت_وتيل_اكتب_ملف` | `ufmt.util.write_file` | دالة |
| `وفمت_وتيل_ماك_بلاك_إعداد` | `ufmt.util.make_black_config` | دالة |
| `وفمت_وتيل_نورماليز_كونتينت` | `ufmt.util.normalize_content` | دالة |
| `وفمت_وتيل_نورماليز_نتيجة` | `ufmt.util.normalize_result` | دالة |
| `وفمت_وتيل_ينابل_ليبكست_ناتيف` | `ufmt.util.enable_libcst_native` | دالة |
| `وفمت_كور_CAT_FIRST_PARTY` | `ufmt.core.CAT_FIRST_PARTY` | ثابت |
| `وفمت_كور_CAT_ستاندارد_ليبراري` | `ufmt.core.CAT_STANDARD_LIBRARY` | ثابت |
| `وفمت_لسب_TEXT_دوكومينت_فورماتينج` | `ufmt.lsp.TEXT_DOCUMENT_FORMATTING` | ثابت |
