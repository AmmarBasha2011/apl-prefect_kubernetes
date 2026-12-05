# مكتبة prefect_kubernetes للغة APL

مكتبة prefect_kubernetes للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `prefect_kubernetes`.

## التثبيت

```
عمار مكتبة تحميل prefect_kubernetes
```

أو من داخل مشروعك:

```apl
استورد prefect_kubernetes
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `prefect_kubernetes`، فلازم تكون متسطبة:

```
pip install prefect-kubernetes
```

## الكلمات اللي بتضيفها

**75 عنصراً عربياً** (الدوال: 61، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب` | `prefect_kubernetes.jobs.KubernetesJob` | دالة |
| `بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_اتريجير` | `prefect_kubernetes.jobs.KubernetesJob.atrigger` | دالة |
| `بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_تريجير` | `prefect_kubernetes.jobs.KubernetesJob.trigger` | دالة |
| `بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_شغّل` | `prefect_kubernetes.jobs.KubernetesJobRun` | دالة |
| `بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_شغّل_افيتش_نتيجة` | `prefect_kubernetes.jobs.KubernetesJobRun.afetch_result` | دالة |
| `بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_شغّل_انتظار_فور_كومبليتيون` | `prefect_kubernetes.jobs.KubernetesJobRun.wait_for_completion` | دالة |
| `بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_شغّل_اويت_فور_كومبليتيون` | `prefect_kubernetes.jobs.KubernetesJobRun.await_for_completion` | دالة |
| `بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_شغّل_فيتش_نتيجة` | `prefect_kubernetes.jobs.KubernetesJobRun.fetch_result` | دالة |
| `بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_فاليدات_كريدينتيالس` | `prefect_kubernetes.jobs.KubernetesJob.validate_credentials` | دالة |
| `بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_فروم_يامل_ملف` | `prefect_kubernetes.jobs.KubernetesJob.from_yaml_file` | دالة |
| `بريفيكت_كوبيرنيتيس_جوبس_كوبيرنيتيس_جوب_موديل_بوست_ينيت` | `prefect_kubernetes.jobs.KubernetesJob.model_post_init` | دالة |
| `بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوس_ك_8_س_بود` | `prefect_kubernetes.diagnostics.diagnose_k8s_pod` | دالة |
| `بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_كاتيجوري` | `prefect_kubernetes.diagnostics.DiagnosisCategory` | دالة |
| `بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_ليفيل` | `prefect_kubernetes.diagnostics.DiagnosisLevel` | دالة |
| `بريفيكت_كوبيرنيتيس_دياجنوستيكس_ينفراستروكتور_دياجنوسيس` | `prefect_kubernetes.diagnostics.InfrastructureDiagnosis` | دالة |
| `بريفيكت_كوبيرنيتيس_ديكوراتورس_كوبيرنيتيس` | `prefect_kubernetes.decorators.kubernetes` | دالة |
| `بريفيكت_كوبيرنيتيس_سيتينجس_كوبيرنيتيس_سيتينجس` | `prefect_kubernetes.settings.KubernetesSettings` | دالة |
| `بريفيكت_كوبيرنيتيس_سيتينجس_كوبيرنيتيس_وبسيرفير_سيتينجس` | `prefect_kubernetes.settings.KubernetesObserverSettings` | دالة |
| `بريفيكت_كوبيرنيتيس_سيتينجس_كوبيرنيتيس_وركير_إنشاء_جوب_إعادة_محاولة_سيتينجس` | `prefect_kubernetes.settings.KubernetesWorkerCreateJobRetrySettings` | دالة |
| `بريفيكت_كوبيرنيتيس_سيتينجس_كوبيرنيتيس_وركير_سيتينجس` | `prefect_kubernetes.settings.KubernetesWorkerSettings` | دالة |
| `بريفيكت_كوبيرنيتيس_كريدينتيالس_أساس_كوبيرنيتيس_كريدينتيالس` | `prefect_kubernetes.credentials.BaseKubernetesCredentials` | دالة |
| `بريفيكت_كوبيرنيتيس_كريدينتيالس_أساس_كوبيرنيتيس_كريدينتيالس_جلب_ريساورك_سبيسيفيك_كلينت` | `prefect_kubernetes.credentials.BaseKubernetesCredentials.get_resource_specific_client` | دالة |
| `بريفيكت_كوبيرنيتيس_كريدينتيالس_أساس_كوبيرنيتيس_كريدينتيالس_جلب_كلينت` | `prefect_kubernetes.credentials.BaseKubernetesCredentials.get_client` | دالة |
| `بريفيكت_كوبيرنيتيس_كريدينتيالس_أساس_كوبيرنيتيس_كريدينتيالس_موديل_بوست_ينيت` | `prefect_kubernetes.credentials.BaseKubernetesCredentials.model_post_init` | دالة |
| `بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_ابي_مفتاح_كريدينتيالس` | `prefect_kubernetes.credentials.KubernetesApiKeyCredentials` | دالة |
| `بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_ابي_مفتاح_كريدينتيالس_جلب_كلينت` | `prefect_kubernetes.credentials.KubernetesApiKeyCredentials.get_client` | دالة |
| `بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_ابي_مفتاح_كريدينتيالس_موديل_بوست_ينيت` | `prefect_kubernetes.credentials.KubernetesApiKeyCredentials.model_post_init` | دالة |
| `بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كريدينتيالس` | `prefect_kubernetes.credentials.KubernetesCredentials` | دالة |
| `بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كريدينتيالس_جلب_ريساورك_سبيسيفيك_كلينت` | `prefect_kubernetes.credentials.KubernetesCredentials.get_resource_specific_client` | دالة |
| `بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كريدينتيالس_جلب_كلينت` | `prefect_kubernetes.credentials.KubernetesCredentials.get_client` | دالة |
| `بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كريدينتيالس_موديل_بوست_ينيت` | `prefect_kubernetes.credentials.KubernetesCredentials.model_post_init` | دالة |
| `بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كلوستير_إعداد` | `prefect_kubernetes.credentials.KubernetesClusterConfig` | دالة |
| `بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كلوستير_إعداد_بارس_يامل_إعداد` | `prefect_kubernetes.credentials.KubernetesClusterConfig.parse_yaml_config` | دالة |
| `بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كلوستير_إعداد_جلب_ابي_كلينت` | `prefect_kubernetes.credentials.KubernetesClusterConfig.get_api_client` | دالة |
| `بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كلوستير_إعداد_فروم_ملف` | `prefect_kubernetes.credentials.KubernetesClusterConfig.from_file` | دالة |
| `بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كلوستير_إعداد_كونفيجور_كلينت` | `prefect_kubernetes.credentials.KubernetesClusterConfig.configure_client` | دالة |
| `بريفيكت_كوبيرنيتيس_كريدينتيالس_كوبيرنيتيس_كلوستير_إعداد_موديل_بوست_ينيت` | `prefect_kubernetes.credentials.KubernetesClusterConfig.model_post_init` | دالة |
| `بريفيكت_كوبيرنيتيس_وبسيرفير_إيقاف_وبسيرفير` | `prefect_kubernetes.observer.stop_observer` | دالة |
| `بريفيكت_كوبيرنيتيس_وبسيرفير_بدء_وبسيرفير` | `prefect_kubernetes.observer.start_observer` | دالة |
| `بريفيكت_كوبيرنيتيس_وبسيرفير_كلينوب_فن` | `prefect_kubernetes.observer.cleanup_fn` | دالة |
| `بريفيكت_كوبيرنيتيس_وبسيرفير_كونفيجور` | `prefect_kubernetes.observer.configure` | دالة |
| `بريفيكت_كوبيرنيتيس_وبسيرفير_ينيتياليز_كلينتس` | `prefect_kubernetes.observer.initialize_clients` | دالة |
| `بريفيكت_كوبيرنيتيس_وتيليتيس_كيب_اليف_كلينت_ريكويست` | `prefect_kubernetes.utilities.KeepAliveClientRequest` | دالة |
| `بريفيكت_كوبيرنيتيس_وتيليتيس_كيب_اليف_كلينت_ريكويست_سيند` | `prefect_kubernetes.utilities.KeepAliveClientRequest.send` | دالة |
| `بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_ريجيستري_كريدينتيالس` | `prefect_kubernetes.worker.KubernetesRegistryCredentials` | دالة |
| `بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_ريجيستري_كريدينتيالس_إلى_دوكير_إعداد_جسون` | `prefect_kubernetes.worker.KubernetesRegistryCredentials.to_docker_config_json` | دالة |
| `بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير` | `prefect_kubernetes.worker.KubernetesWorker` | دالة |
| `بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير_تيردون` | `prefect_kubernetes.worker.KubernetesWorker.teardown` | دالة |
| `بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير_جوب_كونفيجوراتيون` | `prefect_kubernetes.worker.KubernetesWorkerJobConfiguration` | دالة |
| `بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير_جوب_كونفيجوراتيون_بريبار_فور_فلو_شغّل` | `prefect_kubernetes.worker.KubernetesWorkerJobConfiguration.prepare_for_flow_run` | دالة |
| `بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير_جوب_كونفيجوراتيون_جلب_ينفيرونمينت_فاريابل_قيمة` | `prefect_kubernetes.worker.KubernetesWorkerJobConfiguration.get_environment_variable_value` | دالة |
| `بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير_جوب_كونفيجوراتيون_موديل_بوست_ينيت` | `prefect_kubernetes.worker.KubernetesWorkerJobConfiguration.model_post_init` | دالة |
| `بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير_شغّل` | `prefect_kubernetes.worker.KubernetesWorker.run` | دالة |
| `بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير_فاريابليس` | `prefect_kubernetes.worker.KubernetesWorkerVariables` | دالة |
| `بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير_كيل_ينفراستروكتور` | `prefect_kubernetes.worker.KubernetesWorker.kill_infrastructure` | دالة |
| `بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_وركير_نتيجة` | `prefect_kubernetes.worker.KubernetesWorkerResult` | دالة |
| `بريفيكت_كوبيرنيتيس_وركير_كوبيرنيتيس_يماج_بول_بوليسي` | `prefect_kubernetes.worker.KubernetesImagePullPolicy` | دالة |
| `بريفيكت_كوبيرنيتيس_يكسيبتيونس_كوبيرنيتيس_جوب_ديفينيتيون_خطأ` | `prefect_kubernetes.exceptions.KubernetesJobDefinitionError` | دالة |
| `بريفيكت_كوبيرنيتيس_يكسيبتيونس_كوبيرنيتيس_جوب_فيليد_خطأ` | `prefect_kubernetes.exceptions.KubernetesJobFailedError` | دالة |
| `بريفيكت_كوبيرنيتيس_يكسيبتيونس_كوبيرنيتيس_جوب_مهلة_خطأ` | `prefect_kubernetes.exceptions.KubernetesJobTimeoutError` | دالة |
| `بريفيكت_كوبيرنيتيس_يكسيبتيونس_كوبيرنيتيس_ريساورك_نوت_فاوند_خطأ` | `prefect_kubernetes.exceptions.KubernetesResourceNotFoundError` | دالة |
| `بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_كاتيجوري_CRASH_LOOP_باكوف` | `prefect_kubernetes.diagnostics.DiagnosisCategory.CRASH_LOOP_BACKOFF` | ثابت |
| `بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_كاتيجوري_IMAGE_PULL_ERROR` | `prefect_kubernetes.diagnostics.DiagnosisCategory.IMAGE_PULL_ERROR` | ثابت |
| `بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_كاتيجوري_OOM_كيليد` | `prefect_kubernetes.diagnostics.DiagnosisCategory.OOM_KILLED` | ثابت |
| `بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_كاتيجوري_ونستشيدولابل` | `prefect_kubernetes.diagnostics.DiagnosisCategory.UNSCHEDULABLE` | ثابت |
| `بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_كاتيجوري_ونستشيدولابل_NODE_افينيتي` | `prefect_kubernetes.diagnostics.DiagnosisCategory.UNSCHEDULABLE_NODE_AFFINITY` | ثابت |
| `بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_كاتيجوري_ونستشيدولابل_TAINT` | `prefect_kubernetes.diagnostics.DiagnosisCategory.UNSCHEDULABLE_TAINT` | ثابت |
| `بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_كاتيجوري_ونستشيدولابل_ينسوفيسينت_ريساورسيس` | `prefect_kubernetes.diagnostics.DiagnosisCategory.UNSCHEDULABLE_INSUFFICIENT_RESOURCES` | ثابت |
| `بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_كاتيجوري_يفيكتيد` | `prefect_kubernetes.diagnostics.DiagnosisCategory.EVICTED` | ثابت |
| `بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_ليفيل_ERROR` | `prefect_kubernetes.diagnostics.DiagnosisLevel.ERROR` | ثابت |
| `بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_ليفيل_INFO` | `prefect_kubernetes.diagnostics.DiagnosisLevel.INFO` | ثابت |
| `بريفيكت_كوبيرنيتيس_دياجنوستيكس_دياجنوسيس_ليفيل_وارنينج` | `prefect_kubernetes.diagnostics.DiagnosisLevel.WARNING` | ثابت |
| `بريفيكت_كوبيرنيتيس_ديكوراتورس_TYPE_تشيكينج` | `prefect_kubernetes.decorators.TYPE_CHECKING` | ثابت |
| `بريفيكت_كوبيرنيتيس_وركير_JOB_سيكريت_كلينوب_مهلة_ثوانٍ` | `prefect_kubernetes.worker.JOB_SECRET_CLEANUP_TIMEOUT_SECONDS` | ثابت |
| `بريفيكت_كوبيرنيتيس_وركير_TYPE_تشيكينج` | `prefect_kubernetes.worker.TYPE_CHECKING` | ثابت |
