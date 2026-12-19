import csv
import os

# このプログラム（main.py）があるフォルダの場所を自動取得する
base_dir = os.path.dirname(__file__)

# --- 1. 設定ファイル（settings.csv）から集計対象の条件を読み込む ---
target_statuses = []
settings_path = os.path.join(base_dir, "settings.csv")
with open(settings_path, mode="r", encoding="utf-8") as setting_file:
    setting_reader = csv.DictReader(setting_file)
    for row in setting_reader:
        target_statuses.append(row["target_status"])

sales_summary = {}

# --- 2. 注文データの読み込みと集計 ---
orders_path = os.path.join(base_dir, "orders.csv")
with open(orders_path, mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if row["status"] in target_statuses:
            item = row["item"]
            price = int(row["price"])
            if item in sales_summary:
                sales_summary[item] += price
            else:
                sales_summary[item] = price

# --- 3. 集計結果を新しいCSVファイルに書き出す ---
report_path = os.path.join(base_dir, "sales_report.csv")
with open(report_path, mode="w", encoding="utf-8-sig", newline="") as out_file:
    writer = csv.writer(out_file)
    writer.writerow(["商品名", "確定売上金額"])
    for item, total in sales_summary.items():
        writer.writerow([item, total])

print(f"条件 {target_statuses} での売上レポート出力が完了しました！")
