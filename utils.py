# utils.py

import re

def is_valid_email(email):
    """
    メールアドレスが基本的な形式に沿っているか検証する。

    Args:
        email (str): 検証するメールアドレス。

    Returns:
        bool: 形式が正しければTrue、そうでなければFalse。
    """
    # 簡単な正規表現によるチェック
    if re.match(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$", email):
        return True
    return False

def format_name(name):
    """
    名前に敬称「様」を付けて返す。

    Args:
        name (str): 対象の名前。

    Returns:
        str: フォーマットされた名前。
    """
    return f"{name} 様"