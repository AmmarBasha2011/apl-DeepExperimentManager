"""مولّد تلقائياً — مكتبة DeepExperimentManager لـ APL.

مكتبة DeepExperimentManager للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية DeepExperimentManager، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEEPEXPERIMENTMANAGER_FUNCS = {
    "مكتبة_إعداد_حمّل_إعداد": "DeepExperimentManager.config.load_config",
    "مكتبة_تاسكس_أساس_تاسك": "DeepExperimentManager.tasks.BaseTask",
    "مكتبة_تاسكس_أساس_تاسك_ينفيرينك": "DeepExperimentManager.tasks.BaseTask.inference",
    "مكتبة_تاسكس_جينيراتيون_تاسك": "DeepExperimentManager.tasks.GenerationTask",
    "مكتبة_تاسكس_جينيراتيون_تاسك_ينفيرينك": "DeepExperimentManager.tasks.GenerationTask.inference",
    "مكتبة_تاسكس_ريجريسيون_تاسك": "DeepExperimentManager.tasks.RegressionTask",
    "مكتبة_تاسكس_ريجريسيون_تاسك_ينفيرينك": "DeepExperimentManager.tasks.RegressionTask.inference",
    "مكتبة_تاسكس_سيجمينتاتيون_تاسك": "DeepExperimentManager.tasks.SegmentationTask",
    "مكتبة_تاسكس_سيجمينتاتيون_تاسك_ينفيرينك": "DeepExperimentManager.tasks.SegmentationTask.inference",
    "مكتبة_تاسكس_كلاسيفيكاتيون_تاسك": "DeepExperimentManager.tasks.ClassificationTask",
    "مكتبة_تاسكس_كلاسيفيكاتيون_تاسك_ينفيرينك": "DeepExperimentManager.tasks.ClassificationTask.inference",
    "مكتبة_تاسكس_مولتي_لابيل_كلاسيفيكاتيون_تاسك": "DeepExperimentManager.tasks.MultiLabelClassificationTask",
    "مكتبة_تاسكس_مولتي_لابيل_كلاسيفيكاتيون_تاسك_ينفيرينك": "DeepExperimentManager.tasks.MultiLabelClassificationTask.inference",
    "مكتبة_تاسكس_وبجيكت_ديتيكتيون_تاسك": "DeepExperimentManager.tasks.ObjectDetectionTask",
    "مكتبة_تاسكس_وبجيكت_ديتيكتيون_تاسك_ينفيرينك": "DeepExperimentManager.tasks.ObjectDetectionTask.inference",
    "مكتبة_تاسكس_وقت_سيريس_فوريكاستينج_تاسك": "DeepExperimentManager.tasks.TimeSeriesForecastingTask",
    "مكتبة_تاسكس_وقت_سيريس_فوريكاستينج_تاسك_ينفيرينك": "DeepExperimentManager.tasks.TimeSeriesForecastingTask.inference",
    "مكتبة_ترينير_ترينير": "DeepExperimentManager.trainer.Trainer",
    "مكتبة_ترينير_ترينير_ترين": "DeepExperimentManager.trainer.Trainer.train",
    "مكتبة_ترينير_ترينير_جلب_ريسولتس": "DeepExperimentManager.trainer.Trainer.get_results",
    "مكتبة_ترينير_ترينير_فاليدات": "DeepExperimentManager.trainer.Trainer.validate",
    "مكتبة_تيستير_تيستير": "DeepExperimentManager.tester.Tester",
    "مكتبة_تيستير_تيستير_تيست": "DeepExperimentManager.tester.Tester.test",
    "مكتبة_تيستير_تيستير_جلب_ريسولتس": "DeepExperimentManager.tester.Tester.get_results",
    "مكتبة_داتاسيتس_جلب_بريبروسيسينج": "DeepExperimentManager.datasets.get_preprocessing",
    "مكتبة_داتاسيتس_جلب_داتاسيتس": "DeepExperimentManager.datasets.get_datasets",
    "مكتبة_داتاسيتس_هل_تورتشفيسيون_ترانسفورم_وبجيكت": "DeepExperimentManager.datasets.is_torchvision_transform_object",
    "مكتبة_داتاسيتس_هل_ن_سيكوينتيال_ور_سكريبتيد": "DeepExperimentManager.datasets.is_nn_sequential_or_scripted",
    "مكتبة_فيسواليزاتيون_بلوت_ريجريسيون": "DeepExperimentManager.visualization.plot_regression",
    "مكتبة_فيسواليزاتيون_بلوت_لوسيس": "DeepExperimentManager.visualization.plot_losses",
    "مكتبة_ماناجير_يكسبيريمينت_ماناجير": "DeepExperimentManager.manager.ExperimentManager",
    "مكتبة_ماناجير_يكسبيريمينت_ماناجير_شغّل_يكسبيريمينت": "DeepExperimentManager.manager.ExperimentManager.run_experiment",
    "مكتبة_وتيلس_ساف_تشيكبوينت": "DeepExperimentManager.utils.save_checkpoint",
    "مكتبة_وتيلس_ضبط_سيد": "DeepExperimentManager.utils.set_seed",
    "مكتبة_وتيلس_عدد_باراميتيرس": "DeepExperimentManager.utils.count_parameters",
}

DEEPEXPERIMENTMANAGER_CONSTS = {
}

IMPORT_MODULES = ['DeepExperimentManager', 'DeepExperimentManager.config', 'DeepExperimentManager.datasets', 'DeepExperimentManager.manager', 'DeepExperimentManager.tasks', 'DeepExperimentManager.tester', 'DeepExperimentManager.trainer', 'DeepExperimentManager.utils', 'DeepExperimentManager.visualization']
IMPORT_CHECK = r"(?<![\w.])(?:DeepExperimentManager)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEEPEXPERIMENTMANAGER_HELP = [
    "# DeepExperimentManager - مكتبة DeepExperimentManager للغة APL",
]

_DEEPEXPERIMENTMANAGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _DeepExperimentManager_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEEPEXPERIMENTMANAGER_CONSTS:
        return DEEPEXPERIMENTMANAGER_CONSTS[word]
    if word in DEEPEXPERIMENTMANAGER_FUNCS:
        return DEEPEXPERIMENTMANAGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEEPEXPERIMENTMANAGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEEPEXPERIMENTMANAGER_TOKEN.sub(_DeepExperimentManager_replace, text)
