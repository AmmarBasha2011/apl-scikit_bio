# مكتبة scikit_bio للغة APL

مكتبة skbio للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `skbio`.

## التثبيت

```
عمار مكتبة تحميل scikit_bio
```

أو من داخل مشروعك:

```apl
استورد skbio
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `skbio`، فلازم تكون متسطبة:

```
pip install scikit-bio
```

## الكلمات اللي بتضيفها

**74 عنصراً عربياً** (الدوال: 68، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سكبيو_إحصاءات_بوير_بيريد_سوبسامبليس` | `skbio.stats.power.paired_subsamples` | دالة |
| `سكبيو_إحصاءات_بوير_سوبسامبل_بوير` | `skbio.stats.power.subsample_power` | دالة |
| `سكبيو_إحصاءات_بوير_سوبسامبل_بيريد_بوير` | `skbio.stats.power.subsample_paired_power` | دالة |
| `سكبيو_إحصاءات_بوير_كونفيدينك_باوند` | `skbio.stats.power.confidence_bound` | دالة |
| `سكبيو_إحصاءات_جرادينت_أول_فرق_جرادينت_ANOVA` | `skbio.stats.gradient.FirstDifferenceGradientANOVA` | دالة |
| `سكبيو_إحصاءات_جرادينت_تراجيكتوري_جرادينت_ANOVA` | `skbio.stats.gradient.TrajectoryGradientANOVA` | دالة |
| `سكبيو_إحصاءات_جرادينت_جرادينت_ANOVA` | `skbio.stats.gradient.GradientANOVA` | دالة |
| `سكبيو_إحصاءات_جرادينت_جرادينت_ANOVA_جلب_تراجيكتوريس` | `skbio.stats.gradient.GradientANOVA.get_trajectories` | دالة |
| `سكبيو_إحصاءات_جرادينت_جرادينت_ANOVA_ريسولتس` | `skbio.stats.gradient.GradientANOVAResults` | دالة |
| `سكبيو_إحصاءات_جرادينت_جرادينت_ANOVA_ريسولتس_إلى_فيليس` | `skbio.stats.gradient.GradientANOVAResults.to_files` | دالة |
| `سكبيو_إحصاءات_جرادينت_جمّع_ريسولتس` | `skbio.stats.gradient.GroupResults` | دالة |
| `سكبيو_إحصاءات_جرادينت_جمّع_ريسولتس_إلى_فيليس` | `skbio.stats.gradient.GroupResults.to_files` | دالة |
| `سكبيو_إحصاءات_جرادينت_كاتيجوري_ريسولتس` | `skbio.stats.gradient.CategoryResults` | دالة |
| `سكبيو_إحصاءات_جرادينت_كاتيجوري_ريسولتس_إلى_فيليس` | `skbio.stats.gradient.CategoryResults.to_files` | دالة |
| `سكبيو_إحصاءات_جرادينت_متوسط_جرادينت_ANOVA` | `skbio.stats.gradient.AverageGradientANOVA` | دالة |
| `سكبيو_إحصاءات_جرادينت_نافذة_فرق_جرادينت_ANOVA` | `skbio.stats.gradient.WindowDifferenceGradientANOVA` | دالة |
| `سكبيو_تسلسل_ترانسيتيون_تن_93` | `skbio.sequence.transition.tn93` | دالة |
| `سكبيو_تسلسل_ترانسيتيون_جك_69` | `skbio.sequence.transition.jc69` | دالة |
| `سكبيو_تسلسل_ترانسيتيون_ف_81` | `skbio.sequence.transition.f81` | دالة |
| `سكبيو_تسلسل_ترانسيتيون_ك_2_ب` | `skbio.sequence.transition.k2p` | دالة |
| `سكبيو_تسلسل_ترانسيتيون_هكي_85` | `skbio.sequence.transition.hky85` | دالة |
| `سكبيو_تسلسل_ديستانك_بارالين` | `skbio.sequence.distance.paralin` | دالة |
| `سكبيو_تسلسل_ديستانك_بديست` | `skbio.sequence.distance.pdist` | دالة |
| `سكبيو_تسلسل_ديستانك_تن_93` | `skbio.sequence.distance.tn93` | دالة |
| `سكبيو_تسلسل_ديستانك_جك_69` | `skbio.sequence.distance.jc69` | دالة |
| `سكبيو_تسلسل_ديستانك_جك_69_كوريكت` | `skbio.sequence.distance.jc69_correct` | دالة |
| `سكبيو_تسلسل_ديستانك_ف_81` | `skbio.sequence.distance.f81` | دالة |
| `سكبيو_تسلسل_ديستانك_ف_84` | `skbio.sequence.distance.f84` | دالة |
| `سكبيو_تسلسل_ديستانك_ك_2_ب` | `skbio.sequence.distance.k2p` | دالة |
| `سكبيو_تسلسل_ديستانك_كمير_ديستانك` | `skbio.sequence.distance.kmer_distance` | دالة |
| `سكبيو_تسلسل_ديستانك_لوجديت` | `skbio.sequence.distance.logdet` | دالة |
| `سكبيو_تسلسل_ديستانك_هامينج` | `skbio.sequence.distance.hamming` | دالة |
| `سكبيو_ميتاداتا_أساس_هل_يد_هيدير` | `skbio.metadata.base.is_id_header` | دالة |
| `سكبيو_ميتاداتا_ميسينج_سيريس_يكستراكت_ميسينج` | `skbio.metadata.missing.series_extract_missing` | دالة |
| `سكبيو_ميتاداتا_ميسينج_سيريس_ينكود_ميسينج` | `skbio.metadata.missing.series_encode_missing` | دالة |
| `سكبيو_ميتاداتا_يو_ميتاداتا_ريدير` | `skbio.metadata.io.MetadataReader` | دالة |
| `سكبيو_ميتاداتا_يو_ميتاداتا_ريدير_اقرأ` | `skbio.metadata.io.MetadataReader.read` | دالة |
| `سكبيو_ميتاداتا_يو_ميتاداتا_ملف_خطأ` | `skbio.metadata.io.MetadataFileError` | دالة |
| `سكبيو_ميتاداتا_يو_ميتاداتا_وريتير` | `skbio.metadata.io.MetadataWriter` | دالة |
| `سكبيو_ميتاداتا_يو_ميتاداتا_وريتير_اكتب` | `skbio.metadata.io.MetadataWriter.write` | دالة |
| `سكبيو_وركفلو_ريكويريس` | `skbio.workflow.requires` | دالة |
| `سكبيو_وركفلو_ميثود` | `skbio.workflow.method` | دالة |
| `سكبيو_وركفلو_نوت_لاشيء` | `skbio.workflow.NotNone` | دالة |
| `سكبيو_وركفلو_نوت_يكسيكوتيد` | `skbio.workflow.NotExecuted` | دالة |
| `سكبيو_وركفلو_وركفلو` | `skbio.workflow.Workflow` | دالة |
| `سكبيو_وركفلو_وركفلو_ينيتياليز_حالة` | `skbio.workflow.Workflow.initialize_state` | دالة |
| `سكبيو_وركفلو_يكسيستس` | `skbio.workflow.Exists` | دالة |
| `سكبيو_يو_ديسكريبتورس_اقرأ` | `skbio.io.descriptors.Read` | دالة |
| `سكبيو_يو_ديسكريبتورس_اكتب` | `skbio.io.descriptors.Write` | دالة |
| `سكبيو_يو_ريجيستري_IO_ريجيستري` | `skbio.io.registry.IORegistry` | دالة |
| `سكبيو_يو_ريجيستري_IO_ريجيستري_أضف_فورمات` | `skbio.io.registry.IORegistry.add_format` | دالة |
| `سكبيو_يو_ريجيستري_IO_ريجيستري_إنشاء_فورمات` | `skbio.io.registry.IORegistry.create_format` | دالة |
| `سكبيو_يو_ريجيستري_IO_ريجيستري_احذف_فورمات` | `skbio.io.registry.IORegistry.remove_format` | دالة |
| `سكبيو_يو_ريجيستري_IO_ريجيستري_اقرأ` | `skbio.io.registry.IORegistry.read` | دالة |
| `سكبيو_يو_ريجيستري_IO_ريجيستري_اكتب` | `skbio.io.registry.IORegistry.write` | دالة |
| `سكبيو_يو_ريجيستري_IO_ريجيستري_جلب_ريدير` | `skbio.io.registry.IORegistry.get_reader` | دالة |
| `سكبيو_يو_ريجيستري_IO_ريجيستري_جلب_سنيفير` | `skbio.io.registry.IORegistry.get_sniffer` | دالة |
| `سكبيو_يو_ريجيستري_IO_ريجيستري_جلب_وريتير` | `skbio.io.registry.IORegistry.get_writer` | دالة |
| `سكبيو_يو_ريجيستري_IO_ريجيستري_سنيف` | `skbio.io.registry.IORegistry.sniff` | دالة |
| `سكبيو_يو_ريجيستري_IO_ريجيستري_قائمة_اقرأ_فورماتس` | `skbio.io.registry.IORegistry.list_read_formats` | دالة |
| `سكبيو_يو_ريجيستري_IO_ريجيستري_قائمة_اكتب_فورماتس` | `skbio.io.registry.IORegistry.list_write_formats` | دالة |
| `سكبيو_يو_ريجيستري_فورمات` | `skbio.io.registry.Format` | دالة |
| `سكبيو_يو_ريجيستري_فورمات_ريدير` | `skbio.io.registry.Format.reader` | دالة |
| `سكبيو_يو_ريجيستري_فورمات_سنيفير` | `skbio.io.registry.Format.sniffer` | دالة |
| `سكبيو_يو_ريجيستري_فورمات_وريتير` | `skbio.io.registry.Format.writer` | دالة |
| `سكبيو_يو_وتيل_افتح` | `skbio.io.util.open` | دالة |
| `سكبيو_يو_وتيل_افتح_فيليس` | `skbio.io.util.open_files` | دالة |
| `سكبيو_يو_وتيل_افتح_ملف` | `skbio.io.util.open_file` | دالة |
| `سكبيو_تسلسل_ترانسيتيون_TYPE_تشيكينج` | `skbio.sequence.transition.TYPE_CHECKING` | ثابت |
| `سكبيو_تسلسل_ديستانك_TYPE_تشيكينج` | `skbio.sequence.distance.TYPE_CHECKING` | ثابت |
| `سكبيو_ميتاداتا_أساس_فورماتيد_ID_هيديرس` | `skbio.metadata.base.FORMATTED_ID_HEADERS` | ثابت |
| `سكبيو_ميتاداتا_ميسينج_افتراضي_ميسينج` | `skbio.metadata.missing.DEFAULT_MISSING` | ثابت |
| `سكبيو_ميتاداتا_يو_افتراضي_ميسينج` | `skbio.metadata.io.DEFAULT_MISSING` | ثابت |
| `سكبيو_ميتاداتا_يو_فورماتيد_ID_هيديرس` | `skbio.metadata.io.FORMATTED_ID_HEADERS` | ثابت |
