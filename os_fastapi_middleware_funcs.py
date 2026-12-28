"""مولّد تلقائياً — مكتبة os_fastapi_middleware لـ APL.

مكتبة os_fastapi_middleware للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية os_fastapi_middleware، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OS_FASTAPI_MIDDLEWARE_FUNCS = {
    "مكتبة_إعداد_API_مفتاح_إعداد": "os_fastapi_middleware.config.APIKeyConfig",
    "مكتبة_إعداد_IP_وهيتيليست_إعداد": "os_fastapi_middleware.config.IPWhitelistConfig",
    "مكتبة_إعداد_سيكوريتي_إعداد": "os_fastapi_middleware.config.SecurityConfig",
    "مكتبة_إعداد_سيكوريتي_إعداد_فروم_ينف": "os_fastapi_middleware.config.SecurityConfig.from_env",
    "مكتبة_إعداد_معدل_حد_إعداد": "os_fastapi_middleware.config.RateLimitConfig",
    "مكتبة_بروفيديرس_أساس_أساس_API_مفتاح_بروفيدير": "os_fastapi_middleware.providers.base.BaseAPIKeyProvider",
    "مكتبة_بروفيديرس_أساس_أساس_API_مفتاح_بروفيدير_جلب_مفتاح_ميتاداتا": "os_fastapi_middleware.providers.base.BaseAPIKeyProvider.get_key_metadata",
    "مكتبة_بروفيديرس_أساس_أساس_API_مفتاح_بروفيدير_فاليدات_مفتاح": "os_fastapi_middleware.providers.base.BaseAPIKeyProvider.validate_key",
    "مكتبة_بروفيديرس_أساس_أساس_IP_وهيتيليست_بروفيدير": "os_fastapi_middleware.providers.base.BaseIPWhitelistProvider",
    "مكتبة_بروفيديرس_أساس_أساس_IP_وهيتيليست_بروفيدير_جلب_الويد_يبس": "os_fastapi_middleware.providers.base.BaseIPWhitelistProvider.get_allowed_ips",
    "مكتبة_بروفيديرس_أساس_أساس_IP_وهيتيليست_بروفيدير_هل_يب_الويد": "os_fastapi_middleware.providers.base.BaseIPWhitelistProvider.is_ip_allowed",
    "مكتبة_بروفيديرس_أساس_أساس_ريكويست_سجل_بروفيدير": "os_fastapi_middleware.providers.base.BaseRequestLogProvider",
    "مكتبة_بروفيديرس_أساس_أساس_ريكويست_سجل_بروفيدير_سجل": "os_fastapi_middleware.providers.base.BaseRequestLogProvider.log",
    "مكتبة_بروفيديرس_أساس_أساس_معدل_حد_بروفيدير": "os_fastapi_middleware.providers.base.BaseRateLimitProvider",
    "مكتبة_بروفيديرس_أساس_أساس_معدل_حد_بروفيدير_تشيك_معدل_حد": "os_fastapi_middleware.providers.base.BaseRateLimitProvider.check_rate_limit",
    "مكتبة_بروفيديرس_أساس_أساس_معدل_حد_بروفيدير_جلب_ريمينينج_ريكويستس": "os_fastapi_middleware.providers.base.BaseRateLimitProvider.get_remaining_requests",
    "مكتبة_بروفيديرس_ريديس_ريديس_API_مفتاح_بروفيدير": "os_fastapi_middleware.providers.redis.RedisAPIKeyProvider",
    "مكتبة_بروفيديرس_ريديس_ريديس_API_مفتاح_بروفيدير_أغلق": "os_fastapi_middleware.providers.redis.RedisAPIKeyProvider.close",
    "مكتبة_بروفيديرس_ريديس_ريديس_API_مفتاح_بروفيدير_احذف_مفتاح": "os_fastapi_middleware.providers.redis.RedisAPIKeyProvider.delete_key",
    "مكتبة_بروفيديرس_ريديس_ريديس_API_مفتاح_بروفيدير_جلب_مفتاح_ميتاداتا": "os_fastapi_middleware.providers.redis.RedisAPIKeyProvider.get_key_metadata",
    "مكتبة_بروفيديرس_ريديس_ريديس_API_مفتاح_بروفيدير_ضبط_مفتاح": "os_fastapi_middleware.providers.redis.RedisAPIKeyProvider.set_key",
    "مكتبة_بروفيديرس_ريديس_ريديس_API_مفتاح_بروفيدير_فاليدات_مفتاح": "os_fastapi_middleware.providers.redis.RedisAPIKeyProvider.validate_key",
    "مكتبة_بروفيديرس_ريديس_ريديس_معدل_حد_بروفيدير": "os_fastapi_middleware.providers.redis.RedisRateLimitProvider",
    "مكتبة_بروفيديرس_ريديس_ريديس_معدل_حد_بروفيدير_أغلق": "os_fastapi_middleware.providers.redis.RedisRateLimitProvider.close",
    "مكتبة_بروفيديرس_ريديس_ريديس_معدل_حد_بروفيدير_تشيك_معدل_حد": "os_fastapi_middleware.providers.redis.RedisRateLimitProvider.check_rate_limit",
    "مكتبة_بروفيديرس_ريديس_ريديس_معدل_حد_بروفيدير_جلب_ريمينينج_ريكويستس": "os_fastapi_middleware.providers.redis.RedisRateLimitProvider.get_remaining_requests",
    "مكتبة_بروفيديرس_ميموري_ين_ميموري_API_مفتاح_بروفيدير": "os_fastapi_middleware.providers.memory.InMemoryAPIKeyProvider",
    "مكتبة_بروفيديرس_ميموري_ين_ميموري_API_مفتاح_بروفيدير_جلب_مفتاح_ميتاداتا": "os_fastapi_middleware.providers.memory.InMemoryAPIKeyProvider.get_key_metadata",
    "مكتبة_بروفيديرس_ميموري_ين_ميموري_API_مفتاح_بروفيدير_فاليدات_مفتاح": "os_fastapi_middleware.providers.memory.InMemoryAPIKeyProvider.validate_key",
    "مكتبة_بروفيديرس_ميموري_ين_ميموري_IP_وهيتيليست_بروفيدير": "os_fastapi_middleware.providers.memory.InMemoryIPWhitelistProvider",
    "مكتبة_بروفيديرس_ميموري_ين_ميموري_IP_وهيتيليست_بروفيدير_جلب_الويد_يبس": "os_fastapi_middleware.providers.memory.InMemoryIPWhitelistProvider.get_allowed_ips",
    "مكتبة_بروفيديرس_ميموري_ين_ميموري_IP_وهيتيليست_بروفيدير_هل_يب_الويد": "os_fastapi_middleware.providers.memory.InMemoryIPWhitelistProvider.is_ip_allowed",
    "مكتبة_بروفيديرس_ميموري_ين_ميموري_معدل_حد_بروفيدير": "os_fastapi_middleware.providers.memory.InMemoryRateLimitProvider",
    "مكتبة_بروفيديرس_ميموري_ين_ميموري_معدل_حد_بروفيدير_تشيك_معدل_حد": "os_fastapi_middleware.providers.memory.InMemoryRateLimitProvider.check_rate_limit",
    "مكتبة_بروفيديرس_ميموري_ين_ميموري_معدل_حد_بروفيدير_جلب_ريمينينج_ريكويستس": "os_fastapi_middleware.providers.memory.InMemoryRateLimitProvider.get_remaining_requests",
    "مكتبة_ديبيندينسيس_ابي_مفتاح_API_مفتاح_ديبيندينسي": "os_fastapi_middleware.dependencies.api_key.APIKeyDependency",
    "مكتبة_ديبيندينسيس_ابي_مفتاح_جلب_ابي_مفتاح_ميتاداتا": "os_fastapi_middleware.dependencies.api_key.get_api_key_metadata",
    "مكتبة_ديبيندينسيس_ادمين_يب_بيباس_ادمين_IP_بيباس_ديبيندينسي": "os_fastapi_middleware.dependencies.admin_ip_bypass.AdminIPBypassDependency",
    "مكتبة_ديبيندينسيس_معدل_حد_معدل_حد_ديبيندينسي": "os_fastapi_middleware.dependencies.rate_limit.RateLimitDependency",
    "مكتبة_ديبيندينسيس_يب_وهيتيليست_IP_وهيتيليست_ديبيندينسي": "os_fastapi_middleware.dependencies.ip_whitelist.IPWhitelistDependency",
    "مكتبة_ميدليوار_ابي_مفتاح_API_مفتاح_ميدليوار": "os_fastapi_middleware.middleware.api_key.APIKeyMiddleware",
    "مكتبة_ميدليوار_ابي_مفتاح_API_مفتاح_ميدليوار_ديسباتش": "os_fastapi_middleware.middleware.api_key.APIKeyMiddleware.dispatch",
    "مكتبة_ميدليوار_ادمين_يب_بيباس_ادمين_IP_بيباس_ميدليوار": "os_fastapi_middleware.middleware.admin_ip_bypass.AdminIPBypassMiddleware",
    "مكتبة_ميدليوار_ادمين_يب_بيباس_ادمين_IP_بيباس_ميدليوار_ديسباتش": "os_fastapi_middleware.middleware.admin_ip_bypass.AdminIPBypassMiddleware.dispatch",
    "مكتبة_ميدليوار_ريكويست_لوجير_ريكويست_تسجيل_ميدليوار": "os_fastapi_middleware.middleware.request_logger.RequestLoggingMiddleware",
    "مكتبة_ميدليوار_ريكويست_لوجير_ريكويست_تسجيل_ميدليوار_ديسباتش": "os_fastapi_middleware.middleware.request_logger.RequestLoggingMiddleware.dispatch",
    "مكتبة_ميدليوار_معدل_حد_معدل_حد_ميدليوار": "os_fastapi_middleware.middleware.rate_limit.RateLimitMiddleware",
    "مكتبة_ميدليوار_معدل_حد_معدل_حد_ميدليوار_ديسباتش": "os_fastapi_middleware.middleware.rate_limit.RateLimitMiddleware.dispatch",
    "مكتبة_ميدليوار_يب_وهيتيليست_IP_وهيتيليست_ميدليوار": "os_fastapi_middleware.middleware.ip_whitelist.IPWhitelistMiddleware",
    "مكتبة_ميدليوار_يب_وهيتيليست_IP_وهيتيليست_ميدليوار_ديسباتش": "os_fastapi_middleware.middleware.ip_whitelist.IPWhitelistMiddleware.dispatch",
    "مكتبة_وتيلس_جينيرات_ابي_مفتاح": "os_fastapi_middleware.utils.generate_api_key",
    "مكتبة_وتيلس_هاش_ابي_مفتاح": "os_fastapi_middleware.utils.hash_api_key",
    "مكتبة_وتيلس_هل_يب_ين_نيتورك": "os_fastapi_middleware.utils.is_ip_in_network",
    "مكتبة_يكسيبتيونس_IP_نوت_الويد_استثناء": "os_fastapi_middleware.exceptions.IPNotAllowedException",
    "مكتبة_يكسيبتيونس_سيكوريتي_استثناء": "os_fastapi_middleware.exceptions.SecurityException",
    "مكتبة_يكسيبتيونس_فوربيدين_استثناء": "os_fastapi_middleware.exceptions.ForbiddenException",
    "مكتبة_يكسيبتيونس_معدل_حد_يكسيديد_استثناء": "os_fastapi_middleware.exceptions.RateLimitExceededException",
    "مكتبة_يكسيبتيونس_وناوثوريزيد_استثناء": "os_fastapi_middleware.exceptions.UnauthorizedException",
}

OS_FASTAPI_MIDDLEWARE_CONSTS = {
}

IMPORT_MODULES = ['os_fastapi_middleware', 'os_fastapi_middleware.config', 'os_fastapi_middleware.dependencies.admin_ip_bypass', 'os_fastapi_middleware.dependencies.api_key', 'os_fastapi_middleware.dependencies.ip_whitelist', 'os_fastapi_middleware.dependencies.rate_limit', 'os_fastapi_middleware.exceptions', 'os_fastapi_middleware.middleware.admin_ip_bypass', 'os_fastapi_middleware.middleware.api_key', 'os_fastapi_middleware.middleware.ip_whitelist', 'os_fastapi_middleware.middleware.rate_limit', 'os_fastapi_middleware.middleware.request_logger', 'os_fastapi_middleware.providers.base', 'os_fastapi_middleware.providers.memory', 'os_fastapi_middleware.providers.redis', 'os_fastapi_middleware.utils']
IMPORT_CHECK = r"(?<![\w.])(?:os_fastapi_middleware)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OS_FASTAPI_MIDDLEWARE_HELP = [
    "# os_fastapi_middleware - مكتبة os_fastapi_middleware للغة APL",
]

_OS_FASTAPI_MIDDLEWARE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _os_fastapi_middleware_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OS_FASTAPI_MIDDLEWARE_CONSTS:
        return OS_FASTAPI_MIDDLEWARE_CONSTS[word]
    if word in OS_FASTAPI_MIDDLEWARE_FUNCS:
        return OS_FASTAPI_MIDDLEWARE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OS_FASTAPI_MIDDLEWARE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OS_FASTAPI_MIDDLEWARE_TOKEN.sub(_os_fastapi_middleware_replace, text)
