# مكتبة DeepExperimentManager للغة APL

مكتبة DeepExperimentManager للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `DeepExperimentManager`.

## التثبيت

```
عمار مكتبة تحميل DeepExperimentManager
```

أو من داخل مشروعك:

```apl
استورد DeepExperimentManager
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `DeepExperimentManager`، فلازم تكون متسطبة:

```
pip install DeepExperimentManager
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 35، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_إعداد_حمّل_إعداد` | `DeepExperimentManager.config.load_config` | دالة |
| `مكتبة_تاسكس_أساس_تاسك` | `DeepExperimentManager.tasks.BaseTask` | دالة |
| `مكتبة_تاسكس_أساس_تاسك_ينفيرينك` | `DeepExperimentManager.tasks.BaseTask.inference` | دالة |
| `مكتبة_تاسكس_جينيراتيون_تاسك` | `DeepExperimentManager.tasks.GenerationTask` | دالة |
| `مكتبة_تاسكس_جينيراتيون_تاسك_ينفيرينك` | `DeepExperimentManager.tasks.GenerationTask.inference` | دالة |
| `مكتبة_تاسكس_ريجريسيون_تاسك` | `DeepExperimentManager.tasks.RegressionTask` | دالة |
| `مكتبة_تاسكس_ريجريسيون_تاسك_ينفيرينك` | `DeepExperimentManager.tasks.RegressionTask.inference` | دالة |
| `مكتبة_تاسكس_سيجمينتاتيون_تاسك` | `DeepExperimentManager.tasks.SegmentationTask` | دالة |
| `مكتبة_تاسكس_سيجمينتاتيون_تاسك_ينفيرينك` | `DeepExperimentManager.tasks.SegmentationTask.inference` | دالة |
| `مكتبة_تاسكس_كلاسيفيكاتيون_تاسك` | `DeepExperimentManager.tasks.ClassificationTask` | دالة |
| `مكتبة_تاسكس_كلاسيفيكاتيون_تاسك_ينفيرينك` | `DeepExperimentManager.tasks.ClassificationTask.inference` | دالة |
| `مكتبة_تاسكس_مولتي_لابيل_كلاسيفيكاتيون_تاسك` | `DeepExperimentManager.tasks.MultiLabelClassificationTask` | دالة |
| `مكتبة_تاسكس_مولتي_لابيل_كلاسيفيكاتيون_تاسك_ينفيرينك` | `DeepExperimentManager.tasks.MultiLabelClassificationTask.inference` | دالة |
| `مكتبة_تاسكس_وبجيكت_ديتيكتيون_تاسك` | `DeepExperimentManager.tasks.ObjectDetectionTask` | دالة |
| `مكتبة_تاسكس_وبجيكت_ديتيكتيون_تاسك_ينفيرينك` | `DeepExperimentManager.tasks.ObjectDetectionTask.inference` | دالة |
| `مكتبة_تاسكس_وقت_سيريس_فوريكاستينج_تاسك` | `DeepExperimentManager.tasks.TimeSeriesForecastingTask` | دالة |
| `مكتبة_تاسكس_وقت_سيريس_فوريكاستينج_تاسك_ينفيرينك` | `DeepExperimentManager.tasks.TimeSeriesForecastingTask.inference` | دالة |
| `مكتبة_ترينير_ترينير` | `DeepExperimentManager.trainer.Trainer` | دالة |
| `مكتبة_ترينير_ترينير_ترين` | `DeepExperimentManager.trainer.Trainer.train` | دالة |
| `مكتبة_ترينير_ترينير_جلب_ريسولتس` | `DeepExperimentManager.trainer.Trainer.get_results` | دالة |
| `مكتبة_ترينير_ترينير_فاليدات` | `DeepExperimentManager.trainer.Trainer.validate` | دالة |
| `مكتبة_تيستير_تيستير` | `DeepExperimentManager.tester.Tester` | دالة |
| `مكتبة_تيستير_تيستير_تيست` | `DeepExperimentManager.tester.Tester.test` | دالة |
| `مكتبة_تيستير_تيستير_جلب_ريسولتس` | `DeepExperimentManager.tester.Tester.get_results` | دالة |
| `مكتبة_داتاسيتس_جلب_بريبروسيسينج` | `DeepExperimentManager.datasets.get_preprocessing` | دالة |
| `مكتبة_داتاسيتس_جلب_داتاسيتس` | `DeepExperimentManager.datasets.get_datasets` | دالة |
| `مكتبة_داتاسيتس_هل_تورتشفيسيون_ترانسفورم_وبجيكت` | `DeepExperimentManager.datasets.is_torchvision_transform_object` | دالة |
| `مكتبة_داتاسيتس_هل_ن_سيكوينتيال_ور_سكريبتيد` | `DeepExperimentManager.datasets.is_nn_sequential_or_scripted` | دالة |
| `مكتبة_فيسواليزاتيون_بلوت_ريجريسيون` | `DeepExperimentManager.visualization.plot_regression` | دالة |
| `مكتبة_فيسواليزاتيون_بلوت_لوسيس` | `DeepExperimentManager.visualization.plot_losses` | دالة |
| `مكتبة_ماناجير_يكسبيريمينت_ماناجير` | `DeepExperimentManager.manager.ExperimentManager` | دالة |
| `مكتبة_ماناجير_يكسبيريمينت_ماناجير_شغّل_يكسبيريمينت` | `DeepExperimentManager.manager.ExperimentManager.run_experiment` | دالة |
| `مكتبة_وتيلس_ساف_تشيكبوينت` | `DeepExperimentManager.utils.save_checkpoint` | دالة |
| `مكتبة_وتيلس_ضبط_سيد` | `DeepExperimentManager.utils.set_seed` | دالة |
| `مكتبة_وتيلس_عدد_باراميتيرس` | `DeepExperimentManager.utils.count_parameters` | دالة |
