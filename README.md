# مكتبة eralchemy للغة APL

مكتبة eralchemy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `eralchemy`.

## التثبيت

```
عمار مكتبة تحميل eralchemy
```

أو من داخل مشروعك:

```apl
استورد eralchemy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `eralchemy`، فلازم تكون متسطبة:

```
pip install eralchemy
```

## الكلمات اللي بتضيفها

**84 عنصراً عربياً** (الدوال: 75، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يرالتشيمي_بارسير_احذف_كومينتس_فروم_سطر` | `eralchemy.parser.remove_comments_from_line` | دالة |
| `يرالتشيمي_بارسير_بارس_سطر` | `eralchemy.parser.parse_line` | دالة |
| `يرالتشيمي_بارسير_بارسينج_استثناء` | `eralchemy.parser.ParsingException` | دالة |
| `يرالتشيمي_بارسير_حدّث_موديلس` | `eralchemy.parser.update_models` | دالة |
| `يرالتشيمي_بارسير_دوبليكات_تابل_استثناء` | `eralchemy.parser.DuplicateTableException` | دالة |
| `يرالتشيمي_بارسير_دوبليكات_كولومن_استثناء` | `eralchemy.parser.DuplicateColumnException` | دالة |
| `يرالتشيمي_بارسير_ريلاتيون_نو_كول_استثناء` | `eralchemy.parser.RelationNoColException` | دالة |
| `يرالتشيمي_بارسير_سطر_مكرر_إلى_ينتيرميدياري` | `eralchemy.parser.line_iterator_to_intermediary` | دالة |
| `يرالتشيمي_بارسير_صفّي_أسطر_فروم_كومينتس` | `eralchemy.parser.filter_lines_from_comments` | دالة |
| `يرالتشيمي_بارسير_ماركدون_ملف_إلى_ينتيرميدياري` | `eralchemy.parser.markdown_file_to_intermediary` | دالة |
| `يرالتشيمي_بارسير_نو_كورينت_تابل_استثناء` | `eralchemy.parser.NoCurrentTableException` | دالة |
| `يرالتشيمي_سقلا_اسم_فور_سكالار_ريلاتيونشيب` | `eralchemy.sqla.name_for_scalar_relationship` | دالة |
| `يرالتشيمي_سقلا_تابل_إلى_ينتيرميدياري` | `eralchemy.sqla.table_to_intermediary` | دالة |
| `يرالتشيمي_سقلا_تشيك_كل_كومباوند_سام_بارينت` | `eralchemy.sqla.check_all_compound_same_parent` | دالة |
| `يرالتشيمي_سقلا_داتاباس_إلى_ينتيرميدياري` | `eralchemy.sqla.database_to_intermediary` | دالة |
| `يرالتشيمي_سقلا_ديكلاراتيف_إلى_ينتيرميدياري` | `eralchemy.sqla.declarative_to_intermediary` | دالة |
| `يرالتشيمي_سقلا_ريلاتيون_إلى_ينتيرميدياري` | `eralchemy.sqla.relation_to_intermediary` | دالة |
| `يرالتشيمي_سقلا_فورمات_اسم` | `eralchemy.sqla.format_name` | دالة |
| `يرالتشيمي_سقلا_فورمات_نوع` | `eralchemy.sqla.format_type` | دالة |
| `يرالتشيمي_سقلا_كولومن_إلى_ينتيرميدياري` | `eralchemy.sqla.column_to_intermediary` | دالة |
| `يرالتشيمي_سقلا_ميتاداتا_إلى_ينتيرميدياري` | `eralchemy.sqla.metadata_to_intermediary` | دالة |
| `يرالتشيمي_كست_دوت_توب_دون` | `eralchemy.cst.dot_top_down` | دالة |
| `يرالتشيمي_كست_دوت_ديجراف` | `eralchemy.cst.dot_digraph` | دالة |
| `يرالتشيمي_كست_دوت_ستار_بريماري` | `eralchemy.cst.dot_star_primary` | دالة |
| `يرالتشيمي_كست_دوت_ستار_ونديرلين` | `eralchemy.cst.dot_star_underline` | دالة |
| `يرالتشيمي_كست_دوت_كروفوت` | `eralchemy.cst.dot_crowfoot` | دالة |
| `يرالتشيمي_كست_دوت_يسار_يمين` | `eralchemy.cst.dot_left_right` | دالة |
| `يرالتشيمي_كست_ريسيت_إعداد` | `eralchemy.cst.reset_config` | دالة |
| `يرالتشيمي_موديلس_تابل` | `eralchemy.models.Table` | دالة |
| `يرالتشيمي_موديلس_تابل_إلى_بومل` | `eralchemy.models.Table.to_puml` | دالة |
| `يرالتشيمي_موديلس_تابل_إلى_دوت` | `eralchemy.models.Table.to_dot` | دالة |
| `يرالتشيمي_موديلس_تابل_إلى_ماركدون` | `eralchemy.models.Table.to_markdown` | دالة |
| `يرالتشيمي_موديلس_تابل_إلى_ميرميد` | `eralchemy.models.Table.to_mermaid` | دالة |
| `يرالتشيمي_موديلس_تابل_إلى_ميرميد_ير` | `eralchemy.models.Table.to_mermaid_er` | دالة |
| `يرالتشيمي_موديلس_تابل_ماك_فروم_طابق` | `eralchemy.models.Table.make_from_match` | دالة |
| `يرالتشيمي_موديلس_دراوابل` | `eralchemy.models.Drawable` | دالة |
| `يرالتشيمي_موديلس_دراوابل_إلى_بومل` | `eralchemy.models.Drawable.to_puml` | دالة |
| `يرالتشيمي_موديلس_دراوابل_إلى_دوت` | `eralchemy.models.Drawable.to_dot` | دالة |
| `يرالتشيمي_موديلس_دراوابل_إلى_ماركدون` | `eralchemy.models.Drawable.to_markdown` | دالة |
| `يرالتشيمي_موديلس_دراوابل_ماك_فروم_طابق` | `eralchemy.models.Drawable.make_from_match` | دالة |
| `يرالتشيمي_موديلس_ريلاتيون` | `eralchemy.models.Relation` | دالة |
| `يرالتشيمي_موديلس_ريلاتيون_إلى_بومل` | `eralchemy.models.Relation.to_puml` | دالة |
| `يرالتشيمي_موديلس_ريلاتيون_إلى_دوت` | `eralchemy.models.Relation.to_dot` | دالة |
| `يرالتشيمي_موديلس_ريلاتيون_إلى_ماركدون` | `eralchemy.models.Relation.to_markdown` | دالة |
| `يرالتشيمي_موديلس_ريلاتيون_إلى_ميرميد` | `eralchemy.models.Relation.to_mermaid` | دالة |
| `يرالتشيمي_موديلس_ريلاتيون_إلى_ميرميد_ير` | `eralchemy.models.Relation.to_mermaid_er` | دالة |
| `يرالتشيمي_موديلس_ريلاتيون_جرافيز_كارديناليتيس` | `eralchemy.models.Relation.graphviz_cardinalities` | دالة |
| `يرالتشيمي_موديلس_ريلاتيون_جرافيز_كرو_اروهيدس` | `eralchemy.models.Relation.graphviz_crow_arrowheads` | دالة |
| `يرالتشيمي_موديلس_ريلاتيون_ماك_فروم_طابق` | `eralchemy.models.Relation.make_from_match` | دالة |
| `يرالتشيمي_موديلس_سانيتيز_ميرميد` | `eralchemy.models.sanitize_mermaid` | دالة |
| `يرالتشيمي_موديلس_كولومن` | `eralchemy.models.Column` | دالة |
| `يرالتشيمي_موديلس_كولومن_إلى_بومل` | `eralchemy.models.Column.to_puml` | دالة |
| `يرالتشيمي_موديلس_كولومن_إلى_دوت` | `eralchemy.models.Column.to_dot` | دالة |
| `يرالتشيمي_موديلس_كولومن_إلى_ماركدون` | `eralchemy.models.Column.to_markdown` | دالة |
| `يرالتشيمي_موديلس_كولومن_إلى_ميرميد` | `eralchemy.models.Column.to_mermaid` | دالة |
| `يرالتشيمي_موديلس_كولومن_إلى_ميرميد_ير` | `eralchemy.models.Column.to_mermaid_er` | دالة |
| `يرالتشيمي_موديلس_كولومن_ماك_فروم_طابق` | `eralchemy.models.Column.make_from_match` | دالة |
| `يرالتشيمي_مين_جلب_ارجبارسير` | `eralchemy.main.get_argparser` | دالة |
| `يرالتشيمي_مين_جلب_اوتبوت_نمط` | `eralchemy.main.get_output_mode` | دالة |
| `يرالتشيمي_مين_ريندير_ير` | `eralchemy.main.render_er` | دالة |
| `يرالتشيمي_مين_صفّي_ريساورسيس` | `eralchemy.main.filter_resources` | دالة |
| `يرالتشيمي_مين_كل_إلى_ينتيرميدياري` | `eralchemy.main.all_to_intermediary` | دالة |
| `يرالتشيمي_مين_كلي` | `eralchemy.main.cli` | دالة |
| `يرالتشيمي_مين_ينتيرميدياري_إلى_بومل` | `eralchemy.main.intermediary_to_puml` | دالة |
| `يرالتشيمي_مين_ينتيرميدياري_إلى_دوت` | `eralchemy.main.intermediary_to_dot` | دالة |
| `يرالتشيمي_مين_ينتيرميدياري_إلى_ستشيما` | `eralchemy.main.intermediary_to_schema` | دالة |
| `يرالتشيمي_مين_ينتيرميدياري_إلى_ماركدون` | `eralchemy.main.intermediary_to_markdown` | دالة |
| `يرالتشيمي_مين_ينتيرميدياري_إلى_ميرميد` | `eralchemy.main.intermediary_to_mermaid` | دالة |
| `يرالتشيمي_مين_ينتيرميدياري_إلى_ميرميد_ير` | `eralchemy.main.intermediary_to_mermaid_er` | دالة |
| `يرالتشيمي_هيلبيرس_بلانتومل_كونفيرت` | `eralchemy.helpers.plantuml_convert` | دالة |
| `يرالتشيمي_هيلبيرس_تشيك_ارجس` | `eralchemy.helpers.check_args` | دالة |
| `يرالتشيمي_هيلبيرس_تشيك_ارجس_يملك_اتريبوت` | `eralchemy.helpers.check_args_has_attribute` | دالة |
| `يرالتشيمي_هيلبيرس_تشيك_ارجس_يملك_اتريبوتيس` | `eralchemy.helpers.check_args_has_attributes` | دالة |
| `يرالتشيمي_هيلبيرس_فيل` | `eralchemy.helpers.fail` | دالة |
| `يرالتشيمي_هيلبيرس_وريجينال_وردير_مفاتيح_أول` | `eralchemy.helpers.original_order_keys_first` | دالة |
| `يرالتشيمي_سقلا_TYPE_تشيكينج` | `eralchemy.sqla.TYPE_CHECKING` | ثابت |
| `يرالتشيمي_كست_DOT_FONT_TAGS` | `eralchemy.cst.DOT_FONT_TAGS` | ثابت |
| `يرالتشيمي_كست_DOT_GRAPH_بيجينينج` | `eralchemy.cst.DOT_GRAPH_BEGINNING` | ثابت |
| `يرالتشيمي_كست_DOT_ROW_TAGS` | `eralchemy.cst.DOT_ROW_TAGS` | ثابت |
| `يرالتشيمي_كست_DOT_TABLE` | `eralchemy.cst.DOT_TABLE` | ثابت |
| `يرالتشيمي_كست_ماركدون_TITLE` | `eralchemy.cst.MARKDOWN_TITLE` | ثابت |
| `يرالتشيمي_مين_USE_بيجرافيز` | `eralchemy.main.USE_PYGRAPHVIZ` | ثابت |
| `يرالتشيمي_مين_جرافيز_افيلابل` | `eralchemy.main.GRAPHVIZ_AVAILABLE` | ثابت |
| `يرالتشيمي_هيلبيرس_TYPE_تشيكينج` | `eralchemy.helpers.TYPE_CHECKING` | ثابت |
