import os
import sys
import re

# Add backend database to sys.path
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "backend", "database"))
from db_manager import execute_raw_sql

class NL2SQLEngine:
    def __init__(self):
        self.table_name = "sales_records"
        self.schema_info = {
            "order_id": "VARCHAR(50)",
            "order_date": "DATE (YYYY-MM-DD)",
            "customer_name": "VARCHAR(100)",
            "segment": "VARCHAR(50) (Consumer, Corporate, Home Office)",
            "region": "VARCHAR(50) (West, East, Central, South)",
            "state": "VARCHAR(50)",
            "category": "VARCHAR(50) (Technology, Furniture, Office Supplies)",
            "sub_category": "VARCHAR(50) (Tables, Copiers, Phones, Paper, etc.)",
            "product_name": "VARCHAR(200)",
            "sales": "FLOAT (Revenue)",
            "quantity": "INTEGER",
            "discount": "FLOAT (0.0 to 0.4)",
            "profit": "FLOAT (Net Profit)"
        }

    def generate_sql(self, user_prompt: str) -> dict:
        prompt_lower = user_prompt.lower().strip()
        
        sql = ""
        chart_type = "bar"
        title = "Query Result"

        # 1. Intent Matching Rules
        if any(w in prompt_lower for w in ["losing money", "loss", "unprofitable", "negative profit"]):
            sql = f"SELECT category, sub_category, ROUND(SUM(sales), 2) AS total_sales, ROUND(SUM(profit), 2) AS total_profit FROM {self.table_name} GROUP BY category, sub_category HAVING SUM(profit) < 0 ORDER BY total_profit ASC LIMIT 10;"
            chart_type = "bar"
            title = "Unprofitable Sub-Categories (Loss Leaders)"

        elif any(w in prompt_lower for w in ["category", "categories", "product line"]):
            sql = f"SELECT category, ROUND(SUM(sales), 2) AS total_sales, ROUND(SUM(profit), 2) AS total_profit FROM {self.table_name} GROUP BY category ORDER BY total_sales DESC;"
            chart_type = "bar"
            title = "Total Sales & Profit by Category"

        elif any(w in prompt_lower for w in ["monthly", "month", "trend", "timeline", "over time"]):
            sql = f"SELECT strftime('%Y-%m', order_date) AS year_month, ROUND(SUM(sales), 2) AS total_sales, ROUND(SUM(profit), 2) AS total_profit FROM {self.table_name} GROUP BY strftime('%Y-%m', order_date) ORDER BY year_month;"
            chart_type = "line"
            title = "Monthly Revenue & Net Profit Trend"

        elif any(w in prompt_lower for w in ["region", "regional", "territory"]):
            sql = f"SELECT region, ROUND(SUM(sales), 2) AS total_sales, ROUND(SUM(profit), 2) AS total_profit FROM {self.table_name} GROUP BY region ORDER BY total_sales DESC;"
            chart_type = "doughnut"
            title = "Regional Sales Revenue Share"

        elif any(w in prompt_lower for w in ["segment", "customer type", "customer segment"]):
            sql = f"SELECT segment, ROUND(SUM(sales), 2) AS total_sales, ROUND(SUM(profit), 2) AS total_profit, COUNT(DISTINCT order_id) AS total_orders FROM {self.table_name} GROUP BY segment ORDER BY total_sales DESC;"
            chart_type = "pie"
            title = "Customer Segment Performance"

        elif any(w in prompt_lower for w in ["top product", "top products", "best selling", "most revenue"]):
            sql = f"SELECT product_name, category, ROUND(SUM(sales), 2) AS total_sales, ROUND(SUM(profit), 2) AS total_profit FROM {self.table_name} GROUP BY product_name, category ORDER BY total_sales DESC LIMIT 10;"
            chart_type = "bar"
            title = "Top 10 Revenue Generating Products"

        elif any(w in prompt_lower for w in ["state", "states"]):
            sql = f"SELECT state, region, ROUND(SUM(sales), 2) AS total_sales, ROUND(SUM(profit), 2) AS total_profit FROM {self.table_name} GROUP BY state, region ORDER BY total_sales DESC LIMIT 10;"
            chart_type = "bar"
            title = "Top 10 Performing States"

        else:
            # Default Summary Query
            sql = f"SELECT category, sub_category, COUNT(DISTINCT order_id) AS total_orders, ROUND(SUM(sales), 2) AS total_sales, ROUND(SUM(profit), 2) AS total_profit FROM {self.table_name} GROUP BY category, sub_category ORDER BY total_sales DESC LIMIT 10;"
            chart_type = "bar"
            title = "Executive Overview Query Result"

        # 2. Execute SQL Query safely against Database
        try:
            exec_res = execute_raw_sql(sql)
            return {
                "user_prompt": user_prompt,
                "sql_query": sql,
                "title": title,
                "chart_type": chart_type,
                "columns": exec_res["columns"],
                "rows": exec_res["rows"],
                "row_count": exec_res["row_count"],
                "status": "SUCCESS"
            }
        except Exception as e:
            return {
                "user_prompt": user_prompt,
                "sql_query": sql,
                "title": title,
                "chart_type": chart_type,
                "columns": [],
                "rows": [],
                "row_count": 0,
                "status": "ERROR",
                "error": str(e)
            }

nl2sql_engine = NL2SQLEngine()

if __name__ == "__main__":
    test_res = nl2sql_engine.generate_sql("Which products are losing money?")
    print(f"Generated SQL: {test_res['sql_query']}")
    print(f"Returned {test_res['row_count']} rows across columns: {test_res['columns']}")
