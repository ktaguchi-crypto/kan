# main.py

import customer_manager
from utils import format_name

def run_application():
    """
    アプリケーションを実行し、顧客管理の一連の操作を行います。
    """
    print("顧客管理システムを開始します。")
    
    # マネージャーを初期化
    manager = customer_manager.CustomerManager(data_file='data/customers.json')
    
    # --- 機能1: 新規顧客の追加 ---
    print("\n--- 新規顧客を追加 ---")
    new_customer = manager.add_customer(name="Yamada Taro", email="taro.yamada@example.com", plan="premium")
    if new_customer:
        print(f"顧客 '{format_name(new_customer['name'])}' を追加しました。")
    
    # --- 機能2: 顧客の検索 ---
    print("\n--- 顧客を検索 ---")
    found_customer = manager.find_customer_by_email("sato.jiro@example.com")
    if found_customer:
        print(f"メールアドレスで顧客 '{format_name(found_customer['name'])}' を見つけました。")
    else:
        print("指定されたメールアドレスの顧客は見つかりませんでした。")
        
    # --- 機能3: 顧客レポートの生成 ---
    # この機能は複雑なロジックを含んでいるため、改修コストの分析対象となる
    print("\n--- 顧客レポートを生成 ---")
    
    # シンプルなレポート
    print("\n[シンプルレポート]")
    simple_report = manager.generate_customer_report(report_type="simple")
    print(simple_report)
    
    # 詳細なレポート
    print("\n[詳細レポート]")
    detailed_report = manager.generate_customer_report(report_type="detailed")
    print(detailed_report)


if __name__ == "__main__":
    run_application()