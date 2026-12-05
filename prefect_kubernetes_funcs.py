"""مولّد تلقائياً — مكتبة prefect_kubernetes لـ APL.

مكتبة prefect_kubernetes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prefect_kubernetes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PREFECT_KUBERNETES_FUNCS = {
    "بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب": "prefect_kubernetes.jobs.KubernetesJob",
    "بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_اتريجير": "prefect_kubernetes.jobs.KubernetesJob.atrigger",
    "بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_تريجير": "prefect_kubernetes.jobs.KubernetesJob.trigger",
    "بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_شغّل": "prefect_kubernetes.jobs.KubernetesJobRun",
    "بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_شغّل_افيتش_نتيجة": "prefect_kubernetes.jobs.KubernetesJobRun.afetch_result",
    "بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_شغّل_انتظار_فور_كومبليتيون": "prefect_kubernetes.jobs.KubernetesJobRun.wait_for_completion",
    "بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_شغّل_اويت_فور_كومبليتيون": "prefect_kubernetes.jobs.KubernetesJobRun.await_for_completion",
    "بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_شغّل_فيتش_نتيجة": "prefect_kubernetes.jobs.KubernetesJobRun.fetch_result",
    "بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_فاليدات_كريدينتيالس": "prefect_kubernetes.jobs.KubernetesJob.validate_credentials",
    "بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_فروم_يامل_ملف": "prefect_kubernetes.jobs.KubernetesJob.from_yaml_file",
    "بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_موديل_بوست_ينيت": "prefect_kubernetes.jobs.KubernetesJob.model_post_init",
    "بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوس_ك_8_س_بود": "prefect_kubernetes.diagnostics.diagnose_k8s_pod",
    "بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_كاتيجوري": "prefect_kubernetes.diagnostics.DiagnosisCategory",
    "بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_ليفيل": "prefect_kubernetes.diagnostics.DiagnosisLevel",
    "بريفيكت_كوبيرنيتيس_دياجنوستيكس_ينفراستروكتور_دياجنوسيس": "prefect_kubernetes.diagnostics.InfrastructureDiagnosis",
    "بريفيكت_كوبيرنيتيس_ديكوراتورس_كوبيرنيتيس": "prefect_kubernetes.decorators.kubernetes",
    "بريفيكت_كوبيرنيتيس_سيتينجس_كوبيرنيتيس_سيتينجس": "prefect_kubernetes.settings.KubernetesSettings",
    "بريفيكت_كوبيرنيتيس_سيتينجس_كوبيرنيتيس_وبسيرفير_سيتينجس": "prefect_kubernetes.settings.KubernetesObserverSettings",
    "بريفيكت_كوبيرنيتيس_سيتينجس_كوبيرنيتيس_وركير_إنشاء_جوب_إعادة_محاولة_سيتينجس": "prefect_kubernetes.settings.KubernetesWorkerCreateJobRetrySettings",
    "بريفيكت_كوبيرنيتيس_سيتينجس_كوبيرنيتيس_وركير_سيتينجس": "prefect_kubernetes.settings.KubernetesWorkerSettings",
    "بريفيكت_كوبيرنيتيس_كريدينتيالس_أساس_كوبيرنيتيس_كريدينتيالس": "prefect_kubernetes.credentials.BaseKubernetesCredentials",
    "بريفيكت_كوبيرنيتيس_كريدينتيالس_أساس_كوبيرنيتيس_كريدينتيالس_جلب_ريساورك_سبيسيفيك_كلينت": "prefect_kubernetes.credentials.BaseKubernetesCredentials.get_resource_specific_client",
    "بريفيكت_كوبيرنيتيس_كريدينتيالس_أساس_كوبيرنيتيس_كريدينتيالس_جلب_كلينت": "prefect_kubernetes.credentials.BaseKubernetesCredentials.get_client",
    "بريفيكت_كوبيرنيتيس_كريدينتيالس_أساس_كوبيرنيتيس_كريدينتيالس_موديل_بوست_ينيت": "prefect_kubernetes.credentials.BaseKubernetesCredentials.model_post_init",
    "بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_ابي_مفتاح_كريدينتيالس": "prefect_kubernetes.credentials.KubernetesApiKeyCredentials",
    "بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_ابي_مفتاح_كريدينتيالس_جلب_كلينت": "prefect_kubernetes.credentials.KubernetesApiKeyCredentials.get_client",
    "بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_ابي_مفتاح_كريدينتيالس_موديل_بوست_ينيت": "prefect_kubernetes.credentials.KubernetesApiKeyCredentials.model_post_init",
    "بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كريدينتيالس": "prefect_kubernetes.credentials.KubernetesCredentials",
    "بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كريدينتيالس_جلب_ريساورك_سبيسيفيك_كلينت": "prefect_kubernetes.credentials.KubernetesCredentials.get_resource_specific_client",
    "بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كريدينتيالس_جلب_كلينت": "prefect_kubernetes.credentials.KubernetesCredentials.get_client",
    "بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كريدينتيالس_موديل_بوست_ينيت": "prefect_kubernetes.credentials.KubernetesCredentials.model_post_init",
    "بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كلوستير_إعداد": "prefect_kubernetes.credentials.KubernetesClusterConfig",
    "بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كلوستير_إعداد_بارس_يامل_إعداد": "prefect_kubernetes.credentials.KubernetesClusterConfig.parse_yaml_config",
    "بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كلوستير_إعداد_جلب_ابي_كلينت": "prefect_kubernetes.credentials.KubernetesClusterConfig.get_api_client",
    "بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كلوستير_إعداد_فروم_ملف": "prefect_kubernetes.credentials.KubernetesClusterConfig.from_file",
    "بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كلوستير_إعداد_كونفيجور_كلينت": "prefect_kubernetes.credentials.KubernetesClusterConfig.configure_client",
    "بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كلوستير_إعداد_موديل_بوست_ينيت": "prefect_kubernetes.credentials.KubernetesClusterConfig.model_post_init",
    "بريفيكت_كوبيرنيتيس_وبسيرفير_إيقاف_وبسيرفير": "prefect_kubernetes.observer.stop_observer",
    "بريفيكت_كوبيرنيتيس_وبسيرفير_بدء_وبسيرفير": "prefect_kubernetes.observer.start_observer",
    "بريفيكت_كوبيرنيتيس_وبسيرفير_كلينوب_فن": "prefect_kubernetes.observer.cleanup_fn",
    "بريفيكت_كوبيرنيتيس_وبسيرفير_كونفيجور": "prefect_kubernetes.observer.configure",
    "بريفيكت_كوبيرنيتيس_وبسيرفير_ينيتياليز_كلينتس": "prefect_kubernetes.observer.initialize_clients",
    "بريفيكت_كوبيرنيتيس_وتيليتيس_كيب_اليف_كلينت_ريكويست": "prefect_kubernetes.utilities.KeepAliveClientRequest",
    "بريفيكت_كوبيرنيتيس_وتيليتيس_كيب_اليف_كلينت_ريكويست_سيند": "prefect_kubernetes.utilities.KeepAliveClientRequest.send",
    "بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_ريجيستري_كريدينتيالس": "prefect_kubernetes.worker.KubernetesRegistryCredentials",
    "بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_ريجيستري_كريدينتيالس_إلى_دوكير_إعداد_جسون": "prefect_kubernetes.worker.KubernetesRegistryCredentials.to_docker_config_json",
    "بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير": "prefect_kubernetes.worker.KubernetesWorker",
    "بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير_تيردون": "prefect_kubernetes.worker.KubernetesWorker.teardown",
    "بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير_جوب_كونفيجوراتيون": "prefect_kubernetes.worker.KubernetesWorkerJobConfiguration",
    "بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير_جوب_كونفيجوراتيون_بريبار_فور_فلو_شغّل": "prefect_kubernetes.worker.KubernetesWorkerJobConfiguration.prepare_for_flow_run",
    "بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير_جوب_كونفيجوراتيون_جلب_ينفيرونمينت_فاريابل_قيمة": "prefect_kubernetes.worker.KubernetesWorkerJobConfiguration.get_environment_variable_value",
    "بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير_جوب_كونفيجوراتيون_موديل_بوست_ينيت": "prefect_kubernetes.worker.KubernetesWorkerJobConfiguration.model_post_init",
    "بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير_شغّل": "prefect_kubernetes.worker.KubernetesWorker.run",
    "بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير_فاريابليس": "prefect_kubernetes.worker.KubernetesWorkerVariables",
    "بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير_كيل_ينفراستروكتور": "prefect_kubernetes.worker.KubernetesWorker.kill_infrastructure",
    "بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير_نتيجة": "prefect_kubernetes.worker.KubernetesWorkerResult",
    "بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_يماج_بول_بوليسي": "prefect_kubernetes.worker.KubernetesImagePullPolicy",
    "بريفيكت_كوبيرنيتيس_يكسيبتيونس_كوبيرنيتيس_جوب_ديفينيتيون_خطأ": "prefect_kubernetes.exceptions.KubernetesJobDefinitionError",
    "بريفيكت_كوبيرنيتيس_يكسيبتيونس_كوبيرنيتيس_جوب_فيليد_خطأ": "prefect_kubernetes.exceptions.KubernetesJobFailedError",
    "بريفيكت_كوبيرنيتيس_يكسيبتيونس_كوبيرنيتيس_جوب_مهلة_خطأ": "prefect_kubernetes.exceptions.KubernetesJobTimeoutError",
    "بريفيكت_كوبيرنيتيس_يكسيبتيونس_كوبيرنيتيس_ريساورك_نوت_فاوند_خطأ": "prefect_kubernetes.exceptions.KubernetesResourceNotFoundError",
}

PREFECT_KUBERNETES_CONSTS = {
    "بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_كاتيجوري_CRASH_LOOP_باكوف": "prefect_kubernetes.diagnostics.DiagnosisCategory.CRASH_LOOP_BACKOFF",
    "بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_كاتيجوري_IMAGE_PULL_ERROR": "prefect_kubernetes.diagnostics.DiagnosisCategory.IMAGE_PULL_ERROR",
    "بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_كاتيجوري_OOM_كيليد": "prefect_kubernetes.diagnostics.DiagnosisCategory.OOM_KILLED",
    "بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_كاتيجوري_ونستشيدولابل": "prefect_kubernetes.diagnostics.DiagnosisCategory.UNSCHEDULABLE",
    "بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_كاتيجوري_ونستشيدولابل_NODE_افينيتي": "prefect_kubernetes.diagnostics.DiagnosisCategory.UNSCHEDULABLE_NODE_AFFINITY",
    "بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_كاتيجوري_ونستشيدولابل_TAINT": "prefect_kubernetes.diagnostics.DiagnosisCategory.UNSCHEDULABLE_TAINT",
    "بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_كاتيجوري_ونستشيدولابل_ينسوفيسينت_ريساورسيس": "prefect_kubernetes.diagnostics.DiagnosisCategory.UNSCHEDULABLE_INSUFFICIENT_RESOURCES",
    "بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_كاتيجوري_يفيكتيد": "prefect_kubernetes.diagnostics.DiagnosisCategory.EVICTED",
    "بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_ليفيل_ERROR": "prefect_kubernetes.diagnostics.DiagnosisLevel.ERROR",
    "بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_ليفيل_INFO": "prefect_kubernetes.diagnostics.DiagnosisLevel.INFO",
    "بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_ليفيل_وارنينج": "prefect_kubernetes.diagnostics.DiagnosisLevel.WARNING",
    "بريفيكت_كوبيرنيتيس_ديكوراتورس_TYPE_تشيكينج": "prefect_kubernetes.decorators.TYPE_CHECKING",
    "بريفيكت_كوبيرنيتيس_وركير_JOB_سيكريت_كلينوب_مهلة_ثوانٍ": "prefect_kubernetes.worker.JOB_SECRET_CLEANUP_TIMEOUT_SECONDS",
    "بريفيكت_كوبيرنيتيس_وركير_TYPE_تشيكينج": "prefect_kubernetes.worker.TYPE_CHECKING",
}

IMPORT_MODULES = ['prefect_kubernetes', 'prefect_kubernetes.credentials', 'prefect_kubernetes.decorators', 'prefect_kubernetes.diagnostics', 'prefect_kubernetes.exceptions', 'prefect_kubernetes.jobs', 'prefect_kubernetes.observer', 'prefect_kubernetes.settings', 'prefect_kubernetes.utilities', 'prefect_kubernetes.worker']
IMPORT_CHECK = r"(?<![\w.])(?:prefect_kubernetes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PREFECT_KUBERNETES_HELP = [
    "# prefect_kubernetes - مكتبة prefect_kubernetes للغة APL",
]

_PREFECT_KUBERNETES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prefect_kubernetes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PREFECT_KUBERNETES_CONSTS:
        return PREFECT_KUBERNETES_CONSTS[word]
    if word in PREFECT_KUBERNETES_FUNCS:
        return PREFECT_KUBERNETES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PREFECT_KUBERNETES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PREFECT_KUBERNETES_TOKEN.sub(_prefect_kubernetes_replace, text)
