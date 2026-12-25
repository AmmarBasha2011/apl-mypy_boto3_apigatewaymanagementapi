"""مولّد تلقائياً — مكتبة mypy_boto3_apigatewaymanagementapi لـ APL.

مكتبة mypy_boto3_apigatewaymanagementapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mypy_boto3_apigatewaymanagementapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MYPY_BOTO3_APIGATEWAYMANAGEMENTAPI_FUNCS = {
    "مكتبة_كلينت_ابي_جاتيوي_ماناجيمينت_ابي_كلينت": "mypy_boto3_apigatewaymanagementapi.client.ApiGatewayManagementApiClient",
    "مكتبة_كلينت_ابي_جاتيوي_ماناجيمينت_ابي_كلينت_احذف_كونيكتيون": "mypy_boto3_apigatewaymanagementapi.client.ApiGatewayManagementApiClient.delete_connection",
    "مكتبة_كلينت_ابي_جاتيوي_ماناجيمينت_ابي_كلينت_بوست_إلى_كونيكتيون": "mypy_boto3_apigatewaymanagementapi.client.ApiGatewayManagementApiClient.post_to_connection",
    "مكتبة_كلينت_ابي_جاتيوي_ماناجيمينت_ابي_كلينت_جلب_كونيكتيون": "mypy_boto3_apigatewaymanagementapi.client.ApiGatewayManagementApiClient.get_connection",
    "مكتبة_كلينت_ابي_جاتيوي_ماناجيمينت_ابي_كلينت_جينيرات_بريسيجنيد_ورل": "mypy_boto3_apigatewaymanagementapi.client.ApiGatewayManagementApiClient.generate_presigned_url",
    "مكتبة_كلينت_ابي_جاتيوي_ماناجيمينت_ابي_كلينت_كان_باجينات": "mypy_boto3_apigatewaymanagementapi.client.ApiGatewayManagementApiClient.can_paginate",
    "مكتبة_كلينت_يكسيبتيونس": "mypy_boto3_apigatewaymanagementapi.client.Exceptions",
    "مكتبة_نوع_ديفس_احذف_كونيكتيون_ريكويست_نوع_ديف": "mypy_boto3_apigatewaymanagementapi.type_defs.DeleteConnectionRequestTypeDef",
    "مكتبة_نوع_ديفس_بوست_إلى_كونيكتيون_ريكويست_نوع_ديف": "mypy_boto3_apigatewaymanagementapi.type_defs.PostToConnectionRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_كونيكتيون_ريسبونس_نوع_ديف": "mypy_boto3_apigatewaymanagementapi.type_defs.GetConnectionResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_كونيكتيون_ريكويست_نوع_ديف": "mypy_boto3_apigatewaymanagementapi.type_defs.GetConnectionRequestTypeDef",
    "مكتبة_نوع_ديفس_ريسبونس_ميتاداتا_نوع_ديف": "mypy_boto3_apigatewaymanagementapi.type_defs.ResponseMetadataTypeDef",
    "مكتبة_نوع_ديفس_يدينتيتي_نوع_ديف": "mypy_boto3_apigatewaymanagementapi.type_defs.IdentityTypeDef",
    "مكتبة_نوع_ديفس_يمبتي_ريسبونس_ميتاداتا_نوع_ديف": "mypy_boto3_apigatewaymanagementapi.type_defs.EmptyResponseMetadataTypeDef",
}

MYPY_BOTO3_APIGATEWAYMANAGEMENTAPI_CONSTS = {
}

IMPORT_MODULES = ['mypy_boto3_apigatewaymanagementapi', 'mypy_boto3_apigatewaymanagementapi.client', 'mypy_boto3_apigatewaymanagementapi.type_defs']
IMPORT_CHECK = r"(?<![\w.])(?:mypy_boto3_apigatewaymanagementapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MYPY_BOTO3_APIGATEWAYMANAGEMENTAPI_HELP = [
    "# mypy_boto3_apigatewaymanagementapi - مكتبة mypy_boto3_apigatewaymanagementapi للغة APL",
]

_MYPY_BOTO3_APIGATEWAYMANAGEMENTAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mypy_boto3_apigatewaymanagementapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MYPY_BOTO3_APIGATEWAYMANAGEMENTAPI_CONSTS:
        return MYPY_BOTO3_APIGATEWAYMANAGEMENTAPI_CONSTS[word]
    if word in MYPY_BOTO3_APIGATEWAYMANAGEMENTAPI_FUNCS:
        return MYPY_BOTO3_APIGATEWAYMANAGEMENTAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MYPY_BOTO3_APIGATEWAYMANAGEMENTAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MYPY_BOTO3_APIGATEWAYMANAGEMENTAPI_TOKEN.sub(_mypy_boto3_apigatewaymanagementapi_replace, text)
