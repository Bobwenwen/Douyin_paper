"""
单页评论请求测试脚本
用途：用一个视频ID测试 API 可达性，打印原始 JSON 结构，
      以便确认字段名称后再正式填写 douyin_comments.py
"""

import requests
import json

# ─── 填写这两项后运行 ──────────────────────────────────────────
# 视频URL示例：https://www.douyin.com/video/7234567890123456789
TEST_AWEME_ID = "7610746013309013290"   # ← 替换为真实视频ID

# 浏览器F12 → Network → 任意抖音请求 → Request Headers → Cookie
COOKIE = "enter_pc_once=1; UIFID_TEMP=e3b4cbff814331e10738d4b0ca1195207b8054e7f97d772f5caebc86037fab86ea6a283b317d76e0691b01591474f3312bd1b798100cf04fec7992fd5c56bfa5f0bad4bfa89007628ca2149abf614636b487151c102de26c901a355386a6d250489faf48733a7bbcd503b4e97f73f822; hevc_supported=true; fpk1=U2FsdGVkX18+HSGP0srjfYhf3dFXH271UDGxPNCkldhTnK14Ioqi8r/QUSeuoGBHZ9WYdrUHFG5NszGKXmg6GA==; fpk2=76a02e3b7c9b39b51bd1ef658e740b35; UIFID=e3b4cbff814331e10738d4b0ca1195207b8054e7f97d772f5caebc86037fab86ea6a283b317d76e0691b01591474f3312bd1b798100cf04fec7992fd5c56bfa5a2fcd026b9c3d18974ca0c2fbcd9dd0fd7bba852439ab97e039a24c60fff8eed1c886bf8be9e464c61c2a85205d968a0bdedc2ca4d546204cb316e181715ad9080a940a8b16eec415f05ac3913bb4dd50175e43373b60012071bed7da4e146293a7302f16867b225253be41f7e64ebcf688ab69a97921a9be9bfdbc27c164227; bd_ticket_guard_client_web_domain=2; SEARCH_RESULT_LIST_TYPE=%22single%22; volume_info=%7B%22isUserMute%22%3Afalse%2C%22isMute%22%3Atrue%2C%22volume%22%3A0.5%7D; s_v_web_id=verify_mkv6q1cm_YvKSBz4c_zddV_4uEE_BK2s_7RbzeOn47M5L; passport_csrf_token=069353fefd9e42a5f790b64cb1ff2589; passport_csrf_token_default=069353fefd9e42a5f790b64cb1ff2589; xgplayer_device_id=46567967099; xgplayer_user_id=789782162558; SEARCH_UN_LOGIN_PV_CURR_DAY=%7B%22date%22%3A1771561276584%2C%22count%22%3A1%7D; __ac_nonce=069a9a3fe000f56a3bf06; __ac_signature=_02B4Z6wo00f01p-BM8gAAIDBEimKQ9mwvh6foTdAAM5Wd6; douyin.com; xg_device_score=7.906256201494976; device_web_cpu_core=16; device_web_memory_size=8; architecture=amd64; dy_swidth=1763; dy_sheight=991; strategyABtestKey=%221772725260.294%22; is_dash_user=1; ttwid=1%7CklbcGu4CrWyJ8ZYveWnxXNwsmkt6BUZQjSEW7X5Wsyk%7C1772725258%7C6063b1562fbb7d59257a0519a4e5228ddf79e92243cf9df6a9439fd29991a227; gulu_source_res=eyJwX2luIjoiMTFjNzA1YmRiZTExNmNmYjhiODQyNDUwNTVmMmJiZTEzYjg1MGIyMmUwYzcyMzk0MGM5NzVkNzY0YWFlNDU0YyJ9; sdk_source_info=7e276470716a68645a606960273f276364697660272927676c715a6d6069756077273f276364697660272927666d776a68605a607d71606b766c6a6b5a7666776c7571273f275e58272927666a6b766a69605a696c6061273f27636469766027292762696a6764695a7364776c6467696076273f275e582729277672715a646971273f2763646976602729277f6b5a666475273f2763646976602729276d6a6e5a6b6a716c273f2763646976602729276c6b6f5a7f6367273f27636469766027292771273f2730353c32353030373237323234272927676c715a75776a716a666a69273f2763646976602778; bit_env=2Rm5-yhowckejsCQHPNwagpPnIJVDquv0hq_c8GECMm8bcPGWXwqzNF57BGp-AN1ZcrBa0udifBA9fa4yW0rGxlu6TLMJ12YvAxfSUeSgMYy9mcb-C3pMq0FnlgzOU_hpUhO1zqlB5ncmWua2J0CVCETXk6O2Fl9Rtjyb-KpPA7h6E8_0PfUVJTPBX50ZHQ_fm_O_iFGWItaJxoHueVjYMDaxnOtOR4YKiptXmQxpXkm1R-bQNSY-GkWRgKjoeRHSvYe1MqTJYk4X0sVPFBlwHANKeQnymCu0waQP2B547OVQ_3F6zmdGWbPqrpl1-_49f6u01GvR12SRM4tH5zYgiopBBvrpaIT_MKX6W0EL_jOZ2Kb_jtwKz6JG56oM_GD_4Dd4Cr1lNhoGmRuHE64YI568nDtBUdedJLgWczLX6H0QDgISBana6e3Dq3Tt5igueWLgM-a7lRHSLf0SM6AWSlfFHR3h2lhTOOWLELxVFbxR6WktqE4GSH-73apXOJJdIlvFwuVRBJOxIFpB2riLGOwj6Uz4gceHWVmKa-Mdtc%3D; passport_auth_mix_state=9u8fu4spd0bnb5lcqgjc9bv770nbyg20; passport_mfa_token=CjeuLXJMFYV%2FCYD463BB5LJWHN2DMXLwh6dTLlrG10h3t7HXbAZoSVXV23yQvgA2LIb7RroNccsXGkoKPAAAAAAAAAAAAABQJX%2FvRf3t%2BcAqm1udvNanh19TzON6ATS5qDmfBDc3ZdjGdoQvRIzw81DC%2BGMj4HjcsRCOposOGPax0WwgAiIBAzTxNuk%3D; d_ticket=0b9608d48c9a4d17a92503e86bb003e950a4b; passport_assist_user=CkFTfAVCnXsg_vYLYzqutlqVy_shpSpJpqKbyrC3vBSfhEhBjRO1bT9KtoISHMgfLhAhw25lXt6se9TFGRlt-m101BpKCjwAAAAAAAAAAAAAUCVJClzfrkYpm60ZXLPeeJ_Rp6ovMaiV-lcVGKZr_-szpVIv9I4ZMnyaJqGylJerpJ8Q_qaLDhiJr9ZUIAEiAQNwy1AI; n_mh=2N9OtnbtoPiuVgHslaupdaqUyaoDhkeMz49463KXiYY; passport_auth_status=fbf97398f90eac8851aa897446e3bc4c%2C; passport_auth_status_ss=fbf97398f90eac8851aa897446e3bc4c%2C; sid_guard=5f6f17802ff0c312087b331cb6dfeda1%7C1772725527%7C5184000%7CMon%2C+04-May-2026+15%3A45%3A27+GMT; uid_tt=a6d727683b5083a0731ab0ad7ded9d76; uid_tt_ss=a6d727683b5083a0731ab0ad7ded9d76; sid_tt=5f6f17802ff0c312087b331cb6dfeda1; sessionid=5f6f17802ff0c312087b331cb6dfeda1; sessionid_ss=5f6f17802ff0c312087b331cb6dfeda1; session_tlb_tag=sttt%7C20%7CX28XgC_wwxIIezMctt_tof_________bEP5J6Ah4LgbNrQB_fmF-GuCtZN8v5mQShiDIKrRzaPw%3D; is_staff_user=false; sid_ucp_v1=1.0.0-KGU5NzMyZmY2OGQ1MjI1ZWM3MGY4MjQ3NDJmNTIwYzhhNGE5Y2M2OTAKIQiMupDOj83FBxCXyqbNBhjvMSAMMM25vrQGOAJA8QdIBBoCaGwiIDVmNmYxNzgwMmZmMGMzMTIwODdiMzMxY2I2ZGZlZGEx; ssid_ucp_v1=1.0.0-KGU5NzMyZmY2OGQ1MjI1ZWM3MGY4MjQ3NDJmNTIwYzhhNGE5Y2M2OTAKIQiMupDOj83FBxCXyqbNBhjvMSAMMM25vrQGOAJA8QdIBBoCaGwiIDVmNmYxNzgwMmZmMGMzMTIwODdiMzMxY2I2ZGZlZGEx; _bd_ticket_crypt_cookie=78238c5a9b84757c3b3e8b5b4f2dd371; __security_mc_1_s_sdk_sign_data_key_web_protect=d1877a7f-4728-bdd2; __security_mc_1_s_sdk_cert_key=0404bc32-46c7-996e; __security_mc_1_s_sdk_crypt_sdk=d9d87d79-4b39-b3e5; __security_server_data_status=1; login_time=1772725533705; publish_badge_show_info=%220%2C0%2C0%2C1772725534215%22; DiscoverFeedExposedAd=%7B%7D; SelfTabRedDotControl=%5B%7B%22id%22%3A%227286138184201668665%22%2C%22u%22%3A52%2C%22c%22%3A0%7D%5D; FOLLOW_NUMBER_YELLOW_POINT_INFO=%22MS4wLjABAAAAj-R848a9vf6UfSFrwJ4yK9yg12Dt436kFBsbCh2HShe9QNRAvzPtUtn5LZTr66pu%2F1772726400000%2F0%2F1772725537419%2F0%22; IsDouyinActive=true; stream_recommend_feed_params=%22%7B%5C%22cookie_enabled%5C%22%3Atrue%2C%5C%22screen_width%5C%22%3A1763%2C%5C%22screen_height%5C%22%3A991%2C%5C%22browser_online%5C%22%3Atrue%2C%5C%22cpu_core_num%5C%22%3A16%2C%5C%22device_memory%5C%22%3A8%2C%5C%22downlink%5C%22%3A10%2C%5C%22effective_type%5C%22%3A%5C%224g%5C%22%2C%5C%22round_trip_time%5C%22%3A100%7D%22; bd_ticket_guard_client_data=eyJiZC10aWNrZXQtZ3VhcmQtdmVyc2lvbiI6MiwiYmQtdGlja2V0LWd1YXJkLWl0ZXJhdGlvbi12ZXJzaW9uIjoxLCJiZC10aWNrZXQtZ3VhcmQtcmVlLXB1YmxpYy1rZXkiOiJCR2IvWng3WGUyQU53a01JSzZPcWc0d1psUDlXSTAzM1g5b1VPbW80TlRrTDFtcmg4cG1WcitMOXBzQjJ1UGhlb3pUWTg4YVVuaFZEM09ISVlxSDk2RjQ9IiwiYmQtdGlja2V0LWd1YXJkLXdlYi12ZXJzaW9uIjoyfQ%3D%3D; home_can_add_dy_2_desktop=%221%22; biz_trace_id=2454e882; odin_tt=c5689db59107e72da12576f42034b1690010e73948188e7632da7718ee28e1137163197a37b83589089609604906a2080def7d0a3ac35df6ca0a0f4e01a0201c; bd_ticket_guard_client_data_v2=eyJyZWVfcHVibGljX2tleSI6IkJHYi9aeDdYZTJBTndrTUlLNk9xZzR3WmxQOVdJMDMzWDlvVU9tbzROVGtMMW1yaDhwbVZyK0w5cHNCMnVQaGVvelRZODhhVW5oVkQzT0hJWXFIOTZGND0iLCJ0c19zaWduIjoidHMuMi5hYjNmM2EyNWFlMjBhODJmNmVjNmJmZWJmZTlkMjU2YWI5YWRmYzlhMmNhZWU2MzA5MmJlNGJiZjExNDk2MzI3YzRmYmU4N2QyMzE5Y2YwNTMxODYyNGNlZGExNDkxMWNhNDA2ZGVkYmViZWRkYjJlMzBmY2U4ZDRmYTAyNTc1ZCIsInJlcV9jb250ZW50Ijoic2VjX3RzIiwicmVxX3NpZ24iOiI5a3YwQUNiWksxVnpHOGZtMmFSbVlCMGdVUzlIaUlveVpicGFIemlqSE1VPSIsInNlY190cyI6IiNDV3lVdEZoelEwcnQwM2dKSktWMERLYmRhTXVOY3ROVHpCbEF2R055SjRaNnpPZEVnOGtkK0VoYmNCS2EifQ%3D%3D; playRecommendGuideTagCount=1; totalRecommendGuideTagCount=1; download_guide=%223%2F20260305%2F0%22"                              # ← 粘贴你的Cookie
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
