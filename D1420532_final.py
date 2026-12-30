# 上機實作：廣告成效分析與投放建議
# 班級：請填入班級
# 學號：D1420532
# 姓名：陳慕希

ads = [
    {"campaign": " A_Search ", "impressions": 1000,
     "clicks": 30, "cost": 600, "orders": 6},
    {"campaign": "B_Social", "impressions": 2000,
     "clicks": 40, "cost": 600, "orders": 3},
    {"campaign": "C_Video", "impressions": 0,
     "clicks": 0, "cost": 0, "orders": 0},
    {"campaign": "D_Email", "impressions": 500,
     "clicks": 20, "cost": 200, "orders": 0},
    {"campaign": "E_Retarget", "impressions": 1000,
     "clicks": 40, "cost": 900, "orders": 6},
    {"campaign": "F_Event", "impressions": 1000,
     "clicks": 0, "cost": 0, "orders": 0},
]


def calc_metrics(impressions, clicks, cost, orders):
    ctr = None if impressions == 0 else clicks / impressions
    cpa = None if orders == 0 else cost / orders
    return ctr, cpa


def decide(impressions, ctr, cpa, ctr_min=0.03, cpa_limit=100):
    if impressions == 0:
        return "尚無曝光"
    if ctr >= ctr_min and cpa is not None and cpa <= cpa_limit:
        return "加碼"
    if ctr >= ctr_min:
        return "觀察轉換"
    return "換素材"


def run_test(test_name, dataset, ctr_min=0.03, cpa_limit=100):
    print(f"=== {test_name} (CTR_MIN={ctr_min}, CPA_LIMIT={cpa_limit}) ===")

    scale_list = []
    counts = {
        "尚無曝光": 0,
        "加碼": 0,
        "觀察轉換": 0,
        "換素材": 0,
    }
    total_impressions = 0
    total_clicks = 0
    total_cost = 0
    total_orders = 0

    for ad in dataset:
        clean_name = ad["campaign"].strip().lower()
        imp = ad["impressions"]
        clk = ad["clicks"]
        cost = ad["cost"]
        orders = ad["orders"]

        ctr, cpa = calc_metrics(imp, clk, cost, orders)
        action = decide(imp, ctr, cpa, ctr_min=ctr_min, cpa_limit=cpa_limit)

        counts[action] += 1
        if action == "加碼":
            scale_list.append(clean_name)

        total_impressions += imp
        total_clicks += clk
        total_cost += cost
        total_orders += orders

        ctr_str = "NA" if ctr is None else f"{ctr:.2%}"
        cpa_str = "NA" if cpa is None else f"{cpa:.2f}"
        print(f"{clean_name}  CTR={ctr_str}  CPA={cpa_str}  建議={action}")

    overall_ctr, overall_cpa = calc_metrics(
        total_impressions, total_clicks, total_cost, total_orders
    )
    overall_ctr_str = "NA" if overall_ctr is None else f"{overall_ctr:.2%}"
    overall_cpa_str = "NA" if overall_cpa is None else f"{overall_cpa:.2f}"

    print("--- 整體摘要 ---")
    print(f"廣告數: {len(dataset)}")
    print(
        f"分類筆數: 尚無曝光={counts['尚無曝光']}, 加碼={counts['加碼']}, "
        f"觀察轉換={counts['觀察轉換']}, 換素材={counts['換素材']}"
    )
    print(f"加碼名單: {scale_list}")
    print(
        f"四項總數: 總曝光={total_impressions}, 總點擊={total_clicks}, "
        f"總花費={total_cost}, 總訂單={total_orders}"
    )
    print(f"整體指標: 整體 CTR={overall_ctr_str}, 整體 CPA={overall_cpa_str}")
    print()


if __name__ == "__main__":
    run_test("測試一", ads, ctr_min=0.03, cpa_limit=100)
    run_test("測試二", ads, ctr_min=0.04, cpa_limit=100)
    run_test("測試三", [ads[2]], ctr_min=0.03, cpa_limit=100)
    run_test("測試四", [], ctr_min=0.03, cpa_limit=100)
