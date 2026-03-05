"""
抖音评论采集脚本
用途：学术研究 - 房地产经纪账号评论区系统编码数据收集
说明：仅采集公开评论内容，请求间隔模拟正常浏览，不破解任何安全机制
"""

import requests
import json
import time
import random
import csv
import os
from datetime import datetime


# ─── 配置区（运行前修改这里）────────────────────────────────────────

# 目标视频的 aweme_id（视频URL末尾的数字串）
# 例：https://www.douyin.com/video/7234567890123456789 → 7234567890123456789
TARGET_VIDEOS = [
    # 格式：("视频ID", "账号名", "时期标注")
    # ("7234567890123456789", "房产老陆", "T1_积累期"),
    # ("7234567890123456780", "房产老陆", "T2_转型期"),
]

# 每条视频最多采集的评论数
MAX_COMMENTS_PER_VIDEO = 200

# 请求间隔（秒），建议3-6秒，模拟正常浏览
REQUEST_INTERVAL = (3, 6)

# 输出文件路径
OUTPUT_CSV = "douyin_comments_output.csv"

# ─── Cookie（必填）────────────────────────────────────────────────
# 步骤：浏览器打开抖音并登录 → F12开发者工具 → Network面板
# → 找任意一条对抖音域名的请求 → 复制Request Headers里的Cookie值
# 粘贴在下方引号内
COOKIE = ""

# ─── Headers ────────────────────────────────────────────────────
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Referer": "https://www.douyin.com/",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Cookie": COOKIE,
}


# ─── 核心函数 ────────────────────────────────────────────────────

def fetch_comments(aweme_id: str, cursor: int = 0) -> dict:
    """
    请求单页评论数据
    cursor=0 为第一页，后续翻页使用返回值中的 next_cursor
    """
    url = "https://www.douyin.com/aweme/v1/web/comment/list/"
    params = {
        "aweme_id": aweme_id,
        "cursor": cursor,
        "count": 20,          # 每页20条，官方默认值
        "item_type": 0,
    }
    try:
        resp = requests.get(url, headers=HEADERS, params=params, timeout=10)
        resp.raise_for_status()
        return resp.json()
    except requests.exceptions.RequestException as e:
        print(f"  请求失败: {e}")
        return {}


def parse_comments(data: dict) -> list[dict]:
    """从响应数据中提取评论字段"""
    comments = []
    for item in data.get("comments", []) or []:
        comments.append({
            "comment_id":   item.get("cid", ""),
            "text":         item.get("text", ""),
            "nickname":     item.get("user", {}).get("nickname", ""),
            "create_time":  datetime.fromtimestamp(
                                item.get("create_time", 0)
                            ).strftime("%Y-%m-%d %H:%M:%S"),
            "digg_count":   item.get("digg_count", 0),
            "reply_count":  item.get("reply_comment_total", 0),
        })
    return comments


def collect_video_comments(
    aweme_id: str,
    account_name: str,
    period_label: str,
    max_count: int = MAX_COMMENTS_PER_VIDEO,
) -> list[dict]:
    """
    采集单条视频的评论，自动翻页直到达到 max_count 或无更多评论
    """
    all_comments = []
    cursor = 0
    page = 1

    print(f"\n▶ 开始采集：{account_name} | {period_label} | 视频ID {aweme_id}")

    while len(all_comments) < max_count:
        print(f"  第 {page} 页（已采集 {len(all_comments)} 条）...", end=" ")

        data = fetch_comments(aweme_id, cursor)

        if not data:
            print("返回空数据，停止")
            break

        comments = parse_comments(data)
        if not comments:
            print("无更多评论，停止")
            break

        # 附加元数据
        for c in comments:
            c["aweme_id"]     = aweme_id
            c["account_name"] = account_name
            c["period"]       = period_label
            # 编码列（留空，后续人工填写）
            c["code"]         = ""
            c["code_reason"]  = ""

        all_comments.extend(comments)
        print(f"本页 {len(comments)} 条，累计 {len(all_comments)} 条")

        # 判断是否有下一页
        has_more = data.get("has_more", 0)
        if not has_more:
            print("  已到最后一页")
            break

        cursor = data.get("cursor", cursor + 20)
        page += 1

        # 随机等待，模拟正常浏览
        wait = random.uniform(*REQUEST_INTERVAL)
        print(f"  等待 {wait:.1f} 秒...")
        time.sleep(wait)

    return all_comments[:max_count]


def save_to_csv(all_comments: list[dict], filepath: str):
    """保存到CSV，包含编码列（供后续人工填写）"""
    if not all_comments:
        print("无数据可保存")
        return

    fieldnames = [
        "account_name", "period", "aweme_id",
        "comment_id", "create_time",
        "nickname", "text",
        "digg_count", "reply_count",
        "code",         # 人工填写：A/B/C/D
        "code_reason",  # 人工填写：一句话说明
    ]

    with open(filepath, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_comments)

    print(f"\n✓ 已保存 {len(all_comments)} 条评论 → {filepath}")


# ─── 主流程 ─────────────────────────────────────────────────────

def main():
    if not COOKIE:
        print("⚠ 请先在脚本顶部填写 Cookie，否则请求会被拒绝")
        return

    if not TARGET_VIDEOS:
        print("⚠ 请在 TARGET_VIDEOS 中填写目标视频ID")
        return

    all_results = []

    for aweme_id, account_name, period_label in TARGET_VIDEOS:
        comments = collect_video_comments(
            aweme_id, account_name, period_label
        )
        all_results.extend(comments)

        # 视频间额外等待，避免频率过高
        if TARGET_VIDEOS.index((aweme_id, account_name, period_label)) < len(TARGET_VIDEOS) - 1:
            gap = random.uniform(8, 15)
            print(f"\n视频切换，等待 {gap:.1f} 秒...")
            time.sleep(gap)

    save_to_csv(all_results, OUTPUT_CSV)

    # 打印简单统计
    print(f"\n{'─'*40}")
    print(f"采集完成：共 {len(all_results)} 条评论")
    accounts = {}
    for c in all_results:
        key = f"{c['account_name']} | {c['period']}"
        accounts[key] = accounts.get(key, 0) + 1
    for k, v in accounts.items():
        print(f"  {k}：{v} 条")


if __name__ == "__main__":
    main()
