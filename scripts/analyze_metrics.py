"""视频数据复盘工具。

读取 metrics_example.csv，计算互动率与带货转化率。
互动率 = (点赞 + 评论 + 转发) / 播放量
带货转化率 = 带货单量 / 播放量
"""


def load_metrics(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        header = f.readline().strip().split(",")
        for line in f:
            parts = line.strip().split(",")
            if len(parts) != len(header):
                continue
            rows.append(dict(zip(header, parts)))
    return rows


def analyze(rows):
    results = []
    for row in rows:
        views = float(row["views"])
        likes = float(row["likes"])
        comments = float(row["comments"])
        shares = float(row["shares"])
        sales = float(row["sales"])

        interaction_rate = (likes + comments + shares) / views
        conversion_rate = sales / views

        results.append(
            {
                "video_id": row["video_id"],
                "interaction_rate": round(interaction_rate, 4),
                "conversion_rate": round(conversion_rate, 4),
            }
        )
    return results


def main():
    rows = load_metrics("data/metrics_example.csv")
    for item in analyze(rows):
        print(
            f"{item['video_id']}: "
            f"互动率 {item['interaction_rate']:.2%}, "
            f"带货转化率 {item['conversion_rate']:.2%}"
        )


if __name__ == "__main__":
    main()
