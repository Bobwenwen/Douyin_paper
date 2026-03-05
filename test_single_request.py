"""
单页评论请求测试脚本
用途：用一个视频ID测试 API 可达性，打印原始 JSON 结构，
      以便确认字段名称后再正式填写 douyin_comments.py
"""

import requests
import json

# ─── 填写这两项后运行 ──────────────────────────────────────────
# 视频URL示例：https://www.douyin.com/video/7234567890123456789
TEST_AWEME_ID = "7234567890123456789"   # ← 替换为真实视频ID

# 浏览器F12 → Network → 任意抖音请求 → Request Headers → Cookie
COOKIE = ""                              # ← 粘贴你的Cookie
# ──────────────────────────────────────────────────────────────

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


def main():
    if not COOKIE:
        print("⚠  请先填写 COOKIE 再运行")
        return

    url = "https://www.douyin.com/aweme/v1/web/comment/list/"
    params = {
        "aweme_id": TEST_AWEME_ID,
        "cursor": 0,
        "count": 20,
        "item_type": 0,
    }

    print(f"► 请求视频：{TEST_AWEME_ID}")
    print(f"► URL：{url}")
    print(f"► 参数：{params}\n")

    try:
        resp = requests.get(url, headers=HEADERS, params=params, timeout=10)
        print(f"HTTP 状态码：{resp.status_code}")
        print(f"响应 Content-Type：{resp.headers.get('Content-Type', '未知')}\n")

        data = resp.json()
    except requests.exceptions.RequestException as e:
        print(f"请求异常：{e}")
        return
    except json.JSONDecodeError:
        print("响应不是合法 JSON，原始内容（前500字符）：")
        print(resp.text[:500])
        return

    # ── 打印完整原始 JSON ──────────────────────────────────────
    print("=" * 60)
    print("原始 JSON 结构（完整）：")
    print("=" * 60)
    print(json.dumps(data, ensure_ascii=False, indent=2))

    # ── 顶层字段概览 ──────────────────────────────────────────
    print("\n" + "=" * 60)
    print("顶层字段概览：")
    print("=" * 60)
    for k, v in data.items():
        if isinstance(v, list):
            print(f"  {k}: list（{len(v)} 项）")
        elif isinstance(v, dict):
            print(f"  {k}: dict，子键 = {list(v.keys())}")
        else:
            print(f"  {k}: {v}")

    # ── 第一条评论字段预览 ─────────────────────────────────────
    comments = data.get("comments") or []
    if comments:
        print("\n" + "=" * 60)
        print(f"第一条评论字段（共 {len(comments)} 条）：")
        print("=" * 60)
        print(json.dumps(comments[0], ensure_ascii=False, indent=2))
    else:
        print("\n⚠  返回数据中 'comments' 为空或不存在")
        print("   可能原因：Cookie 失效 / 视频无评论 / 接口参数有误")


if __name__ == "__main__":
    main()
