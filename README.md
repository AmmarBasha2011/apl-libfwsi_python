Last updated: 2026-12-05

# مكتبة libfwsi_python للغة APL

مكتبة pyfwsi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyfwsi`.

## التثبيت

```
عمار مكتبة تحميل libfwsi_python
```

أو من داخل مشروعك:

```apl
استورد pyfwsi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyfwsi`، فلازم تكون متسطبة:

```
pip install libfwsi-python
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 50، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيفوسي_جلب_فيرسيون` | `pyfwsi.get_version` | دالة |
| `بيفوسي_روت_فولدير` | `pyfwsi.root_folder` | دالة |
| `بيفوسي_روت_فولدير_جلب_شيل_فولدير_يدينتيفير` | `pyfwsi.root_folder.get_shell_folder_identifier` | دالة |
| `بيفوسي_عناصر` | `pyfwsi.items` | دالة |
| `بيفوسي_عنصر` | `pyfwsi.item` | دالة |
| `بيفوسي_عنصر_انسخ_فروم_بيت_تدفق` | `pyfwsi.item.copy_from_byte_stream` | دالة |
| `بيفوسي_عنصر_جلب_بيانات_حجم` | `pyfwsi.item.get_data_size` | دالة |
| `بيفوسي_عنصر_جلب_ديليجات_فولدير_يدينتيفير` | `pyfwsi.item.get_delegate_folder_identifier` | دالة |
| `بيفوسي_عنصر_جلب_رقم_من_يكستينسيون_بلوكس` | `pyfwsi.item.get_number_of_extension_blocks` | دالة |
| `بيفوسي_عنصر_جلب_كلاس_نوع` | `pyfwsi.item.get_class_type` | دالة |
| `بيفوسي_عنصر_جلب_يكستينسيون_بلوك` | `pyfwsi.item.get_extension_block` | دالة |
| `بيفوسي_عنصر_قائمة` | `pyfwsi.item_list` | دالة |
| `بيفوسي_عنصر_قائمة_انسخ_فروم_بيت_تدفق` | `pyfwsi.item_list.copy_from_byte_stream` | دالة |
| `بيفوسي_عنصر_قائمة_جلب_رقم_من_عناصر` | `pyfwsi.item_list.get_number_of_items` | دالة |
| `بيفوسي_عنصر_قائمة_جلب_عنصر` | `pyfwsi.item_list.get_item` | دالة |
| `بيفوسي_فولوم` | `pyfwsi.volume` | دالة |
| `بيفوسي_فولوم_جلب_اسم` | `pyfwsi.volume.get_name` | دالة |
| `بيفوسي_فولوم_جلب_شيل_فولدير_يدينتيفير` | `pyfwsi.volume.get_shell_folder_identifier` | دالة |
| `بيفوسي_فولوم_جلب_يدينتيفير` | `pyfwsi.volume.get_identifier` | دالة |
| `بيفوسي_كومبريسيد_فولدير` | `pyfwsi.compressed_folder` | دالة |
| `بيفوسي_كومبريسيد_فولدير_جلب_اسم` | `pyfwsi.compressed_folder.get_name` | دالة |
| `بيفوسي_كونترول_بانيل_عنصر` | `pyfwsi.control_panel_item` | دالة |
| `بيفوسي_كونترول_بانيل_عنصر_جلب_يدينتيفير` | `pyfwsi.control_panel_item.get_identifier` | دالة |
| `بيفوسي_كونترول_بانيل_كاتيجوري` | `pyfwsi.control_panel_category` | دالة |
| `بيفوسي_كونترول_بانيل_كاتيجوري_جلب_يدينتيفير` | `pyfwsi.control_panel_category.get_identifier` | دالة |
| `بيفوسي_ملف_ينتري` | `pyfwsi.file_entry` | دالة |
| `بيفوسي_ملف_ينتري_جلب_اسم` | `pyfwsi.file_entry.get_name` | دالة |
| `بيفوسي_ملف_ينتري_جلب_ملف_اتريبوت_أعلام` | `pyfwsi.file_entry.get_file_attribute_flags` | دالة |
| `بيفوسي_ملف_ينتري_جلب_ملف_حجم` | `pyfwsi.file_entry.get_file_size` | دالة |
| `بيفوسي_ملف_ينتري_جلب_موديفيكاتيون_وقت` | `pyfwsi.file_entry.get_modification_time` | دالة |
| `بيفوسي_ملف_ينتري_جلب_موديفيكاتيون_وقت_اس_ينتيجير` | `pyfwsi.file_entry.get_modification_time_as_integer` | دالة |
| `بيفوسي_ملف_ينتري_يكستينسيون` | `pyfwsi.file_entry_extension` | دالة |
| `بيفوسي_ملف_ينتري_يكستينسيون_جلب_اكسيس_وقت` | `pyfwsi.file_entry_extension.get_access_time` | دالة |
| `بيفوسي_ملف_ينتري_يكستينسيون_جلب_اكسيس_وقت_اس_ينتيجير` | `pyfwsi.file_entry_extension.get_access_time_as_integer` | دالة |
| `بيفوسي_ملف_ينتري_يكستينسيون_جلب_كريتيون_وقت` | `pyfwsi.file_entry_extension.get_creation_time` | دالة |
| `بيفوسي_ملف_ينتري_يكستينسيون_جلب_كريتيون_وقت_اس_ينتيجير` | `pyfwsi.file_entry_extension.get_creation_time_as_integer` | دالة |
| `بيفوسي_ملف_ينتري_يكستينسيون_جلب_لوكاليزيد_اسم` | `pyfwsi.file_entry_extension.get_localized_name` | دالة |
| `بيفوسي_ملف_ينتري_يكستينسيون_جلب_لونج_اسم` | `pyfwsi.file_entry_extension.get_long_name` | دالة |
| `بيفوسي_ملف_ينتري_يكستينسيون_جلب_ملف_ريفيرينك` | `pyfwsi.file_entry_extension.get_file_reference` | دالة |
| `بيفوسي_نيتورك_لوكاتيون` | `pyfwsi.network_location` | دالة |
| `بيفوسي_نيتورك_لوكاتيون_جلب_ديسكريبتيون` | `pyfwsi.network_location.get_description` | دالة |
| `بيفوسي_نيتورك_لوكاتيون_جلب_كومينتس` | `pyfwsi.network_location.get_comments` | دالة |
| `بيفوسي_نيتورك_لوكاتيون_جلب_لوكاتيون` | `pyfwsi.network_location.get_location` | دالة |
| `بيفوسي_وسيرس_بروبيرتي_عرض` | `pyfwsi.users_property_view` | دالة |
| `بيفوسي_وسيرس_بروبيرتي_عرض_جلب_بروبيرتي_ستور_بيانات` | `pyfwsi.users_property_view.get_property_store_data` | دالة |
| `بيفوسي_وسيرس_بروبيرتي_عرض_جلب_كنون_فولدير_يدينتيفير` | `pyfwsi.users_property_view.get_known_folder_identifier` | دالة |
| `بيفوسي_يكستينسيون_بلوك` | `pyfwsi.extension_block` | دالة |
| `بيفوسي_يكستينسيون_بلوك_جلب_بيانات_حجم` | `pyfwsi.extension_block.get_data_size` | دالة |
| `بيفوسي_يكستينسيون_بلوك_جلب_سيجناتور` | `pyfwsi.extension_block.get_signature` | دالة |
| `بيفوسي_يكستينسيون_بلوكس` | `pyfwsi.extension_blocks` | دالة |
