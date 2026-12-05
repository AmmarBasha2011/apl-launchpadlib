"""مولّد تلقائياً — مكتبة launchpadlib لـ APL.

مكتبة launchpadlib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية launchpadlib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LAUNCHPADLIB_FUNCS = {
    "لاونتشبادليب_ابس_ريكويست_توكين_اب": "launchpadlib.apps.RequestTokenApp",
    "لاونتشبادليب_ابس_ريكويست_توكين_اب_شغّل": "launchpadlib.apps.RequestTokenApp.run",
    "لاونتشبادليب_فيدو_2_كومبات_اسيرتيون_جسون": "launchpadlib.fido2compat.assertion_json",
    "لاونتشبادليب_فيدو_2_كومبات_بويلد_كلينت": "launchpadlib.fido2compat.build_client",
    "لاونتشبادليب_فيدو_2_كومبات_ديكود_أساس_64_ورل": "launchpadlib.fido2compat.decode_base64url",
    "لاونتشبادليب_فيدو_2_كومبات_ريجيستراتيون_جسون": "launchpadlib.fido2compat.registration_json",
    "لاونتشبادليب_فيدو_2_كومبات_ريكوير_فيدو_2": "launchpadlib.fido2compat.require_fido2",
    "لاونتشبادليب_فيدو_2_كومبات_ريكويست_خيارات": "launchpadlib.fido2compat.request_options",
    "لاونتشبادليب_فيدو_2_كومبات_فيدو_2_سوبورت_خطأ": "launchpadlib.fido2compat.Fido2SupportError",
    "لاونتشبادليب_فيدو_2_كومبات_كريتيون_خيارات": "launchpadlib.fido2compat.creation_options",
    "لاونتشبادليب_فيدو_2_كومبات_ينكود_أساس_64_ورل": "launchpadlib.fido2compat.encode_base64url",
    "لاونتشبادليب_كريدينتيالس_اكسيس_توكين": "launchpadlib.credentials.AccessToken",
    "لاونتشبادليب_كريدينتيالس_اكسيس_توكين_فروم_بارامس": "launchpadlib.credentials.AccessToken.from_params",
    "لاونتشبادليب_كريدينتيالس_اكسيس_توكين_فروم_نص": "launchpadlib.credentials.AccessToken.from_string",
    "لاونتشبادليب_كريدينتيالس_انونيماوس_اكسيس_توكين": "launchpadlib.credentials.AnonymousAccessToken",
    "لاونتشبادليب_كريدينتيالس_اوثوريز_ريكويست_توكين_ويث_URL": "launchpadlib.credentials.AuthorizeRequestTokenWithURL",
    "لاونتشبادليب_كريدينتيالس_اوثوريز_ريكويست_توكين_ويث_URL_انتظار_فور_نهاية_وسير_اوثوريزاتيون": "launchpadlib.credentials.AuthorizeRequestTokenWithURL.wait_for_end_user_authorization",
    "لاونتشبادليب_كريدينتيالس_اوثوريز_ريكويست_توكين_ويث_URL_اوتبوت": "launchpadlib.credentials.AuthorizeRequestTokenWithURL.output",
    "لاونتشبادليب_كريدينتيالس_اوثوريز_ريكويست_توكين_ويث_URL_تشيك_نهاية_وسير_اوثوريزاتيون": "launchpadlib.credentials.AuthorizeRequestTokenWithURL.check_end_user_authorization",
    "لاونتشبادليب_كريدينتيالس_اوثوريز_ريكويست_توكين_ويث_URL_ماك_نهاية_وسير_اوثوريز_توكين": "launchpadlib.credentials.AuthorizeRequestTokenWithURL.make_end_user_authorize_token",
    "لاونتشبادليب_كريدينتيالس_اوثوريز_ريكويست_توكين_ويث_URL_نوتيفي_نهاية_وسير_اوثوريزاتيون_ورل": "launchpadlib.credentials.AuthorizeRequestTokenWithURL.notify_end_user_authorization_url",
    "لاونتشبادليب_كريدينتيالس_اوثوريز_ريكويست_توكين_ويث_بروسير": "launchpadlib.credentials.AuthorizeRequestTokenWithBrowser",
    "لاونتشبادليب_كريدينتيالس_اوثوريز_ريكويست_توكين_ويث_بروسير_انتظار_فور_نهاية_وسير_اوثوريزاتيون": "launchpadlib.credentials.AuthorizeRequestTokenWithBrowser.wait_for_end_user_authorization",
    "لاونتشبادليب_كريدينتيالس_اوثوريز_ريكويست_توكين_ويث_بروسير_نوتيفي_نهاية_وسير_اوثوريزاتيون_ورل": "launchpadlib.credentials.AuthorizeRequestTokenWithBrowser.notify_end_user_authorization_url",
    "لاونتشبادليب_كريدينتيالس_تو_كثير_اوثينتيكاتيون_فيلوريس": "launchpadlib.credentials.TooManyAuthenticationFailures",
    "لاونتشبادليب_كريدينتيالس_توكين_اوثوريزاتيون_استثناء": "launchpadlib.credentials.TokenAuthorizationException",
    "لاونتشبادليب_كريدينتيالس_توكين_اوثوريزاتيون_تيميد_اوت": "launchpadlib.credentials.TokenAuthorizationTimedOut",
    "لاونتشبادليب_كريدينتيالس_ريكويست_توكين_الريدي_اوثوريزيد": "launchpadlib.credentials.RequestTokenAlreadyAuthorized",
    "لاونتشبادليب_كريدينتيالس_ريكويست_توكين_اوثوريزاتيون_ينجين": "launchpadlib.credentials.RequestTokenAuthorizationEngine",
    "لاونتشبادليب_كريدينتيالس_ريكويست_توكين_اوثوريزاتيون_ينجين_اوثوريزاتيون_ورل": "launchpadlib.credentials.RequestTokenAuthorizationEngine.authorization_url",
    "لاونتشبادليب_كريدينتيالس_ريكويست_توكين_اوثوريزاتيون_ينجين_جلب_ريكويست_توكين": "launchpadlib.credentials.RequestTokenAuthorizationEngine.get_request_token",
    "لاونتشبادليب_كريدينتيالس_ريكويست_توكين_اوثوريزاتيون_ينجين_ماك_نهاية_وسير_اوثوريز_توكين": "launchpadlib.credentials.RequestTokenAuthorizationEngine.make_end_user_authorize_token",
    "لاونتشبادليب_كريدينتيالس_سيرفير_خطأ": "launchpadlib.credentials.ServerError",
    "لاونتشبادليب_كريدينتيالس_كريدينتيال_ستور": "launchpadlib.credentials.CredentialStore",
    "لاونتشبادليب_كريدينتيالس_كريدينتيال_ستور_حمّل": "launchpadlib.credentials.CredentialStore.load",
    "لاونتشبادليب_كريدينتيالس_كريدينتيال_ستور_دو_حمّل": "launchpadlib.credentials.CredentialStore.do_load",
    "لاونتشبادليب_كريدينتيالس_كريدينتيال_ستور_دو_ساف": "launchpadlib.credentials.CredentialStore.do_save",
    "لاونتشبادليب_كريدينتيالس_كريدينتيال_ستور_ساف": "launchpadlib.credentials.CredentialStore.save",
    "لاونتشبادليب_كريدينتيالس_كريدينتيالس": "launchpadlib.credentials.Credentials",
    "لاونتشبادليب_كريدينتيالس_كريدينتيالس_جلب_ريكويست_توكين": "launchpadlib.credentials.Credentials.get_request_token",
    "لاونتشبادليب_كريدينتيالس_كريدينتيالس_سيرياليز": "launchpadlib.credentials.Credentials.serialize",
    "لاونتشبادليب_كريدينتيالس_كريدينتيالس_فروم_نص": "launchpadlib.credentials.Credentials.from_string",
    "لاونتشبادليب_كريدينتيالس_كريدينتيالس_يكستشانج_ريكويست_توكين_فور_اكسيس_توكين": "launchpadlib.credentials.Credentials.exchange_request_token_for_access_token",
    "لاونتشبادليب_كريدينتيالس_كلينت_خطأ": "launchpadlib.credentials.ClientError",
    "لاونتشبادليب_كريدينتيالس_كيرينج_كريدينتيال_ستور": "launchpadlib.credentials.KeyringCredentialStore",
    "لاونتشبادليب_كريدينتيالس_كيرينج_كريدينتيال_ستور_دو_حمّل": "launchpadlib.credentials.KeyringCredentialStore.do_load",
    "لاونتشبادليب_كريدينتيالس_كيرينج_كريدينتيال_ستور_دو_ساف": "launchpadlib.credentials.KeyringCredentialStore.do_save",
    "لاونتشبادليب_كريدينتيالس_ميموري_كريدينتيال_ستور": "launchpadlib.credentials.MemoryCredentialStore",
    "لاونتشبادليب_كريدينتيالس_ميموري_كريدينتيال_ستور_دو_حمّل": "launchpadlib.credentials.MemoryCredentialStore.do_load",
    "لاونتشبادليب_كريدينتيالس_ميموري_كريدينتيال_ستور_دو_ساف": "launchpadlib.credentials.MemoryCredentialStore.do_save",
    "لاونتشبادليب_كريدينتيالس_نهاية_وسير_اوثوريزاتيون_فيليد": "launchpadlib.credentials.EndUserAuthorizationFailed",
    "لاونتشبادليب_كريدينتيالس_نهاية_وسير_ديكلينيد_اوثوريزاتيون": "launchpadlib.credentials.EndUserDeclinedAuthorization",
    "لاونتشبادليب_كريدينتيالس_نهاية_وسير_نو_اوثوريزاتيون": "launchpadlib.credentials.EndUserNoAuthorization",
    "لاونتشبادليب_كريدينتيالس_نو_لاونتشباد_اكاونت": "launchpadlib.credentials.NoLaunchpadAccount",
    "لاونتشبادليب_كريدينتيالس_ونينكريبتيد_ملف_كريدينتيال_ستور": "launchpadlib.credentials.UnencryptedFileCredentialStore",
    "لاونتشبادليب_كريدينتيالس_ونينكريبتيد_ملف_كريدينتيال_ستور_دو_حمّل": "launchpadlib.credentials.UnencryptedFileCredentialStore.do_load",
    "لاونتشبادليب_كريدينتيالس_ونينكريبتيد_ملف_كريدينتيال_ستور_دو_ساف": "launchpadlib.credentials.UnencryptedFileCredentialStore.do_save",
    "لاونتشبادليب_لاونتشباد_بروجيكت_جمّع_ضبط": "launchpadlib.launchpad.ProjectGroupSet",
    "لاونتشبادليب_لاونتشباد_بروجيكت_ضبط": "launchpadlib.launchpad.ProjectSet",
    "لاونتشبادليب_لاونتشباد_بوج_ضبط": "launchpadlib.launchpad.BugSet",
    "لاونتشبادليب_لاونتشباد_بيرسون_ضبط": "launchpadlib.launchpad.PersonSet",
    "لاونتشبادليب_لاونتشباد_بيلار_ضبط": "launchpadlib.launchpad.PillarSet",
    "لاونتشبادليب_لاونتشباد_ديستريبوتيون_ضبط": "launchpadlib.launchpad.DistributionSet",
    "لاونتشبادليب_لاونتشباد_لاونتشباد": "launchpadlib.launchpad.Launchpad",
    "لاونتشبادليب_لاونتشباد_لاونتشباد_O_اوث_اوار_هتب": "launchpadlib.launchpad.LaunchpadOAuthAwareHttp",
    "لاونتشبادليب_لاونتشباد_لاونتشباد_O_اوث_اوار_هتب_إعادة_محاولة_عند_باد_توكين": "launchpadlib.launchpad.LaunchpadOAuthAwareHttp.retry_on_bad_token",
    "لاونتشبادليب_لاونتشباد_لاونتشباد_اوثوريزاتيون_ينجين_فاكتوري": "launchpadlib.launchpad.Launchpad.authorization_engine_factory",
    "لاونتشبادليب_لاونتشباد_لاونتشباد_جلب_توكين_اند_لوجين": "launchpadlib.launchpad.Launchpad.get_token_and_login",
    "لاونتشبادليب_لاونتشباد_لاونتشباد_ريجيستير_هاردوار_مفتاح": "launchpadlib.launchpad.Launchpad.register_hardware_key",
    "لاونتشبادليب_لاونتشباد_لاونتشباد_ريفوك_هاردوار_باوند_وث_توكين": "launchpadlib.launchpad.Launchpad.revoke_hardware_bound_oauth_token",
    "لاونتشبادليب_لاونتشباد_لاونتشباد_كريدينتيال_ستور_فاكتوري": "launchpadlib.launchpad.Launchpad.credential_store_factory",
    "لاونتشبادليب_لاونتشباد_لاونتشباد_لوجين": "launchpadlib.launchpad.Launchpad.login",
    "لاونتشبادليب_لاونتشباد_لاونتشباد_لوجين_انونيماوسلي": "launchpadlib.launchpad.Launchpad.login_anonymously",
    "لاونتشبادليب_لاونتشباد_لاونتشباد_لوجين_ويث": "launchpadlib.launchpad.Launchpad.login_with",
    "لاونتشبادليب_لاونتشباد_لاونتشباد_لوجين_ويث_هاردوار_توكين": "launchpadlib.launchpad.Launchpad.login_with_hardware_token",
    "لاونتشبادليب_لاونتشباد_لاونتشباد_هتب_فاكتوري": "launchpadlib.launchpad.Launchpad.httpFactory",
    "لاونتشبادليب_لاونتشباد_لاونتشباد_يسوي_هاردوار_باوند_وث_توكين": "launchpadlib.launchpad.Launchpad.issue_hardware_bound_oauth_token",
    "لاونتشبادليب_هاردوار_توكينس_اتوميك_اكتب": "launchpadlib.hardware_tokens.atomic_write",
    "لاونتشبادليب_هاردوار_توكينس_كيرينج_هاردوار_توكين_كريدينتيال_ستور": "launchpadlib.hardware_tokens.KeyringHardwareTokenCredentialStore",
    "لاونتشبادليب_هاردوار_توكينس_كيرينج_هاردوار_توكين_كريدينتيال_ستور_اقرأ": "launchpadlib.hardware_tokens.KeyringHardwareTokenCredentialStore.read",
    "لاونتشبادليب_هاردوار_توكينس_كيرينج_هاردوار_توكين_كريدينتيال_ستور_اكتب": "launchpadlib.hardware_tokens.KeyringHardwareTokenCredentialStore.write",
    "لاونتشبادليب_هاردوار_توكينس_كيرينج_هاردوار_توكين_كريدينتيال_ستور_باكيند": "launchpadlib.hardware_tokens.KeyringHardwareTokenCredentialStore.backend",
    "لاونتشبادليب_هاردوار_توكينس_ميموري_هاردوار_توكين_كريدينتيال_ستور": "launchpadlib.hardware_tokens.MemoryHardwareTokenCredentialStore",
    "لاونتشبادليب_هاردوار_توكينس_ميموري_هاردوار_توكين_كريدينتيال_ستور_اقرأ": "launchpadlib.hardware_tokens.MemoryHardwareTokenCredentialStore.read",
    "لاونتشبادليب_هاردوار_توكينس_ميموري_هاردوار_توكين_كريدينتيال_ستور_اكتب": "launchpadlib.hardware_tokens.MemoryHardwareTokenCredentialStore.write",
    "لاونتشبادليب_هاردوار_توكينس_مينتيد_اكسيس_توكين": "launchpadlib.hardware_tokens.MintedAccessToken",
    "لاونتشبادليب_هاردوار_توكينس_مينتينج_تشالينج": "launchpadlib.hardware_tokens.MintingChallenge",
    "لاونتشبادليب_هاردوار_توكينس_نص": "launchpadlib.hardware_tokens.text",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_اوثوريزاتيون_ينجين": "launchpadlib.hardware_tokens.HardwareTokenAuthorizationEngine",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_اوثوريزاتيون_ينجين_مينت": "launchpadlib.hardware_tokens.HardwareTokenAuthorizationEngine.mint",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_جرانت": "launchpadlib.hardware_tokens.HardwareTokenGrant",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_جرانت_خطأ": "launchpadlib.hardware_tokens.HardwareTokenGrantError",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_خطأ": "launchpadlib.hardware_tokens.HardwareTokenError",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_كريدينتيال_ستور": "launchpadlib.hardware_tokens.HardwareTokenCredentialStore",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_كريدينتيال_ستور_اقرأ": "launchpadlib.hardware_tokens.HardwareTokenCredentialStore.read",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_كريدينتيال_ستور_اكتب": "launchpadlib.hardware_tokens.HardwareTokenCredentialStore.write",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_كريدينتيال_ستور_دو_حمّل": "launchpadlib.hardware_tokens.HardwareTokenCredentialStore.do_load",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_كريدينتيال_ستور_دو_ساف": "launchpadlib.hardware_tokens.HardwareTokenCredentialStore.do_save",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_كريدينتيالس": "launchpadlib.hardware_tokens.HardwareTokenCredentials",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_كريدينتيالس_اتاتش": "launchpadlib.hardware_tokens.HardwareTokenCredentials.attach",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_كريدينتيالس_اوثوريز_ريكويست": "launchpadlib.hardware_tokens.HardwareTokenCredentials.authorizeRequest",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_كريدينتيالس_حمّل": "launchpadlib.hardware_tokens.HardwareTokenCredentials.load",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_كريدينتيالس_حمّل_فروم_مسار": "launchpadlib.hardware_tokens.HardwareTokenCredentials.load_from_path",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_كريدينتيالس_ساف": "launchpadlib.hardware_tokens.HardwareTokenCredentials.save",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_كريدينتيالس_ساف_إلى_مسار": "launchpadlib.hardware_tokens.HardwareTokenCredentials.save_to_path",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_كريدينتيالس_ستوراج_مفتاح_فور": "launchpadlib.hardware_tokens.HardwareTokenCredentials.storage_key_for",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_كريدينتيالس_سيرياليز": "launchpadlib.hardware_tokens.HardwareTokenCredentials.serialize",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_كريدينتيالس_فروم_نص": "launchpadlib.hardware_tokens.HardwareTokenCredentials.from_string",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_كريدينتيالس_كومباتيبل": "launchpadlib.hardware_tokens.HardwareTokenCredentials.compatible",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_كريدينتيالس_هل_ابي_وري": "launchpadlib.hardware_tokens.HardwareTokenCredentials.is_api_uri",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_كريدينتيالس_ينسور_اكسيس_توكين": "launchpadlib.hardware_tokens.HardwareTokenCredentials.ensure_access_token",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_كريدينتيالس_ينفاليدات": "launchpadlib.hardware_tokens.HardwareTokenCredentials.invalidate",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_هتب": "launchpadlib.hardware_tokens.HardwareTokenHttp",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_هتب_باد_توكين": "launchpadlib.hardware_tokens.HardwareTokenHttp.bad_token",
    "لاونتشبادليب_هاردوار_توكينس_هاردوار_توكين_هتب_توكين_ريجيكتيد": "launchpadlib.hardware_tokens.HardwareTokenHttp.token_rejected",
    "لاونتشبادليب_هاردوار_توكينس_هتب_مينتينج_ترانسبورت": "launchpadlib.hardware_tokens.HttpMintingTransport",
    "لاونتشبادليب_هاردوار_توكينس_هتب_مينتينج_ترانسبورت_ريكويست_تشالينج": "launchpadlib.hardware_tokens.HttpMintingTransport.request_challenge",
    "لاونتشبادليب_هاردوار_توكينس_هتب_مينتينج_ترانسبورت_فيريفي_اسيرتيون": "launchpadlib.hardware_tokens.HttpMintingTransport.verify_assertion",
    "لاونتشبادليب_هاردوار_توكينس_وتكنو": "launchpadlib.hardware_tokens.utcnow",
    "لاونتشبادليب_هاردوار_توكينس_ونينكريبتيد_ملف_هاردوار_توكين_كريدينتيال_ستور": "launchpadlib.hardware_tokens.UnencryptedFileHardwareTokenCredentialStore",
    "لاونتشبادليب_هاردوار_توكينس_ونينكريبتيد_ملف_هاردوار_توكين_كريدينتيال_ستور_اقرأ": "launchpadlib.hardware_tokens.UnencryptedFileHardwareTokenCredentialStore.read",
    "لاونتشبادليب_هاردوار_توكينس_ونينكريبتيد_ملف_هاردوار_توكين_كريدينتيال_ستور_اكتب": "launchpadlib.hardware_tokens.UnencryptedFileHardwareTokenCredentialStore.write",
    "لاونتشبادليب_هاردوار_فاليدات_وريجين": "launchpadlib.hardware.validate_origin",
    "لاونتشبادليب_هاردوار_كونسول_ينتيراكتيون": "launchpadlib.hardware.ConsoleInteraction",
    "لاونتشبادليب_هاردوار_كونسول_ينتيراكتيون_برومبت_وب": "launchpadlib.hardware.ConsoleInteraction.prompt_up",
    "لاونتشبادليب_هاردوار_كونسول_ينتيراكتيون_تشوس": "launchpadlib.hardware.ConsoleInteraction.choose",
    "لاونتشبادليب_هاردوار_كونسول_ينتيراكتيون_ريكويست_بين": "launchpadlib.hardware.ConsoleInteraction.request_pin",
    "لاونتشبادليب_هاردوار_كونسول_ينتيراكتيون_ريكويست_وف": "launchpadlib.hardware.ConsoleInteraction.request_uv",
    "لاونتشبادليب_هاردوار_كونسول_ينتيراكتيون_سيريموني": "launchpadlib.hardware.ConsoleInteraction.ceremony",
    "لاونتشبادليب_هاردوار_نون_ينتيراكتيف_ينتيراكتيون": "launchpadlib.hardware.NonInteractiveInteraction",
    "لاونتشبادليب_هاردوار_نون_ينتيراكتيف_ينتيراكتيون_برومبت_وب": "launchpadlib.hardware.NonInteractiveInteraction.prompt_up",
    "لاونتشبادليب_هاردوار_نون_ينتيراكتيف_ينتيراكتيون_تشوس": "launchpadlib.hardware.NonInteractiveInteraction.choose",
    "لاونتشبادليب_هاردوار_نون_ينتيراكتيف_ينتيراكتيون_ريكويست_بين": "launchpadlib.hardware.NonInteractiveInteraction.request_pin",
    "لاونتشبادليب_هاردوار_نون_ينتيراكتيف_ينتيراكتيون_ريكويست_وف": "launchpadlib.hardware.NonInteractiveInteraction.request_uv",
    "لاونتشبادليب_هاردوار_هاردوار_مفتاح_خطأ": "launchpadlib.hardware.HardwareKeyError",
    "لاونتشبادليب_هاردوار_هاردوار_مفتاح_كانسيليد_خطأ": "launchpadlib.hardware.HardwareKeyCancelledError",
    "لاونتشبادليب_هاردوار_هاردوار_مفتاح_كلينت": "launchpadlib.hardware.HardwareKeyClient",
    "لاونتشبادليب_هاردوار_هاردوار_مفتاح_كلينت_جلب_اسيرتيون": "launchpadlib.hardware.HardwareKeyClient.get_assertion",
    "لاونتشبادليب_هاردوار_هاردوار_مفتاح_كلينت_ريجيستير": "launchpadlib.hardware.HardwareKeyClient.register",
    "لاونتشبادليب_هاردوار_هاردوار_مفتاح_مهلة_خطأ": "launchpadlib.hardware.HardwareKeyTimeoutError",
    "لاونتشبادليب_وريس_لوكوب_سيرفيك_روت": "launchpadlib.uris.lookup_service_root",
    "لاونتشبادليب_وريس_لوكوب_ويب_روت": "launchpadlib.uris.lookup_web_root",
    "لاونتشبادليب_وريس_ويب_روت_فور_سيرفيك_روت": "launchpadlib.uris.web_root_for_service_root",
}

LAUNCHPADLIB_CONSTS = {
    "لاونتشبادليب_فيدو_2_كومبات_افتراضي_ويباوثن_مهلة_MS": "launchpadlib.fido2compat.DEFAULT_WEBAUTHN_TIMEOUT_MS",
    "لاونتشبادليب_فيدو_2_كومبات_باسي64_MAX_بادينج": "launchpadlib.fido2compat.BASE64_MAX_PADDING",
    "لاونتشبادليب_فيدو_2_كومبات_باسي64_ينكوديد_BLOCK_SIZE": "launchpadlib.fido2compat.BASE64_ENCODED_BLOCK_SIZE",
    "لاونتشبادليب_فيدو_2_كومبات_مينتينج_تشالينج_BYTES": "launchpadlib.fido2compat.MINTING_CHALLENGE_BYTES",
    "لاونتشبادليب_كريدينتيالس_اوثوريز_ريكويست_توكين_ويث_URL_ويتينج_FOR_USER": "launchpadlib.credentials.AuthorizeRequestTokenWithURL.WAITING_FOR_USER",
    "لاونتشبادليب_كريدينتيالس_اوثوريز_ريكويست_توكين_ويث_URL_ويتينج_FOR_لاونتشباد": "launchpadlib.credentials.AuthorizeRequestTokenWithURL.WAITING_FOR_LAUNCHPAD",
    "لاونتشبادليب_كريدينتيالس_اوثوريز_ريكويست_توكين_ويث_بروسير_مهلة": "launchpadlib.credentials.AuthorizeRequestTokenWithBrowser.TIMEOUT",
    "لاونتشبادليب_كريدينتيالس_اوثوريز_ريكويست_توكين_ويث_بروسير_مهلة_ميساج": "launchpadlib.credentials.AuthorizeRequestTokenWithBrowser.TIMEOUT_MESSAGE",
    "لاونتشبادليب_كريدينتيالس_اوثوريز_ريكويست_توكين_ويث_بروسير_ويتينج_FOR_USER": "launchpadlib.credentials.AuthorizeRequestTokenWithBrowser.WAITING_FOR_USER",
    "لاونتشبادليب_كريدينتيالس_اوثوريز_ريكويست_توكين_ويث_بروسير_ويتينج_FOR_لاونتشباد": "launchpadlib.credentials.AuthorizeRequestTokenWithBrowser.WAITING_FOR_LAUNCHPAD",
    "لاونتشبادليب_كريدينتيالس_ريكويست_توكين_اوثوريزاتيون_ينجين_وناوثوريزيد_اكسيس_LEVEL": "launchpadlib.credentials.RequestTokenAuthorizationEngine.UNAUTHORIZED_ACCESS_LEVEL",
    "لاونتشبادليب_كريدينتيالس_كريدينتيالس_DICT_TOKEN_فورمات": "launchpadlib.credentials.Credentials.DICT_TOKEN_FORMAT",
    "لاونتشبادليب_كريدينتيالس_كريدينتيالس_ITEM_سيباراتور": "launchpadlib.credentials.Credentials.ITEM_SEPARATOR",
    "لاونتشبادليب_كريدينتيالس_كريدينتيالس_URI_TOKEN_فورمات": "launchpadlib.credentials.Credentials.URI_TOKEN_FORMAT",
    "لاونتشبادليب_كريدينتيالس_كريدينتيالس_نيولين": "launchpadlib.credentials.Credentials.NEWLINE",
    "لاونتشبادليب_كريدينتيالس_كيرينج_كريدينتيال_ستور_ب64ماركير": "launchpadlib.credentials.KeyringCredentialStore.B64MARKER",
    "لاونتشبادليب_لاونتشباد_EDGE_سيرفيك_ROOT": "launchpadlib.launchpad.EDGE_SERVICE_ROOT",
    "لاونتشبادليب_لاونتشباد_OAUTH_REALM": "launchpadlib.launchpad.OAUTH_REALM",
    "لاونتشبادليب_لاونتشباد_ستاجينج_سيرفيك_ROOT": "launchpadlib.launchpad.STAGING_SERVICE_ROOT",
    "لاونتشبادليب_لاونتشباد_لاونتشباد_افتراضي_فيرسيون": "launchpadlib.launchpad.Launchpad.DEFAULT_VERSION",
    "لاونتشبادليب_هاردوار_توكينس_كيرينج_هاردوار_توكين_كريدينتيال_ستور_سيرفيك": "launchpadlib.hardware_tokens.KeyringHardwareTokenCredentialStore.SERVICE",
    "لاونتشبادليب_وريس_DEV_WEB_ROOT": "launchpadlib.uris.DEV_WEB_ROOT",
    "لاونتشبادليب_وريس_DEV_سيرفيك_ROOT": "launchpadlib.uris.DEV_SERVICE_ROOT",
    "لاونتشبادليب_وريس_EDGE_WEB_ROOT": "launchpadlib.uris.EDGE_WEB_ROOT",
    "لاونتشبادليب_وريس_EDGE_سيرفيك_ROOT": "launchpadlib.uris.EDGE_SERVICE_ROOT",
    "لاونتشبادليب_وريس_LPNET_WEB_ROOT": "launchpadlib.uris.LPNET_WEB_ROOT",
    "لاونتشبادليب_وريس_LPNET_سيرفيك_ROOT": "launchpadlib.uris.LPNET_SERVICE_ROOT",
    "لاونتشبادليب_وريس_TEST_DEV_WEB_ROOT": "launchpadlib.uris.TEST_DEV_WEB_ROOT",
    "لاونتشبادليب_وريس_TEST_DEV_سيرفيك_ROOT": "launchpadlib.uris.TEST_DEV_SERVICE_ROOT",
    "لاونتشبادليب_وريس_دوجفود_WEB_ROOT": "launchpadlib.uris.DOGFOOD_WEB_ROOT",
    "لاونتشبادليب_وريس_دوجفود_سيرفيك_ROOT": "launchpadlib.uris.DOGFOOD_SERVICE_ROOT",
    "لاونتشبادليب_وريس_ستاجينج_WEB_ROOT": "launchpadlib.uris.STAGING_WEB_ROOT",
    "لاونتشبادليب_وريس_ستاجينج_سيرفيك_ROOT": "launchpadlib.uris.STAGING_SERVICE_ROOT",
    "لاونتشبادليب_وريس_قاستاجينج_WEB_ROOT": "launchpadlib.uris.QASTAGING_WEB_ROOT",
    "لاونتشبادليب_وريس_قاستاجينج_سيرفيك_ROOT": "launchpadlib.uris.QASTAGING_SERVICE_ROOT",
}

IMPORT_MODULES = ['launchpadlib', 'launchpadlib.apps', 'launchpadlib.credentials', 'launchpadlib.fido2compat', 'launchpadlib.hardware', 'launchpadlib.hardware_tokens', 'launchpadlib.launchpad', 'launchpadlib.uris']
IMPORT_CHECK = r"(?<![\w.])(?:launchpadlib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LAUNCHPADLIB_HELP = [
    "# launchpadlib - مكتبة launchpadlib للغة APL",
]

_LAUNCHPADLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _launchpadlib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LAUNCHPADLIB_CONSTS:
        return LAUNCHPADLIB_CONSTS[word]
    if word in LAUNCHPADLIB_FUNCS:
        return LAUNCHPADLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LAUNCHPADLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LAUNCHPADLIB_TOKEN.sub(_launchpadlib_replace, text)
