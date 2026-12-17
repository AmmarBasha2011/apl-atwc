# مكتبة atwc للغة APL

مكتبة atwc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `atwc`.

## التثبيت

```
عمار مكتبة تحميل atwc
```

أو من داخل مشروعك:

```apl
استورد atwc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `atwc`، فلازم تكون متسطبة:

```
pip install atwc
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 20، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اتوك_بروسيرس_ريساورك_بروسير` | `atwc.browsers.ResourceBrowser` | دالة |
| `اتوك_بروسيرس_ريساورك_بروسير_جلب_كاتيجوري_تسلسل` | `atwc.browsers.ResourceBrowser.get_category_sequence` | دالة |
| `اتوك_بروسيرس_ريساورك_بروسير_جلب_كاتيجوري_مسار` | `atwc.browsers.ResourceBrowser.get_category_path` | دالة |
| `اتوك_بروسيرس_ريساورك_بروسير_فيتش` | `atwc.browsers.ResourceBrowser.fetch` | دالة |
| `اتوك_بروسيرس_موديل_بروسير` | `atwc.browsers.ModelBrowser` | دالة |
| `اتوك_بروسيرس_موديل_بروسير_جد_ستيريوتيب` | `atwc.browsers.ModelBrowser.find_stereotype` | دالة |
| `اتوك_بروسيرس_موديل_بروسير_جلب_تاجيد_قيم` | `atwc.browsers.ModelBrowser.get_tagged_values` | دالة |
| `اتوك_بروسيرس_موديل_بروسير_جلب_ريفيسيون_معلومات` | `atwc.browsers.ModelBrowser.get_revision_info` | دالة |
| `اتوك_بروسيرس_موديل_بروسير_جلب_كل_انسيستورس` | `atwc.browsers.ModelBrowser.get_all_ancestors` | دالة |
| `اتوك_بروسيرس_موديل_بروسير_جلب_كواليفيد_اسم` | `atwc.browsers.ModelBrowser.get_qualified_name` | دالة |
| `اتوك_بروسيرس_موديل_بروسير_جلب_موديل_روت` | `atwc.browsers.ModelBrowser.get_model_root` | دالة |
| `اتوك_بروسيرس_موديل_بروسير_جلب_يليمينت` | `atwc.browsers.ModelBrowser.get_element` | دالة |
| `اتوك_بروسيرس_موديل_بروسير_جلب_يليمينتس_باتش` | `atwc.browsers.ModelBrowser.get_elements_batch` | دالة |
| `اتوك_بروسيرس_موديل_بروسير_حمّل` | `atwc.browsers.ModelBrowser.load` | دالة |
| `اتوك_كلينت_كلينت` | `atwc.client.Client` | دالة |
| `اتوك_كلينت_كلينت_إنشاء_سيسيون` | `atwc.client.Client.create_session` | دالة |
| `اتوك_كلينت_كلينت_بوست` | `atwc.client.Client.post` | دالة |
| `اتوك_كلينت_كلينت_جلب` | `atwc.client.Client.get` | دالة |
| `اتوك_وتيلس_فرّغ` | `atwc.utils.dump` | دالة |
| `اتوك_وتيلس_يكستراكت_يدس` | `atwc.utils.extract_ids` | دالة |
