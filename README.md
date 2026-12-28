# SEFT Lab Labs

قوالب تمارين تفاعلية مفتوحة من مبادرة **SEFT Lab** التعليمية العربية المجانية غير الربحية على [seftlab.com](https://seftlab.com) من الزرقاء، الأردن.

المنصة تعرض حاليًا **185 درسًا تطبيقيًا** (80 بايثون + 45 SQL + 60 محاسبة) و**21 مشروعًا**، مجانًا وبلا إعلانات. إصدار الشهادات الرسمية مغلق حاليًا، والمنصة لا تحمل اعتمادًا جامعيًا أو رسميًا، ولا تعد بوظيفة.

هذا المستودع المقترح يحتوي فقط قوالب عامة آمنة: تمارين بايثون وSQL ومحاسبة، ومحرك تحقق بسيط. لا يحتوي كود المنصة الأساسي أو أنظمة الدخول أو قواعد الأمان أو لوحة التحكم أو أي أسرار.

## التشغيل

```bash
python3 examples/python_print_exercise.py
python3 examples/sql_select_exercise.py
python3 examples/accounting_journal_exercise.py
python3 -m unittest discover -s tests -v
```

## التراخيص

- الكود: MIT، انظر `LICENSE`.
- المحتوى التعليمي في `content/`: CC BY 4.0 مع ذكر المصدر seftlab.com، انظر `CONTENT_LICENSE.md`.

---

# SEFT Lab Labs (English)

Open interactive exercise templates from **SEFT Lab**, a free non-profit Arabic hands-on learning initiative at [seftlab.com](https://seftlab.com), based in Zarqa, Jordan.

The platform currently offers **185 hands-on lessons** (80 Python + 45 SQL + 60 Accounting) and **21 projects**, free with no ads. Official certificate issuance is currently closed; the platform holds no university or official accreditation and makes no job promise.

This proposed repository contains only safe public templates: Python, SQL, and accounting exercises plus a simple answer-checking engine. It does not contain the platform's core code, authentication, security rules, admin panel, or any secrets.

## Run

```bash
python3 examples/python_print_exercise.py
python3 examples/sql_select_exercise.py
python3 examples/accounting_journal_exercise.py
python3 -m unittest discover -s tests -v
```

## Licenses

- Code: MIT, see `LICENSE`.
- Educational content in `content/`: CC BY 4.0 with attribution to seftlab.com, see `CONTENT_LICENSE.md`.
