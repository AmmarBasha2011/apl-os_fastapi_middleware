Last updated: 2026-12-28

# مكتبة os_fastapi_middleware للغة APL

مكتبة os_fastapi_middleware للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `os_fastapi_middleware`.

## التثبيت

```
عمار مكتبة تحميل os_fastapi_middleware
```

أو من داخل مشروعك:

```apl
استورد os_fastapi_middleware
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `os_fastapi_middleware`، فلازم تكون متسطبة:

```
pip install os-fastapi-middleware
```

## الكلمات اللي بتضيفها

**58 عنصراً عربياً** (الدوال: 58، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_إعداد_API_مفتاح_إعداد` | `os_fastapi_middleware.config.APIKeyConfig` | دالة |
| `مكتبة_إعداد_IP_وهيتيليست_إعداد` | `os_fastapi_middleware.config.IPWhitelistConfig` | دالة |
| `مكتبة_إعداد_سيكوريتي_إعداد` | `os_fastapi_middleware.config.SecurityConfig` | دالة |
| `مكتبة_إعداد_سيكوريتي_إعداد_فروم_ينف` | `os_fastapi_middleware.config.SecurityConfig.from_env` | دالة |
| `مكتبة_إعداد_معدل_حد_إعداد` | `os_fastapi_middleware.config.RateLimitConfig` | دالة |
| `مكتبة_بروفيديرس_أساس_أساس_API_مفتاح_بروفيدير` | `os_fastapi_middleware.providers.base.BaseAPIKeyProvider` | دالة |
| `مكتبة_بروفيديرس_أساس_أساس_API_مفتاح_بروفيدير_جلب_مفتاح_ميتاداتا` | `os_fastapi_middleware.providers.base.BaseAPIKeyProvider.get_key_metadata` | دالة |
| `مكتبة_بروفيديرس_أساس_أساس_API_مفتاح_بروفيدير_فاليدات_مفتاح` | `os_fastapi_middleware.providers.base.BaseAPIKeyProvider.validate_key` | دالة |
| `مكتبة_بروفيديرس_أساس_أساس_IP_وهيتيليست_بروفيدير` | `os_fastapi_middleware.providers.base.BaseIPWhitelistProvider` | دالة |
| `مكتبة_بروفيديرس_أساس_أساس_IP_وهيتيليست_بروفيدير_جلب_الويد_يبس` | `os_fastapi_middleware.providers.base.BaseIPWhitelistProvider.get_allowed_ips` | دالة |
| `مكتبة_بروفيديرس_أساس_أساس_IP_وهيتيليست_بروفيدير_هل_يب_الويد` | `os_fastapi_middleware.providers.base.BaseIPWhitelistProvider.is_ip_allowed` | دالة |
| `مكتبة_بروفيديرس_أساس_أساس_ريكويست_سجل_بروفيدير` | `os_fastapi_middleware.providers.base.BaseRequestLogProvider` | دالة |
| `مكتبة_بروفيديرس_أساس_أساس_ريكويست_سجل_بروفيدير_سجل` | `os_fastapi_middleware.providers.base.BaseRequestLogProvider.log` | دالة |
| `مكتبة_بروفيديرس_أساس_أساس_معدل_حد_بروفيدير` | `os_fastapi_middleware.providers.base.BaseRateLimitProvider` | دالة |
| `مكتبة_بروفيديرس_أساس_أساس_معدل_حد_بروفيدير_تشيك_معدل_حد` | `os_fastapi_middleware.providers.base.BaseRateLimitProvider.check_rate_limit` | دالة |
| `مكتبة_بروفيديرس_أساس_أساس_معدل_حد_بروفيدير_جلب_ريمينينج_ريكويستس` | `os_fastapi_middleware.providers.base.BaseRateLimitProvider.get_remaining_requests` | دالة |
| `مكتبة_بروفيديرس_ريديس_ريديس_API_مفتاح_بروفيدير` | `os_fastapi_middleware.providers.redis.RedisAPIKeyProvider` | دالة |
| `مكتبة_بروفيديرس_ريديس_ريديس_API_مفتاح_بروفيدير_أغلق` | `os_fastapi_middleware.providers.redis.RedisAPIKeyProvider.close` | دالة |
| `مكتبة_بروفيديرس_ريديس_ريديس_API_مفتاح_بروفيدير_احذف_مفتاح` | `os_fastapi_middleware.providers.redis.RedisAPIKeyProvider.delete_key` | دالة |
| `مكتبة_بروفيديرس_ريديس_ريديس_API_مفتاح_بروفيدير_جلب_مفتاح_ميتاداتا` | `os_fastapi_middleware.providers.redis.RedisAPIKeyProvider.get_key_metadata` | دالة |
| `مكتبة_بروفيديرس_ريديس_ريديس_API_مفتاح_بروفيدير_ضبط_مفتاح` | `os_fastapi_middleware.providers.redis.RedisAPIKeyProvider.set_key` | دالة |
| `مكتبة_بروفيديرس_ريديس_ريديس_API_مفتاح_بروفيدير_فاليدات_مفتاح` | `os_fastapi_middleware.providers.redis.RedisAPIKeyProvider.validate_key` | دالة |
| `مكتبة_بروفيديرس_ريديس_ريديس_معدل_حد_بروفيدير` | `os_fastapi_middleware.providers.redis.RedisRateLimitProvider` | دالة |
| `مكتبة_بروفيديرس_ريديس_ريديس_معدل_حد_بروفيدير_أغلق` | `os_fastapi_middleware.providers.redis.RedisRateLimitProvider.close` | دالة |
| `مكتبة_بروفيديرس_ريديس_ريديس_معدل_حد_بروفيدير_تشيك_معدل_حد` | `os_fastapi_middleware.providers.redis.RedisRateLimitProvider.check_rate_limit` | دالة |
| `مكتبة_بروفيديرس_ريديس_ريديس_معدل_حد_بروفيدير_جلب_ريمينينج_ريكويستس` | `os_fastapi_middleware.providers.redis.RedisRateLimitProvider.get_remaining_requests` | دالة |
| `مكتبة_بروفيديرس_ميموري_ين_ميموري_API_مفتاح_بروفيدير` | `os_fastapi_middleware.providers.memory.InMemoryAPIKeyProvider` | دالة |
| `مكتبة_بروفيديرس_ميموري_ين_ميموري_API_مفتاح_بروفيدير_جلب_مفتاح_ميتاداتا` | `os_fastapi_middleware.providers.memory.InMemoryAPIKeyProvider.get_key_metadata` | دالة |
| `مكتبة_بروفيديرس_ميموري_ين_ميموري_API_مفتاح_بروفيدير_فاليدات_مفتاح` | `os_fastapi_middleware.providers.memory.InMemoryAPIKeyProvider.validate_key` | دالة |
| `مكتبة_بروفيديرس_ميموري_ين_ميموري_IP_وهيتيليست_بروفيدير` | `os_fastapi_middleware.providers.memory.InMemoryIPWhitelistProvider` | دالة |
| `مكتبة_بروفيديرس_ميموري_ين_ميموري_IP_وهيتيليست_بروفيدير_جلب_الويد_يبس` | `os_fastapi_middleware.providers.memory.InMemoryIPWhitelistProvider.get_allowed_ips` | دالة |
| `مكتبة_بروفيديرس_ميموري_ين_ميموري_IP_وهيتيليست_بروفيدير_هل_يب_الويد` | `os_fastapi_middleware.providers.memory.InMemoryIPWhitelistProvider.is_ip_allowed` | دالة |
| `مكتبة_بروفيديرس_ميموري_ين_ميموري_معدل_حد_بروفيدير` | `os_fastapi_middleware.providers.memory.InMemoryRateLimitProvider` | دالة |
| `مكتبة_بروفيديرس_ميموري_ين_ميموري_معدل_حد_بروفيدير_تشيك_معدل_حد` | `os_fastapi_middleware.providers.memory.InMemoryRateLimitProvider.check_rate_limit` | دالة |
| `مكتبة_بروفيديرس_ميموري_ين_ميموري_معدل_حد_بروفيدير_جلب_ريمينينج_ريكويستس` | `os_fastapi_middleware.providers.memory.InMemoryRateLimitProvider.get_remaining_requests` | دالة |
| `مكتبة_ديبيندينسيس_ابي_مفتاح_API_مفتاح_ديبيندينسي` | `os_fastapi_middleware.dependencies.api_key.APIKeyDependency` | دالة |
| `مكتبة_ديبيندينسيس_ابي_مفتاح_جلب_ابي_مفتاح_ميتاداتا` | `os_fastapi_middleware.dependencies.api_key.get_api_key_metadata` | دالة |
| `مكتبة_ديبيندينسيس_ادمين_يب_بيباس_ادمين_IP_بيباس_ديبيندينسي` | `os_fastapi_middleware.dependencies.admin_ip_bypass.AdminIPBypassDependency` | دالة |
| `مكتبة_ديبيندينسيس_معدل_حد_معدل_حد_ديبيندينسي` | `os_fastapi_middleware.dependencies.rate_limit.RateLimitDependency` | دالة |
| `مكتبة_ديبيندينسيس_يب_وهيتيليست_IP_وهيتيليست_ديبيندينسي` | `os_fastapi_middleware.dependencies.ip_whitelist.IPWhitelistDependency` | دالة |
| `مكتبة_ميدليوار_ابي_مفتاح_API_مفتاح_ميدليوار` | `os_fastapi_middleware.middleware.api_key.APIKeyMiddleware` | دالة |
| `مكتبة_ميدليوار_ابي_مفتاح_API_مفتاح_ميدليوار_ديسباتش` | `os_fastapi_middleware.middleware.api_key.APIKeyMiddleware.dispatch` | دالة |
| `مكتبة_ميدليوار_ادمين_يب_بيباس_ادمين_IP_بيباس_ميدليوار` | `os_fastapi_middleware.middleware.admin_ip_bypass.AdminIPBypassMiddleware` | دالة |
| `مكتبة_ميدليوار_ادمين_يب_بيباس_ادمين_IP_بيباس_ميدليوار_ديسباتش` | `os_fastapi_middleware.middleware.admin_ip_bypass.AdminIPBypassMiddleware.dispatch` | دالة |
| `مكتبة_ميدليوار_ريكويست_لوجير_ريكويست_تسجيل_ميدليوار` | `os_fastapi_middleware.middleware.request_logger.RequestLoggingMiddleware` | دالة |
| `مكتبة_ميدليوار_ريكويست_لوجير_ريكويست_تسجيل_ميدليوار_ديسباتش` | `os_fastapi_middleware.middleware.request_logger.RequestLoggingMiddleware.dispatch` | دالة |
| `مكتبة_ميدليوار_معدل_حد_معدل_حد_ميدليوار` | `os_fastapi_middleware.middleware.rate_limit.RateLimitMiddleware` | دالة |
| `مكتبة_ميدليوار_معدل_حد_معدل_حد_ميدليوار_ديسباتش` | `os_fastapi_middleware.middleware.rate_limit.RateLimitMiddleware.dispatch` | دالة |
| `مكتبة_ميدليوار_يب_وهيتيليست_IP_وهيتيليست_ميدليوار` | `os_fastapi_middleware.middleware.ip_whitelist.IPWhitelistMiddleware` | دالة |
| `مكتبة_ميدليوار_يب_وهيتيليست_IP_وهيتيليست_ميدليوار_ديسباتش` | `os_fastapi_middleware.middleware.ip_whitelist.IPWhitelistMiddleware.dispatch` | دالة |
| `مكتبة_وتيلس_جينيرات_ابي_مفتاح` | `os_fastapi_middleware.utils.generate_api_key` | دالة |
| `مكتبة_وتيلس_هاش_ابي_مفتاح` | `os_fastapi_middleware.utils.hash_api_key` | دالة |
| `مكتبة_وتيلس_هل_يب_ين_نيتورك` | `os_fastapi_middleware.utils.is_ip_in_network` | دالة |
| `مكتبة_يكسيبتيونس_IP_نوت_الويد_استثناء` | `os_fastapi_middleware.exceptions.IPNotAllowedException` | دالة |
| `مكتبة_يكسيبتيونس_سيكوريتي_استثناء` | `os_fastapi_middleware.exceptions.SecurityException` | دالة |
| `مكتبة_يكسيبتيونس_فوربيدين_استثناء` | `os_fastapi_middleware.exceptions.ForbiddenException` | دالة |
| `مكتبة_يكسيبتيونس_معدل_حد_يكسيديد_استثناء` | `os_fastapi_middleware.exceptions.RateLimitExceededException` | دالة |
| `مكتبة_يكسيبتيونس_وناوثوريزيد_استثناء` | `os_fastapi_middleware.exceptions.UnauthorizedException` | دالة |
