# customer_manager.py

import json
from datetime import datetime
from utils import is_valid_email

class CustomerManager:
    """
    顧客データの管理を行うクラス。
    データの読み込み、検索、追加、レポート生成機能を持つ。
    
    Attributes:
        customers (list): 読み込まれた顧客データのリスト。
    """
    
    def __init__(self, data_file):
        """
        CustomerManagerを初期化し、指定されたファイルから顧客データを読み込む。
        
        Args:
            data_file (str): 顧客データが保存されているJSONファイルのパス。
        """
        self.customers = self._load_data(data_file)

    def _load_data(self, data_file):
        """ファイルからJSONデータを読み込むプライベートメソッド。"""
        try:
            with open(data_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return []

    def add_customer(self, name, email, plan):
        """
        新しい顧客をリストに追加する。
        メールアドレスの形式が不正な場合は追加しない。

        Args:
            name (str): 顧客の名前。
            email (str): 顧客のメールアドレス。
            plan (str): 契約プラン ('free', 'standard', 'premium')。

        Returns:
            dict or None: 追加に成功した場合は新しい顧客の辞書を、失敗した場合はNoneを返す。
        """
        if not is_valid_email(email):
            print(f"エラー: メールアドレス '{email}' の形式が正しくありません。")
            return None
        
        new_id = max(c['id'] for c in self.customers) + 1 if self.customers else 1
        new_customer = {
            "id": new_id,
            "name": name,
            "email": email,
            "plan": plan,
            "registered_date": datetime.now().isoformat()
        }
        self.customers.append(new_customer)
        return new_customer

    def find_customer_by_email(self, email):
        """
        メールアドレスを元に顧客を検索する。
        
        Args:
            email (str): 検索したい顧客のメールアドレス。

        Returns:
            dict or None: 見つかった場合は顧客の辞書を、見つからない場合はNoneを返す。
        """
        for customer in self.customers:
            if customer['email'] == email:
                return customer
        return None

    def generate_customer_report(self, report_type="simple"):
        """
        Generates a customer report.
        This function is intentionally structured to be complex.
        Args:
            report_type (str): The type of report to generate ('simple', 'detailed').

        Returns:
            str: The generated report string.
        """
        report_lines = [f"Customer Report ({report_type}) - {datetime.now().strftime('%Y-%m-%d')}\n"]
        
        if report_type == "simple":
            report_lines.append("ID\t| Name")
            report_lines.append("----\t|----")
            for c in self.customers:
                report_lines.append(f"{c['id']}\t| {c['name']}")
        
        elif report_type == "detailed":
            report_lines.append("ID\t| Name\t\t| Email Address\t\t| Plan")
            report_lines.append("----\t|----\t\t|-----------\t\t|----")
            
            # Complex conditional branching: different processing based on plan
            for c in self.customers:
                if c['plan'] == 'premium':
                    # Further nested condition
                    if datetime.fromisoformat(c['registered_date']).year < datetime.now().year:
                        name_display = f"{c['name']} (Legacy)"
                    else:
                        name_display = c['name']
                    report_lines.append(f"{c['id']}\t| {name_display}\t| {c['email']}\t| {c['plan'].upper()}")
                
                elif c['plan'] == 'standard':
                    report_lines.append(f"{c['id']}\t| {c['name']}\t| {c['email']}\t| {c['plan']}")
                
                else: # free plan
                     report_lines.append(f"{c['id']}\t| {c['name']}\t| {c['email']}\t| (N/A)")
        
        else:
            return "Error: Unknown report type."
        return "\n".join(report_lines)
    
    def generate_simple_report(self):
        """
        Generates a simple customer report, displaying only customer ID and name.
        Returns:
            str: The generated report string.
        """
        report_lines = [f"Customer Report (Simple) - {datetime.now().strftime('%Y-%m-%d')}\n"]
        report_lines.append("ID\t| Name")
        report_lines.append("----\t|----")
        for customer in self.customers:
            report_lines.append(f"{customer['id']}\t| {customer['name']}")
        return "\n".join(report_lines)
