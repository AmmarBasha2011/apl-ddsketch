Last updated: 2026-12-04

# مكتبة ddsketch للغة APL

مكتبة ddsketch للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ddsketch`.

## التثبيت

```
عمار مكتبة تحميل ddsketch
```

أو من داخل مشروعك:

```apl
استورد ddsketch
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ddsketch`، فلازم تكون متسطبة:

```
pip install ddsketch
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 41، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دسكيتش_ب_بروتو_DD_سكيتش_بروتو` | `ddsketch.pb.proto.DDSketchProto` | دالة |
| `دسكيتش_ب_بروتو_DD_سكيتش_بروتو_إلى_بروتو` | `ddsketch.pb.proto.DDSketchProto.to_proto` | دالة |
| `دسكيتش_ب_بروتو_DD_سكيتش_بروتو_فروم_بروتو` | `ddsketch.pb.proto.DDSketchProto.from_proto` | دالة |
| `دسكيتش_ب_بروتو_ستور_بروتو` | `ddsketch.pb.proto.StoreProto` | دالة |
| `دسكيتش_ب_بروتو_ستور_بروتو_إلى_بروتو` | `ddsketch.pb.proto.StoreProto.to_proto` | دالة |
| `دسكيتش_ب_بروتو_ستور_بروتو_فروم_بروتو` | `ddsketch.pb.proto.StoreProto.from_proto` | دالة |
| `دسكيتش_ب_بروتو_مفتاح_مابينج_بروتو` | `ddsketch.pb.proto.KeyMappingProto` | دالة |
| `دسكيتش_ب_بروتو_مفتاح_مابينج_بروتو_إلى_بروتو` | `ddsketch.pb.proto.KeyMappingProto.to_proto` | دالة |
| `دسكيتش_ب_بروتو_مفتاح_مابينج_بروتو_فروم_بروتو` | `ddsketch.pb.proto.KeyMappingProto.from_proto` | دالة |
| `دسكيتش_دسكيتش_DD_سكيتش` | `ddsketch.ddsketch.DDSketch` | دالة |
| `دسكيتش_دسكيتش_أساس_DD_سكيتش` | `ddsketch.ddsketch.BaseDDSketch` | دالة |
| `دسكيتش_دسكيتش_أساس_DD_سكيتش_أضف` | `ddsketch.ddsketch.BaseDDSketch.add` | دالة |
| `دسكيتش_دسكيتش_أساس_DD_سكيتش_جلب_كوانتيل_قيمة` | `ddsketch.ddsketch.BaseDDSketch.get_quantile_value` | دالة |
| `دسكيتش_دسكيتش_أساس_DD_سكيتش_ميرج` | `ddsketch.ddsketch.BaseDDSketch.merge` | دالة |
| `دسكيتش_دسكيتش_سجل_كولابسينج_لويست_دينس_DD_سكيتش` | `ddsketch.ddsketch.LogCollapsingLowestDenseDDSketch` | دالة |
| `دسكيتش_دسكيتش_سجل_كولابسينج_هيغيست_دينس_DD_سكيتش` | `ddsketch.ddsketch.LogCollapsingHighestDenseDDSketch` | دالة |
| `دسكيتش_ستور_دينس_ستور` | `ddsketch.store.DenseStore` | دالة |
| `دسكيتش_ستور_دينس_ستور_أضف` | `ddsketch.store.DenseStore.add` | دالة |
| `دسكيتش_ستور_دينس_ستور_انسخ` | `ddsketch.store.DenseStore.copy` | دالة |
| `دسكيتش_ستور_دينس_ستور_طول` | `ddsketch.store.DenseStore.length` | دالة |
| `دسكيتش_ستور_دينس_ستور_مفتاح_عند_رانك` | `ddsketch.store.DenseStore.key_at_rank` | دالة |
| `دسكيتش_ستور_دينس_ستور_ميرج` | `ddsketch.store.DenseStore.merge` | دالة |
| `دسكيتش_ستور_ستور` | `ddsketch.store.Store` | دالة |
| `دسكيتش_ستور_ستور_أضف` | `ddsketch.store.Store.add` | دالة |
| `دسكيتش_ستور_ستور_انسخ` | `ddsketch.store.Store.copy` | دالة |
| `دسكيتش_ستور_ستور_طول` | `ddsketch.store.Store.length` | دالة |
| `دسكيتش_ستور_ستور_مفتاح_عند_رانك` | `ddsketch.store.Store.key_at_rank` | دالة |
| `دسكيتش_ستور_ستور_ميرج` | `ddsketch.store.Store.merge` | دالة |
| `دسكيتش_ستور_كولابسينج_لويست_دينس_ستور` | `ddsketch.store.CollapsingLowestDenseStore` | دالة |
| `دسكيتش_ستور_كولابسينج_لويست_دينس_ستور_انسخ` | `ddsketch.store.CollapsingLowestDenseStore.copy` | دالة |
| `دسكيتش_ستور_كولابسينج_لويست_دينس_ستور_ميرج` | `ddsketch.store.CollapsingLowestDenseStore.merge` | دالة |
| `دسكيتش_ستور_كولابسينج_هيغيست_دينس_ستور` | `ddsketch.store.CollapsingHighestDenseStore` | دالة |
| `دسكيتش_ستور_كولابسينج_هيغيست_دينس_ستور_انسخ` | `ddsketch.store.CollapsingHighestDenseStore.copy` | دالة |
| `دسكيتش_ستور_كولابسينج_هيغيست_دينس_ستور_ميرج` | `ddsketch.store.CollapsingHighestDenseStore.merge` | دالة |
| `دسكيتش_مابينج_كوبيكالي_ينتيربولاتيد_مابينج` | `ddsketch.mapping.CubicallyInterpolatedMapping` | دالة |
| `دسكيتش_مابينج_لوجاريثميك_مابينج` | `ddsketch.mapping.LogarithmicMapping` | دالة |
| `دسكيتش_مابينج_لينيرلي_ينتيربولاتيد_مابينج` | `ddsketch.mapping.LinearlyInterpolatedMapping` | دالة |
| `دسكيتش_مابينج_مفتاح_مابينج` | `ddsketch.mapping.KeyMapping` | دالة |
| `دسكيتش_مابينج_مفتاح_مابينج_فروم_جاما_وفسيت` | `ddsketch.mapping.KeyMapping.from_gamma_offset` | دالة |
| `دسكيتش_مابينج_مفتاح_مابينج_قيمة` | `ddsketch.mapping.KeyMapping.value` | دالة |
| `دسكيتش_مابينج_مفتاح_مابينج_مفتاح` | `ddsketch.mapping.KeyMapping.key` | دالة |
| `دسكيتش_دسكيتش_افتراضي_BIN_LIMIT` | `ddsketch.ddsketch.DEFAULT_BIN_LIMIT` | ثابت |
| `دسكيتش_دسكيتش_افتراضي_REL_ACC` | `ddsketch.ddsketch.DEFAULT_REL_ACC` | ثابت |
| `دسكيتش_ستور_CHUNK_SIZE` | `ddsketch.store.CHUNK_SIZE` | ثابت |
| `دسكيتش_مابينج_كوبيكالي_ينتيربولاتيد_مابينج_A` | `ddsketch.mapping.CubicallyInterpolatedMapping.A` | ثابت |
| `دسكيتش_مابينج_كوبيكالي_ينتيربولاتيد_مابينج_B` | `ddsketch.mapping.CubicallyInterpolatedMapping.B` | ثابت |
| `دسكيتش_مابينج_كوبيكالي_ينتيربولاتيد_مابينج_C` | `ddsketch.mapping.CubicallyInterpolatedMapping.C` | ثابت |
