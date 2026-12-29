Last updated: 2026-12-08

# مكتبة ci_ver للغة APL

مكتبة ci_ver للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ci_ver`.

## التثبيت

```
عمار مكتبة تحميل ci_ver
```

أو من داخل مشروعك:

```apl
استورد ci_ver
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ci_ver`، فلازم تكون متسطبة:

```
pip install ci-ver
```

## الكلمات اللي بتضيفها

**21 عنصراً عربياً** (الدوال: 19، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سي_فير_اقرأ_شيل` | `ci_ver.read_shell` | دالة |
| `سي_فير_اوت_مسج` | `ci_ver.out_msg` | دالة |
| `سي_فير_اوت_ير` | `ci_ver.out_err` | دالة |
| `سي_فير_جيت_تول` | `ci_ver.GitTool` | دالة |
| `سي_فير_جيت_تول_جلب_تاج` | `ci_ver.GitTool.get_tag` | دالة |
| `سي_فير_جيت_تول_هل_ديف_برانتش` | `ci_ver.GitTool.is_dev_branch` | دالة |
| `سي_فير_سي_فيرسيون_إعداد` | `ci_ver.CiVersionConfig` | دالة |
| `سي_فير_سي_فيرسيون_تول` | `ci_ver.CiVersionTool` | دالة |
| `سي_فير_سي_فيرسيون_تول_بارس_فيرسيون` | `ci_ver.CiVersionTool.parse_version` | دالة |
| `سي_فير_سي_فيرسيون_تول_تري_وب_فيرسيون` | `ci_ver.CiVersionTool.try_up_version` | دالة |
| `سي_فير_سي_فيرسيون_تول_تشيك_فيرسيون` | `ci_ver.CiVersionTool.check_version` | دالة |
| `سي_فير_فكس_تول_P` | `ci_ver.VcsToolP` | دالة |
| `سي_فير_فكس_تول_P_جلب_تاج` | `ci_ver.VcsToolP.get_tag` | دالة |
| `سي_فير_فكس_تول_P_هل_ديف_برانتش` | `ci_ver.VcsToolP.is_dev_branch` | دالة |
| `سي_فير_فيرسيون_T` | `ci_ver.VersionT` | دالة |
| `سي_فير_فيرسيون_T_كومبار` | `ci_ver.VersionT.compare` | دالة |
| `سي_فير_فيرسيون_خطأ` | `ci_ver.VersionError` | دالة |
| `سي_فير_كلي` | `ci_ver.cli` | دالة |
| `سي_فير_كمدس` | `ci_ver.Cmds` | دالة |
| `سي_فير_كمدس_CHECK` | `ci_ver.Cmds.CHECK` | ثابت |
| `سي_فير_كمدس_UP` | `ci_ver.Cmds.UP` | ثابت |
