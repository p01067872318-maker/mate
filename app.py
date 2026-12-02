# -*- coding: utf-8 -*-
"""mate — 대화와 캡처로 일정·학업을 관리하는 AI 비서

실행:  streamlit run app.py
"""
import base64
import calendar as pycal
import hashlib
import html
import io
import json
import random
import re
import time as _clock
import uuid
from datetime import date, datetime, timedelta, timezone

import requests
import streamlit as st

LOGO_B64 = "iVBORw0KGgoAAAANSUhEUgAAALAAAACwCAMAAACYaRRsAAAAkFBMVEXT1/mcpOgaI3P09fwrNolXXp+7w/v5+v5RYNb09f45Rqedl7X+0nHWt5Kxsf95f/t6h/Gdp/h9grCjq/RicenWsXLuxoYAAP8ff/9revCCdHqIe4u8oXs9Q3RzaG22wfy+wvphcvn4+P0iK3oAAABYavZecPnq6/z///7T1/t2hfmLmPuut/z8y3UbJHWZpPuARhpiAAAAMHRSTlP0+f8n////Wvme/////wQJyZf/YV3//wEDmf//////dJ3+/v8A/v7+A/7+/v7///4wEfvPAAANiklEQVR42tWdaZujKhOGi8TYSafXWc95d0yAoHT8///uZVMxUZZopm0+zDnXjMHbx6IoCgQ4jpbTSf25/v79/e2txHcv5dvb+/fv6+7OwwVGaeWP1g87KBjPRV2V5V2ZZfVVLYCzAnYPa3v7BGB9+XpXFFxUmBK30MtCaP9fr68YKaR3rfk5rgQUxW49LvMgsBYXCl5hXUlT6P3tQlHjihegZY4Elo8mcRnCLqzEVeX6FvQe1BgxhTwkMgzJ+wC86tOmok18DGkgFcDDkMgwIO+OSVz8yUUis92AyHAtbyE+H9cgi+JaZLjgXe+gJBQvo5CSK5HHgSUv5FJeuhhiksMFMfR5i5pof4CXUkhV9Imhz1sSTJfEq8yC9YjB5WWGFy+qEMxdYnB5MRnrHuYrdCIxXNsDxQsTuUcMbXAGy7Pfzo7h9HLqAx93tXFnSwSWvmJ3fHGBT8cHsVh9lYikfrBGAcYg1pws0HhdYrH+feqAjztlwHjBhZTWKGD5BtGYsTEKMB7i/v53ekGn15MBPj5URA8p8LKNQksMSmC0dHFNy0NqLA2twIsvRmI4/nVC+EsorKz49xFkEFHd16XR+SSWIQW8Sh98X309/X3qjd+Pf0kbRn/Agq9tjt7ASytlw+s/0OSMyG5speKAm2wC7m4Rw2NE20+l3ZqW77LRofuFlC4oIWS73T5utrRLfKWrjE5wmt0i+noqzs3jY5Zlh8P5fDgcMmKN44ZYQPYd8FCSGV0PvQDVnAa0LZkUmdxmFLLvgO8lmVVb/eqNoj1MtzwSTG6yCFr+F95ntGDJ8di+el/JtliLnH6Ld0DzdVryTWch1CuRU1sdvM2jsGn020N00SKnA79BOR+vAs7ika3IiUYMc7U504Y28byHsxI5US5Swpy9RppRGJETFcYpwHqKJ9DqEtrdbSKnANccgt2itIvHc6LIdwImopAFhYkTzUKJnAhM46xH8RY8RpAks5Ai6656boVpqYGLCK+SahbnFJEhegBKuAaGCDHkJZtDmru4B3AVLbHUeHs+pFoy8XT/tAcciwwaOI8CfkzjXZ3/vb80ZDqqsA/YqYTURmIccsbq2sMhlfg/H6jfjdDBMQE0YcAIbuniMQ0sSHigsTmnEh/OP5/2JCyxF5hUrGCo7d4I0sBs3LE06zxwdkgH3jw9/XMbjGp9iVZiPBnvmoOxicHOw4CWFRJ5DihdYGkVPz9+DnfVLp/PhhujLRqRTWc34Nn0OhIBzF5f7Fc3AEub+LU5Z9fxEI1WuGoArMhW4ksjJqSsO1hVNqt04tX5X09P/8gOWdgPjzsJ3iLUWmStOb+glUFRcVHQKs4mMjOq1voeNPBZA9MQMB2Lb0XLAGpeV4ouauzkBaS4ghXXBW3OMRpvbX5Fpy4en2Wry6QVe6Ibiv2zG2odS8PAdBdnQ2La4EIxUmCTycFzgLpvW88fH3sSSrt5FdaeuEXqAjXzhD5c/YRoc/CbRkZtrGT+a4AD00MQWm9AO5FL0suYYFGECt97mbN+z9YB4wnAnchOh0F7xuJnRtJljEA/9oDJ88cTopMV7kSuGw9J5cgN50V0kczZeYD5vHFdLLU2THEQOCbArWt3tQopWZFUGOw3q0vo89ZRmJa/Pj4UcVjhmDGH7nfbZGPbBaZBo71SWlHbfmV74SNkeULEP8UJCVNe1LwtSkRxa2GANkrqlXR5qhfuFEFPGvjjGftTx5CyKkk7IEKgmFYk9bfNJtsgZ/BCjcCyIDIfsHEPvJilsKYvMhbc8Kqg2JfXjB7mN4HpXLzWU1pisn9qiJ9tq6PTMz+6ZijmLE2sTVqL+PgovWspE4FJXsxbTH9PcMf7hGYEvs2feYsehLc+whoxnScZ2Azq5i1qeWoP+JnMlb2kmN0BWC9IxDIWtrwfaDbg2Q24aIMqgvfPqmv+9bxHdJ6ejjpDvJmLMCMD9fmJWq7vT3EnKEzhTsA20G6inmA8HIl8Bw/h+DZKIz9wie6a79TiTLlYhhYML+lkgTlCU54HzECj0ZbOobBX4L0MGA9omsSRHLGLGL0uAq1U4ubgC4sA5SErxtHAMVNl3qBHz2isVvtxV7uRr2Dje0co9uuRyAw8wT71znZMOXqFyrVJYn9IEWcTkTbsbXIoBGyeaOW1GdP4aTRwKDfBAybcAbPrS7/ZC5A/BoqSLiovQb0W0QCbV46yTmluCe0EgsfIddI5GtirrzZxfxhh3/gKGXM9rKAxFdvQGmAUCIHoVLfW9uyBQNhtUxLu/K3568w+hDVybzCCSHiRjgYOpFpMotIf9/BsdV498na24Lxn2pU1jCYhf86KMDCOAfauFtIqh4bKDH1r3gGo1V+rbOOqbm3G/5ogblk76C+BA+aj25z+HruqUR6A103wfFZLwc4ZbyZp5CsY8Hq2TgFcGXG0wtf6Xjg6UkLdzsHJv69yb6elZguUYaxWrSXB/tuVvnlVdt9w4zq3I/6Ar2gaXUjj3uIZ9eGx7+WanF/m64uZ6H82TZ07xABHdc+dxGq6IPfaNELgewsSl17WGYPrTN1S//SxnuWshUB1iY0WU4Z45rtpQrZq5lRtVYAj9XUVpp5paUIcs2VQaXOzM7s3juFk71l1L4HlFY51axEGQaoLz8BqMkFj5XGv50h43OfqEQG8M/N1kcW7bVyqUz14wDlCjMgQlnd4PkNnSm/JvXKi8ibDdUYszwkmUkYtVRHfYhQVGeONWlAUTqQwb8ImeazMumUMIzHbNIV9YY9KXyWn21Tc63nM4CqzALDXdcnWk56AFQFDChlFYMThneFSwOIW4DqUGZygMA8kmMpa8Gg7ZlyoCVWvwnzimI75BzVmilRSB6FBVKUNcai/1ojw8jaFu7XEGhp5LuV16YZjPokhFEtQ4iP22GhNLmO54dU0MpIsL5d2e4hDKyUNME3yEkwZ40BrVmH4lRfUof9Avcr02Q1DuwDwgMRQajbaBLMXzHWPglWUUHcZD21+Yv4UqQLbIVJ4TWtH0FkibkJZ4o4cXAgdp1N3UKGD6jbIuYrZ8oiumQRjS9Yb2DS3ohU0c/OoeevUjgBtUzMfkjVLmrAchZh/UQE1HXglrCYET3Fr1AwM5ACRMwZqZ7C2vlKvrmPM3A1U/O1Kr+WlpFsv1g5cmf4NR6UdKOpFkBwY4/YxAsweYFkfquwIjnRfccjwGHRf0ShjoEH5gvZB68LZgKf1H4z1ehHOS9KuhaNWHVKV3s9FRvPD+sF1UN0bO0m5WbPcwb0702+aNIsGSVU18srHBudluA+pl6H2v29UL6f3KiOB5Q+ZqZfVjbYmfQBFwcYWbBTdl03tfkzGokd/wlH36vS2ZeZSLhJjiTZsVEmyvDbb76HaO3TXjyfalZm0XY3HmHdZimy0pWkWysytTqNx5rANq96eFT07BcaKUal6kpHuC2ZS8oifDFTPRkP5sUbHnfswdvk/3vuj1sWptpcwJOlbuQd4eKBx40QhU97f2mReFDdPN3pMIjlwDyLDUB95yxR/gsJTZsKZluf2l6SrqBOB0SRgbtaLTQGuEoGnzd1zMhG4YCVN7JonraebbBLjQ7uxBR4TbzdZ4dH8xCiw+ExgNvrB06hJSDcx4XbTgWsf8Nxr6lrgCQUlA09yE5OBGfYAj1g3/0xgPjrNOQo8yU1MtGHmSWKOA4vpwLM7CS9w/XkmMd4x+4DLoYDVLZPcWqCisSyxtOHxf2JjsfXVgCHFhtmU6F2NEMdzWc0NWTcuh1wIJIsQIpdjfTb2NMPAbUWgKxJtRdCviI1HEqQa34BBuwlbA89VdheT/gbrOu9kkzksYBJNxgVEjcrLndqx+vg1503uwuMkJDAKrB9n7VbwdHi6XN5McL/CmlZVpBNxAxWZ+lVFLJDCRL5tc3KpbBXet0Pfy2QAGuPoAet/AD2pTkJrHHRKi+Xj1yD4n+ezaoxJ5H7aJsfSJrA6YKYzDzUmkRuJ61c2ftNyp/eqmmXDOZUb09MGzALbrpKjkqRtI+7JVpcP8DDjjoHqjUKrMJilCnTGTdpJ9QCnetYtDk2mshmEOhnNeWpX+63BzPvDSUShpoJILvDsO+BLXL0x7ryFNln6uXfKU/smw3GN7rDt5X029SNifYTfJyBfZWdRCqcjvBx3aOGbJbsW8aK2QhVfBViorVCPryfAX2J3XFrC6dVs5yu+xna+wmzna3ak/gK80gnrDZO/isRG4HbT78UTq+MBTqd2W3VYPjC026q3JxksmrfeHU/u0QD2LI7ltrhifTr1Dl/gi+6gCe8dvqCNYsn9Hcl3x9PVASI1Wa4BQ3v+m3tEy1L3r+8dNeQegqM/dFyeXfSPRuodM2Q+zVwY9MVRThcHOVULO3hKp31HDnIyxOrktCWZMhHjR2WZw8j4jXtF36m/4L7DyMxxb0VFFiIxlebrP+7NHqi3kNhNfY4ROlDPHllYiC2553A9DlcUEUcWNodCFmhrd4L7FGSVPSriDoU0Ir9IZBGdIp2dlpQK9yXy2E0jskLmdTibPT+sXsyncKMPNnWPjgVR4T9E3Uw/sBuOjnUP52Uc9Crh8aTZ0Dm2zsXNubbtd3vtguX+YWLmdN4bD+d1jj9+/fHj7+2W3L/g7fbvHz9eQ8cf/x+RfL+yZZ8QIQAAAABJRU5ErkJggg=="
LOGO = "data:image/png;base64," + LOGO_B64
try:
    from PIL import Image as _PILImage
    LOGO_IMG = _PILImage.open(io.BytesIO(base64.b64decode(LOGO_B64)))
except Exception:
    LOGO_IMG = "🎓"

st.set_page_config(page_title="mate", page_icon=LOGO_IMG, layout="wide",
                   initial_sidebar_state="expanded")

# ─────────────────────────────────────────────────────────────
# 기본 상수
# ─────────────────────────────────────────────────────────────
TZ = timezone(timedelta(hours=9))
DAYS = ["월", "화", "수", "목", "금", "토", "일"]
ONLINE = "온라인"
CATS = ["과제", "시험", "팀플", "수업", "학사", "기타"]
CAT_COLOR = {"과제": "#F0567A", "시험": "#7C5CF0", "팀플": "#12A883",
             "수업": "#3D5AFE", "학사": "#8A93A8", "기타": "#E89A1C"}
STATUS = ["시작 전", "진행 중", "완료"]
STAGES = {3: ("3일 전", "과제 시작 알림", "이제 시작하면 여유 있게 끝낼 수 있어요."),
          2: ("2일 전", "진행 상황 확인", "어디까지 했는지 확인해 볼까요?"),
          1: ("1일 전", "최종 검토·제출 준비", "마지막으로 검토하고 제출 준비를 해요."),
          0: ("당일", "제출 여부 확인", "오늘이 마감이에요. 제출했나요?")}
LANGS = {"한국어": "ko", "English": "en", "日本語": "ja", "中文": "zh"}
SCHOOLS = ["세종대학교", "건국대학교", "한양대학교", "경희대학교", "서울시립대학교"]
BLOCK_COLORS = [("#E4E9FF", "#2A3FB8"), ("#FFE3EA", "#B4284C"), ("#DDF5EC", "#0B7257"),
                ("#FFF1C9", "#8A5A00"), ("#ECE5FF", "#5234B8"), ("#DFF1FB", "#125E86"),
                ("#FFE9DC", "#B4501C"), ("#E6F4D9", "#3F7A1F")]

SAMPLE_TIMETABLE = [
    {"강의명": "유통경로관리", "요일": "월", "시작": "10:30", "종료": "12:00", "강의실": "경영관 304"},
    {"강의명": "유통경로관리", "요일": "수", "시작": "10:30", "종료": "12:00", "강의실": "경영관 304"},
    {"강의명": "소비자행동론", "요일": "화", "시작": "13:30", "종료": "15:00", "강의실": "경영관 201"},
    {"강의명": "소비자행동론", "요일": "목", "시작": "13:30", "종료": "15:00", "강의실": "경영관 201"},
    {"강의명": "마케팅조사론", "요일": "월", "시작": "15:00", "종료": "16:30", "강의실": "경영관 412"},
    {"강의명": "마케팅조사론", "요일": "수", "시작": "15:00", "종료": "16:30", "강의실": "경영관 412"},
    {"강의명": "경영통계", "요일": "화", "시작": "09:00", "종료": "10:30", "강의실": "인문관 105"},
    {"강의명": "경영통계", "요일": "목", "시작": "09:00", "종료": "10:30", "강의실": "인문관 105"},
    {"강의명": "비즈니스영어", "요일": "금", "시작": "10:30", "종료": "12:00", "강의실": "어학관 203"},
]

# 전공 용어집: 과목 → [용어(ko/en/ja/zh), 해설(ko/en/ja/zh)]
GLOSSARY = {
    "유통경로관리": [
        {"t": {"ko": "유통경로", "en": "Distribution channel", "ja": "流通チャネル", "zh": "分销渠道"},
         "d": {"ko": "제품이 생산자에서 최종 소비자에게 전달되기까지 거치는 조직들의 연결망.",
               "en": "The network of organizations a product passes through from producer to final consumer.",
               "ja": "製品が生産者から最終消費者に届くまでに経由する組織のつながり。",
               "zh": "产品从生产者到最终消费者所经过的一系列组织。"}},
        {"t": {"ko": "경로 갈등", "en": "Channel conflict", "ja": "チャネル・コンフリクト", "zh": "渠道冲突"},
         "d": {"ko": "경로 구성원끼리 목표나 역할이 어긋나 생기는 마찰. 예: 본사 온라인몰과 대리점의 가격 충돌.",
               "en": "Friction between channel members whose goals or roles clash, e.g. a brand's online store undercutting its dealers.",
               "ja": "チャネル構成員の間で目標や役割が食い違って生じる摩擦。例：本社ECと代理店の価格衝突。",
               "zh": "渠道成员之间因目标或角色不一致而产生的摩擦，例如总部网店与经销商的价格冲突。"}},
        {"t": {"ko": "수직적 마케팅 시스템", "en": "Vertical marketing system (VMS)", "ja": "垂直的マーケティング・システム", "zh": "垂直营销系统"},
         "d": {"ko": "생산자·도매상·소매상이 하나의 체계처럼 통합되어 움직이는 경로 구조.",
               "en": "A channel structure in which producer, wholesaler and retailer act as one unified system.",
               "ja": "生産者・卸売業者・小売業者が一つの体系として統合されて動くチャネル構造。",
               "zh": "生产商、批发商和零售商作为一个统一体系运作的渠道结构。"}},
        {"t": {"ko": "옴니채널", "en": "Omnichannel", "ja": "オムニチャネル", "zh": "全渠道"},
         "d": {"ko": "온·오프라인 채널을 하나로 연결해 고객이 어디서든 같은 경험을 하게 하는 전략.",
               "en": "A strategy that connects online and offline channels so customers get one consistent experience.",
               "ja": "オンラインとオフラインのチャネルをつなぎ、どこでも同じ体験を提供する戦略。",
               "zh": "把线上线下渠道连成一体，让顾客在任何地方都获得一致体验的策略。"}},
    ],
    "소비자행동론": [
        {"t": {"ko": "관여도", "en": "Involvement", "ja": "関与", "zh": "涉入度"},
         "d": {"ko": "소비자가 제품이나 구매 결정에 대해 느끼는 개인적 중요성과 관심의 정도.",
               "en": "How personally important and interesting a product or purchase decision feels to a consumer.",
               "ja": "消費者が製品や購買決定に対して感じる個人的な重要性や関心の度合い。",
               "zh": "消费者对产品或购买决策所感受到的个人重要性和关心程度。"}},
        {"t": {"ko": "인지 부조화", "en": "Cognitive dissonance", "ja": "認知的不協和", "zh": "认知失调"},
         "d": {"ko": "구매 후 자신의 선택이 옳았는지 불안해하는 심리적 불편함.",
               "en": "The psychological discomfort of doubting whether a purchase was the right choice.",
               "ja": "購入後に自分の選択が正しかったか不安になる心理的な不快感。",
               "zh": "购买后怀疑自己的选择是否正确而产生的心理不适。"}},
        {"t": {"ko": "준거집단", "en": "Reference group", "ja": "準拠集団", "zh": "参照群体"},
         "d": {"ko": "개인의 태도와 구매 행동에 기준이 되는 집단.",
               "en": "A group that serves as a standard for a person's attitudes and buying behavior.",
               "ja": "個人の態度や購買行動の基準となる集団。",
               "zh": "作为个人态度和购买行为参照标准的群体。"}},
        {"t": {"ko": "고려상표군", "en": "Consideration set", "ja": "考慮集合", "zh": "考虑集"},
         "d": {"ko": "구매를 결정할 때 실제로 비교 대상에 올리는 브랜드 묶음.",
               "en": "The set of brands a consumer actually compares when deciding what to buy.",
               "ja": "購入を決めるときに実際に比較対象とするブランドの集まり。",
               "zh": "消费者做购买决定时真正拿来比较的品牌集合。"}},
    ],
    "마케팅조사론": [
        {"t": {"ko": "표본추출", "en": "Sampling", "ja": "標本抽出", "zh": "抽样"},
         "d": {"ko": "모집단 전체 대신 일부를 뽑아 조사하는 절차.",
               "en": "Selecting a part of the population to study instead of the whole.",
               "ja": "母集団全体の代わりに一部を選んで調査する手続き。",
               "zh": "从总体中抽取一部分进行调查的程序。"}},
        {"t": {"ko": "타당도", "en": "Validity", "ja": "妥当性", "zh": "效度"},
         "d": {"ko": "측정 도구가 측정하려는 개념을 실제로 측정하는 정도.",
               "en": "The extent to which a measure actually captures the concept it is meant to measure.",
               "ja": "測定用具が測ろうとする概念を実際に測定している程度。",
               "zh": "测量工具真正测到所要测量概念的程度。"}},
        {"t": {"ko": "신뢰도", "en": "Reliability", "ja": "信頼性", "zh": "信度"},
         "d": {"ko": "같은 대상을 반복 측정했을 때 결과가 일관되게 나오는 정도.",
               "en": "How consistent the results are when the same thing is measured repeatedly.",
               "ja": "同じ対象を繰り返し測定したときに結果が一貫している程度。",
               "zh": "对同一对象重复测量时结果保持一致的程度。"}},
        {"t": {"ko": "리커트 척도", "en": "Likert scale", "ja": "リッカート尺度", "zh": "李克特量表"},
         "d": {"ko": "동의하는 정도를 5점·7점 같은 단계로 답하게 하는 척도.",
               "en": "A scale that asks respondents to rate agreement in steps, such as 5 or 7 points.",
               "ja": "同意の度合いを5段階・7段階などで答えてもらう尺度。",
               "zh": "让受访者用5级或7级等来表示同意程度的量表。"}},
    ],
    "경영통계": [
        {"t": {"ko": "귀무가설", "en": "Null hypothesis", "ja": "帰無仮説", "zh": "原假设"},
         "d": {"ko": "차이나 효과가 없다고 가정하는 가설. 검정을 통해 기각 여부를 판단한다.",
               "en": "The hypothesis that there is no difference or effect; a test decides whether to reject it.",
               "ja": "差や効果がないと仮定する仮説。検定によって棄却するかどうかを判断する。",
               "zh": "假定没有差异或效果的假设，通过检验判断是否拒绝。"}},
        {"t": {"ko": "유의확률", "en": "p-value", "ja": "p値", "zh": "p值"},
         "d": {"ko": "귀무가설이 참일 때, 관측된 결과만큼 또는 그보다 극단적인 값이 나올 확률.",
               "en": "The probability of a result at least as extreme as the one observed, if the null hypothesis is true.",
               "ja": "帰無仮説が正しいとき、観測結果と同じかそれ以上に極端な値が出る確率。",
               "zh": "在原假设为真时，得到与观测结果同样或更极端结果的概率。"}},
        {"t": {"ko": "표준편차", "en": "Standard deviation", "ja": "標準偏差", "zh": "标准差"},
         "d": {"ko": "데이터가 평균에서 얼마나 흩어져 있는지를 나타내는 값.",
               "en": "A measure of how spread out the data are around the mean.",
               "ja": "データが平均からどれだけ散らばっているかを示す値。",
               "zh": "表示数据相对于平均值离散程度的数值。"}},
        {"t": {"ko": "회귀분석", "en": "Regression analysis", "ja": "回帰分析", "zh": "回归分析"},
         "d": {"ko": "한 변수가 다른 변수에 미치는 영향을 식으로 추정하는 분석 방법.",
               "en": "A method that estimates, as an equation, how one variable affects another.",
               "ja": "ある変数が別の変数に与える影響を式として推定する分析手法。",
               "zh": "用方程估计一个变量对另一个变量影响的分析方法。"}},
    ],
}

IDEAS = {
    "유통경로관리": ["본사 온라인몰과 대리점 사이의 가격 갈등 사례와 해결 방식 비교",
                 "편의점 퀵커머스가 기존 유통경로에 준 변화",
                 "D2C 브랜드가 오프라인 매장을 여는 이유",
                 "프랜차이즈 본부와 가맹점의 힘의 균형 분석"],
    "소비자행동론": ["내가 최근에 한 고관여 구매의 의사결정 과정 기록",
                 "숏폼 리뷰가 고려상표군에 미치는 영향",
                 "구매 후 인지 부조화를 줄이려는 브랜드의 장치들",
                 "대학생 준거집단과 패션 소비"],
    "마케팅조사론": ["학식 만족도 설문 설계: 척도와 문항 순서",
                 "편의표본과 확률표본의 결과 차이 실험",
                 "설문 문항의 타당도·신뢰도 점검 방법",
                 "에브리타임 게시글을 활용한 탐색 조사"],
    "경영통계": ["카페 대기시간 데이터로 가설검정 해 보기",
              "공부 시간과 성적의 회귀분석",
              "표본 크기가 p값에 주는 영향 시뮬레이션",
              "평균과 중앙값이 다르게 말하는 사례 찾기"],
}
GENERIC_IDEAS = ["수업에서 다룬 개념 하나를 골라 실제 사례에 적용하기",
                 "서로 반대되는 두 사례를 비교해 기준 세우기",
                 "내 경험에서 출발해 이론으로 설명하기",
                 "최근 1년 안의 기사에서 주제 찾기"]

PLAN_STEPS = {
    "과제": ["요구사항과 평가 기준 확인하기", "자료 조사하고 참고문헌 모으기", "개요 짜기",
           "초안 쓰기", "검토하기: 맞춤법, 분량, 출처", "제출하고 제출 완료 화면 저장하기"],
    "시험": ["시험 범위와 유형 확인하기", "강의자료 1회독하며 용어 정리하기", "요약 노트 만들기",
           "예상 문제 풀기", "틀린 부분 다시 보기", "전날 가볍게 훑고 일찍 자기"],
}

# ─────────────────────────────────────────────────────────────
# 스타일
# ─────────────────────────────────────────────────────────────
CSS = """
<style>
@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css');
:root{--ink:#1F2440;--sub:#5C6382;--mute:#9AA0B8;--line:#E9EBF5;--paper:#FFFFFF;--side:#F7F8FD;--card:#FFFFFF;
--blue:#5B6CF0;--blue-deep:#4353D6;--blue-soft:#EEF0FE;--mark:#DCE0FD;--sun:#F5B83D;--hot:#F0567A;}
html,body,.stApp,.stMarkdown,p,h1,h2,h3,h4,h5,label,button,input,textarea,select,li,td,th{
font-family:'Pretendard Variable',Pretendard,-apple-system,BlinkMacSystemFont,'Apple SD Gothic Neo','Malgun Gothic',sans-serif;}
.stApp{background:var(--paper);color:var(--ink);}
[data-testid="stHeader"]{background:transparent;}
[data-testid="stMain"] .block-container{max-width:1180px;padding:2.4rem 2.6rem 5rem;}
[data-testid="stSidebar"]{background:var(--side);border-right:1px solid var(--line);}
[data-testid="stSidebar"] .stButton>button{justify-content:flex-start;border:0;border-radius:14px;padding:.6rem .85rem;font-weight:600;color:var(--sub);background:transparent;box-shadow:none;}
[data-testid="stSidebar"] .stButton>button>div{justify-content:flex-start;width:100%;}
[data-testid="stSidebar"] .stButton>button:hover{background:#fff;color:var(--ink);}
[data-testid="stSidebar"] .stButton>button[kind="primary"]{background:var(--blue-soft);color:var(--blue-deep);font-weight:750;}
[data-testid="stSidebar"] .stButton>button[kind="primary"]:hover{background:var(--blue-soft);color:var(--blue-deep);}
.stButton>button,.stDownloadButton>button,[data-testid="stFormSubmitButton"]>button{border-radius:14px;font-weight:650;border-color:var(--line);}
[data-testid="stMain"] .stButton>button:hover,.stDownloadButton>button:hover{border-color:var(--blue);color:var(--blue-deep);}
.stButton>button:focus-visible{outline:2px solid var(--blue);outline-offset:2px;}
[data-testid="stMain"] .stButton>button[kind="primary"],[data-testid="stFormSubmitButton"]>button[kind="primary"]{background:var(--blue);border-color:var(--blue);color:#fff;}
[data-testid="stMain"] .stButton>button[kind="primary"]:hover,[data-testid="stFormSubmitButton"]>button[kind="primary"]:hover{background:var(--blue-deep);border-color:var(--blue-deep);color:#fff;}
[data-testid="stVerticalBlockBorderWrapper"]{border-radius:20px;}
div[data-testid="stChatMessage"]{background:transparent;padding:.4rem 0;gap:.75rem;}
div[data-testid="stChatInput"]>div{border-radius:22px;border:1.5px solid var(--line);box-shadow:0 10px 30px rgba(67,83,214,.10);}
div[data-testid="stChatInput"]>div:focus-within{border-color:var(--blue);}

.cm-brand{display:flex;align-items:center;gap:11px;padding:4px 4px 18px;}
.cm-brand img{width:42px;height:42px;border-radius:12px;display:block;}
.cm-brand b{font-size:21px;font-weight:800;letter-spacing:-.04em;color:var(--ink);display:block;line-height:1.15;}
.cm-brand span{font-size:11.5px;color:var(--mute);}
.cm-me{margin-top:14px;padding:13px 14px;border-radius:16px;background:#fff;border:1px solid var(--line);font-size:12.5px;color:var(--sub);line-height:1.65;}
.cm-me b{color:var(--ink);font-size:14px;}
.cm-hero{display:flex;align-items:center;gap:18px;margin:0 0 20px;}
.cm-hero img{width:92px;height:92px;border-radius:24px;box-shadow:0 14px 30px rgba(67,83,214,.28);}
.cm-hero b{font-size:40px;font-weight:800;letter-spacing:-.05em;color:var(--ink);line-height:1;}

.cm-h1{font-size:32px;font-weight:800;letter-spacing:-.045em;line-height:1.28;color:var(--ink);margin:0 0 8px;}
.cm-h1 mark,.cm-mark{background:linear-gradient(transparent 60%,var(--mark) 60%,var(--mark) 94%,transparent 94%);color:inherit;padding:0 2px;}
.cm-lead{font-size:15px;color:var(--sub);line-height:1.7;margin:0 0 24px;max-width:62ch;}
.cm-h2{font-size:16.5px;font-weight:750;letter-spacing:-.02em;color:var(--ink);margin:6px 0 10px;}
.cm-note{font-size:12.5px;color:var(--mute);line-height:1.6;}
.cm-demo{display:inline-block;font-size:11.5px;font-weight:650;color:var(--blue-deep);background:var(--blue-soft);border-radius:999px;padding:2px 9px;}

.cm-chip{display:inline-flex;align-items:center;gap:5px;font-size:11.5px;font-weight:700;border-radius:999px;padding:2px 10px;line-height:1.6;}
.cm-dday{font-size:11.5px;font-weight:800;border-radius:999px;padding:2px 9px;background:var(--blue-soft);color:var(--blue-deep);}
.cm-dday.hot{background:var(--hot);color:#fff;}
.cm-dday.done{background:#EEF0F6;color:#8087A0;}

.cm-row{display:flex;gap:12px;align-items:flex-start;padding:11px 0;border-bottom:1px solid var(--line);}
.cm-row:last-child{border-bottom:0;}
.cm-row .t{width:46px;flex:none;font-size:12.5px;font-weight:700;color:var(--sub);padding-top:1px;font-variant-numeric:tabular-nums;}
.cm-row .bar{width:4px;align-self:stretch;border-radius:4px;flex:none;}
.cm-row .b{font-size:14px;font-weight:650;color:var(--ink);line-height:1.4;}
.cm-row .s{font-size:12px;color:var(--mute);margin-top:2px;}
.cm-empty{font-size:13px;color:var(--mute);padding:14px 0;}
.cm-cheer{display:flex;align-items:center;gap:14px;padding:18px 20px;border-radius:20px;background:var(--blue-soft);margin:4px 0 12px;}
.cm-cheer img{width:52px;height:52px;border-radius:15px;flex:none;}
.cm-cheer b{display:block;font-size:15px;font-weight:750;color:var(--ink);}
.cm-cheer span{font-size:13px;color:var(--sub);}

.cm-alert{border-radius:18px;padding:14px 16px;background:var(--blue-soft);margin-bottom:8px;}
.cm-alert .k{font-size:11.5px;font-weight:800;color:var(--blue-deep);}
.cm-alert .b{font-size:14.5px;font-weight:750;color:var(--ink);margin:3px 0;}
.cm-alert .s{font-size:12.5px;color:var(--sub);}

.cm-cand{border-radius:20px;background:#fff;border:1.5px solid var(--blue);padding:15px 18px;margin:6px 0 4px;box-shadow:0 8px 22px rgba(67,83,214,.10);}
.cm-cand .b{font-size:16px;font-weight:800;letter-spacing:-.02em;margin:7px 0 9px;}
.cm-cand dl{display:grid;grid-template-columns:64px 1fr;gap:4px 10px;margin:0;font-size:13px;}
.cm-cand dt{color:var(--mute);font-weight:600;}
.cm-cand dd{margin:0;color:var(--ink);font-weight:600;}
.cm-ok{font-size:13px;font-weight:700;color:#0B8A63;}

.cm-shot{border-radius:16px;background:#fff;border:1px solid var(--line);padding:14px 16px;max-width:420px;font-size:13px;line-height:1.7;color:var(--ink);box-shadow:0 8px 22px rgba(31,36,64,.07);}
.cm-shot .bar{font-size:11px;color:var(--mute);border-bottom:1px solid var(--line);padding-bottom:6px;margin-bottom:8px;display:flex;justify-content:space-between;}
.cm-shot b{font-size:14px;}

.cm-cal{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));border:1px solid var(--line);border-radius:20px;overflow:hidden;background:#fff;}
.cm-cal .hd{font-size:12px;font-weight:700;color:var(--mute);padding:11px 10px 9px;border-bottom:1px solid var(--line);}
.cm-cal .c{min-height:104px;padding:8px 8px 10px;border-right:1px solid var(--line);border-bottom:1px solid var(--line);overflow:hidden;}
.cm-cal .c:nth-child(7n){border-right:0;}
.cm-cal .c.out{background:#FBFBFE;}
.cm-cal .c.out .n{color:#C9CDDD;}
.cm-cal .n{font-size:13px;font-weight:700;color:var(--sub);display:inline-flex;width:25px;height:25px;align-items:center;justify-content:center;border-radius:50%;margin-bottom:4px;}
.cm-cal .c.today .n{background:var(--blue);color:#fff;}
.cm-cal .e{display:block;font-size:11.5px;font-weight:650;border-radius:7px;padding:2px 7px;margin-top:3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.cm-cal .more{font-size:11px;color:var(--mute);margin-top:3px;padding-left:4px;}

.cm-tt{display:grid;grid-template-columns:44px repeat(5,minmax(0,1fr));background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden;}
.cm-tt .hd{font-size:12.5px;font-weight:700;color:var(--sub);text-align:center;padding:11px 0;border-bottom:1px solid var(--line);}
.cm-tt .hd.on{color:var(--blue-deep);background:var(--blue-soft);}
.cm-tt .hours div{height:60px;font-size:11px;color:var(--mute);text-align:right;padding:4px 8px 0 0;font-variant-numeric:tabular-nums;}
.cm-tt .col{position:relative;border-left:1px solid var(--line);background-image:linear-gradient(var(--line) 1px,transparent 1px);background-size:100% 60px;}
.cm-tt .blk{position:absolute;left:4px;right:4px;border-radius:12px;padding:8px 10px;overflow:hidden;}
.cm-tt .blk b{display:block;font-size:12.5px;font-weight:750;line-height:1.3;}
.cm-tt .blk span{font-size:11px;opacity:.85;}

.cm-task{background:#fff;border:1px solid var(--line);border-radius:18px;padding:14px 15px 13px;margin-bottom:4px;}
.cm-task .top{display:flex;justify-content:space-between;align-items:center;margin-bottom:7px;}
.cm-task .b{font-size:14.5px;font-weight:750;letter-spacing:-.01em;line-height:1.4;}
.cm-task .s{font-size:12px;color:var(--mute);margin-top:3px;}
.cm-track{display:flex;gap:4px;margin-top:11px;}
.cm-track i{flex:1;height:6px;border-radius:6px;background:#ECEEF6;}
.cm-track i.on{background:var(--blue);opacity:.45;}
.cm-track i.now{background:var(--hot);}
.cm-colhd{font-size:13px;font-weight:750;color:var(--sub);margin:0 0 10px;display:flex;gap:6px;align-items:center;}
.cm-colhd em{font-style:normal;font-size:12px;color:var(--mute);font-weight:600;}

.cm-term{background:#fff;border:1px solid var(--line);border-radius:18px;padding:14px 17px;margin-bottom:8px;}
.cm-term .b{font-size:15px;font-weight:800;}
.cm-term .o{font-size:13px;color:var(--blue);font-weight:650;margin-left:8px;}
.cm-term p{font-size:13.5px;color:var(--sub);line-height:1.65;margin:5px 0 0;}
.cm-steps{counter-reset:s;display:flex;gap:6px;margin:0 0 22px;padding:0;list-style:none;}
.cm-steps li{counter-increment:s;flex:1;font-size:13px;font-weight:650;color:var(--mute);border-top:4px solid #E6E9F4;border-radius:2px;padding-top:8px;}
.cm-steps li:before{content:counter(s) ". ";}
.cm-steps li.on{color:var(--ink);border-color:var(--blue);}
.cm-steps li.done{color:var(--sub);border-color:var(--mark);}
@media (max-width:760px){[data-testid="stMain"] .block-container{padding:1.2rem 1rem 5rem;}.cm-h1{font-size:25px;}.cm-hero img{width:68px;height:68px;border-radius:18px;}.cm-hero b{font-size:30px;}.cm-cal .c{min-height:72px;padding:5px;}.cm-cal .e{font-size:10px;padding:1px 4px;}}
[data-testid="stMain"] .block-container{padding-bottom:9rem;}
.stButton>button p,.stDownloadButton>button p{white-space:normal;line-height:1.3;}
.cm-chip{background:#F1F2F8;color:var(--sub);white-space:nowrap;}
.cm-legend{display:flex;gap:6px;flex-wrap:wrap;margin-top:14px;align-items:center;}
.cm-legend .sep{width:1px;height:16px;background:var(--line);margin:0 4px;}
.cm-cal{display:block;}
.cm-calhd{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));border-bottom:1px solid var(--line);}
.cm-calhd div{font-size:12px;font-weight:700;color:var(--mute);padding:11px 10px 9px;}
.cm-wk{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));grid-auto-rows:min-content;align-content:start;min-height:112px;padding-bottom:8px;border-bottom:1px solid var(--line);background-image:linear-gradient(to right,var(--line) 1px,transparent 1px);background-size:calc(100% / 7) 100%;}
.cm-wk:last-child{border-bottom:0;}
.cm-wk .dn{padding:7px 8px 3px;}
.cm-wk .dn span{font-size:13px;font-weight:700;color:var(--sub);display:inline-flex;width:25px;height:25px;align-items:center;justify-content:center;border-radius:50%;}
.cm-wk .dn.out span{color:#C9CDDD;}
.cm-wk .dn.sel span{box-shadow:0 0 0 2px var(--blue);color:var(--blue-deep);}
.cm-wk .dn.today span{background:var(--blue);color:#fff;}
.cm-wk .span{margin:2px 5px;border-radius:7px;font-size:11.5px;font-weight:700;padding:3px 9px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.cm-wk .stack{padding:0 5px;min-width:0;}
.cm-wk .stack.out{opacity:.5;}
.cm-wk .e{display:block;white-space:normal;overflow:visible;font-size:11.5px;font-weight:650;line-height:1.35;border-radius:7px;padding:3px 7px;margin-top:3px;}
.cm-wk .e>span{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;word-break:break-all;}
.cm-wk .more{font-size:11px;color:var(--mute);margin-top:3px;padding-left:4px;}
.cm-week{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:8px;}
.cm-week .col{background:#fff;border:1px solid var(--line);border-radius:16px;padding:10px 8px 12px;min-height:300px;}
.cm-week .col.sel{border-color:var(--blue);}
.cm-week .hd{font-size:12px;font-weight:700;color:var(--mute);margin-bottom:8px;padding-left:2px;}
.cm-week .hd b{font-size:16px;color:var(--ink);margin-left:3px;}
.cm-week .col.today .hd b{background:var(--blue);color:#fff;border-radius:50%;display:inline-flex;width:27px;height:27px;align-items:center;justify-content:center;}
.cm-week .w{border-radius:10px;padding:7px 8px;margin-bottom:6px;}
.cm-week .w small{display:block;font-size:10.5px;font-weight:700;opacity:.8;}
.cm-week .w b{display:block;font-size:12.5px;font-weight:750;line-height:1.35;word-break:break-all;}
.cm-week .w span{display:block;font-size:11px;opacity:.85;margin-top:2px;}
.cm-week .none{font-size:11.5px;color:#C9CDDD;padding:4px 2px;}
.cm-detail{background:#fff;border:1.5px solid var(--blue);border-radius:18px;padding:14px 15px;margin:4px 0 8px;}
.cm-detail .top{display:flex;gap:6px;align-items:center;margin-bottom:7px;}
.cm-detail .top .cm-dday{margin-left:auto;}
.cm-detail .b{font-size:15px;font-weight:800;letter-spacing:-.02em;line-height:1.4;}
.cm-detail .s{font-size:12px;color:var(--mute);margin-top:3px;}
.cm-detail .now{margin-top:10px;font-size:13px;font-weight:650;color:var(--blue-deep);background:var(--blue-soft);border-radius:10px;padding:8px 10px;}
.cm-task .top span{display:inline-flex;gap:5px;flex-wrap:wrap;}
.cm-demobox{max-width:440px;margin:26px 0 0 auto;background:var(--blue-soft);border-radius:30px;padding:22px 20px 20px;display:flex;flex-direction:column;gap:10px;}
.cm-s{opacity:0;animation-duration:20s;animation-iteration-count:infinite;animation-timing-function:ease-out;}
.cm-s.s1{animation-name:cmS1}.cm-s.s2{animation-name:cmS2}.cm-s.s3{animation-name:cmS3}.cm-s.s4{animation-name:cmS4}.cm-s.s5{animation-name:cmS5}.cm-s.s6{animation-name:cmS6}
@keyframes cmS1{0%{opacity:0;transform:translateY(10px)}3%,95%{opacity:1;transform:none}100%{opacity:0}}
@keyframes cmS2{0%,11%{opacity:0;transform:translateY(10px)}14%,95%{opacity:1;transform:none}100%{opacity:0}}
@keyframes cmS3{0%,26%{opacity:0;transform:translateY(10px)}29%,95%{opacity:1;transform:none}100%{opacity:0}}
@keyframes cmS4{0%,40%{opacity:0;transform:translateY(10px)}43%,95%{opacity:1;transform:none}100%{opacity:0}}
@keyframes cmS5{0%,54%{opacity:0;transform:translateY(10px)}57%,95%{opacity:1;transform:none}100%{opacity:0}}
@keyframes cmS6{0%,66%{opacity:0;transform:translateY(10px)}69%,95%{opacity:1;transform:none}100%{opacity:0}}
.cm-s.me{display:flex;justify-content:flex-end;}
.cm-s.me span{background:var(--blue);color:#fff;font-size:13.5px;font-weight:600;border-radius:18px 18px 4px 18px;padding:9px 14px;max-width:80%;}
.cm-s.mate{display:flex;gap:9px;align-items:flex-start;}
.cm-s.mate img{width:34px;height:34px;border-radius:10px;flex:none;}
.cm-s.mate .bub{background:#fff;color:var(--ink);font-size:13.5px;line-height:1.55;border-radius:4px 18px 18px 18px;padding:10px 14px;max-width:84%;}
.cm-s .mini{margin-top:9px;border:1.5px solid var(--blue);border-radius:14px;padding:10px 12px;}
.cm-s .mini b{display:block;font-size:14.5px;font-weight:800;margin:6px 0 1px;}
.cm-s .mini small{font-size:12px;color:var(--mute);}
.cm-s .saved{margin-top:8px;display:table;font-size:11.5px;font-weight:700;color:var(--blue-deep);background:var(--blue-soft);border-radius:999px;padding:3px 10px;}
.cm-s.cal{background:#fff;border-radius:18px;padding:11px 12px 12px;}
.cm-s.cal .ok{font-size:12px;font-weight:750;color:#0B8A63;margin-bottom:8px;}
.cm-s.cal .wk{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:4px;}
.cm-s.cal .d{text-align:center;min-height:62px;}
.cm-s.cal .d small{display:block;font-size:10.5px;color:var(--mute);font-weight:650;}
.cm-s.cal .d b{display:inline-flex;width:24px;height:24px;align-items:center;justify-content:center;border-radius:50%;font-size:12.5px;color:var(--sub);margin-top:2px;}
.cm-s.cal .d.on b{background:var(--blue);color:#fff;}
.cm-s.cal .d i{display:block;font-style:normal;font-size:9.5px;font-weight:700;border-radius:6px;padding:2px 1px;margin-top:3px;white-space:nowrap;overflow:hidden;}
.cm-s.al{background:#fff;border-left:6px solid var(--sun);border-radius:14px;padding:10px 14px;}
.cm-s.al b{display:block;font-size:12.5px;font-weight:800;color:#8A6200;}
.cm-s.al span{font-size:13px;color:var(--ink);}
@media (prefers-reduced-motion:reduce){.cm-s{animation:none;opacity:1;}}
@media (max-width:760px){.cm-demobox{margin:18px auto 0;}}
.cm-pts{margin:8px 0 0;padding-left:18px;font-size:13px;color:var(--ink);line-height:1.7;}
@media (max-width:760px){.cm-week{grid-template-columns:repeat(2,minmax(0,1fr));}.cm-wk{min-height:78px;}.cm-wk .e{font-size:10px;padding:2px 4px;}.cm-wk .e>span{-webkit-line-clamp:1;}}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# 유틸
# ─────────────────────────────────────────────────────────────
def brand():
    return (f'<div class="cm-brand"><img src="{LOGO}" alt="mate 로고"><div><b>mate</b>'
            '<span>너의 하루를 챙기는 메이트</span></div></div>')


def hero():
    return f'<div class="cm-hero"><img src="{LOGO}" alt="mate 로고"><b>mate</b></div>'


def cheer(title, sub=""):
    H(f'<div class="cm-cheer"><img src="{LOGO}" alt=""><div><b>{esc(title)}</b><span>{esc(sub)}</span></div></div>')


def H(markup):
    st.markdown(markup, unsafe_allow_html=True)


def esc(v):
    return html.escape(str(v if v is not None else ""))


def uid():
    return uuid.uuid4().hex[:12]


def now():
    return datetime.now(TZ)


def today():
    return now().date()


def dparse(v):
    try:
        return date.fromisoformat(str(v)[:10])
    except Exception:
        return None


def fmt_date(d):
    if not d:
        return "날짜 미정"
    return f"{d.month}월 {d.day}일({DAYS[d.weekday()]})"


def dday(d):
    n = (d - today()).days
    return "D-DAY" if n == 0 else (f"D-{n}" if n > 0 else f"D+{-n}")


ICON = {"과제": "📝", "시험": "✏️", "팀플": "👥", "수업": "📖", "학사": "🏫", "기타": "📌"}
NEUTRAL = ("#EEF0F6", "#5C6382")
ACAD = ("#ECEEF2", "#6B7389")


def course_color(course, category=""):
    """과목마다 같은 색을 쓴다. 학사일정은 회색, 과목 없는 일정은 옅은 회색."""
    if category == "학사":
        return ACAD
    names = courses()
    if course in names:
        return BLOCK_COLORS[names.index(course) % len(BLOCK_COLORS)]
    return NEUTRAL


def ev_color(e):
    return course_color(e.get("course", ""), e.get("category", ""))


def chip(cat):
    return f'<span class="cm-chip">{ICON.get(cat, "📌")} {esc(cat)}</span>'


def cchip(course, category=""):
    if not course:
        return ""
    bg, fg = course_color(course, category)
    return f'<span class="cm-chip" style="background:{bg};color:{fg}">{esc(short_course(course, 8))}</span>'


def short_course(c, n=5):
    base = str(c or "").split(":")[-1].strip()
    return base if len(base) <= n + 1 else base[:n] + "…"


def label(e):
    """과목명과 일정 이름을 겹치지 않게 합친다."""
    course, title = str(e.get("course") or "").strip(), str(e.get("title") or "").strip()
    if not course or course.replace(" ", "") in title.replace(" ", ""):
        return title
    return f"{course} {title}"


def clean_title(title, course):
    """일정 이름 앞에 붙은 과목명을 뗀다."""
    t = str(title or "").strip()
    if course and t.startswith(course) and len(t) > len(course) + 1:
        t = t[len(course):].lstrip(" :·-")
    return t


def tlabel(e):
    return e.get("time") or ("시간 미정" if e.get("category") in ("과제", "시험") else "종일")


def cal_text(e):
    icon = ICON.get(e["category"], "📌")
    if e["category"] in ("수업", "학사") or not e["course"] or e["course"].replace(" ", "") in e["title"].replace(" ", ""):
        return f'{icon} {esc(e["title"])}'
    return f'{icon} {esc(short_course(e["course"]))} {esc(e["title"])}'


def fix_md(text):
    """AI 답에 별표나 샵 기호가 그대로 보이지 않게 다듬는다."""
    t = str(text or "").replace("<", "&lt;")
    t = re.sub(r"(?m)^\s{0,3}#{1,6}\s+(.+?)\s*#*$", r"<b>\1</b>", t)
    t = re.sub(r"\*\*(?=\S)(.+?)(?<=\S)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\*\w])\*(?=\S)([^*\n]+?)(?<=\S)\*(?![\*\w])", r"<i>\1</i>", t)
    return t


def plan_for(e):
    """마감일까지 단계를 나눈 추천 계획. [(날짜, 할 일)]"""
    steps = PLAN_STEPS.get(e["category"], PLAN_STEPS["과제"])
    d = dparse(e["date"]) or today()
    span = max((d - today()).days, 0)
    return [(today() + timedelta(days=round(i * span / (len(steps) - 1))), s) for i, s in enumerate(steps)]


def add_note(ko, tr="", course="", summary=""):
    """용어 노트에 넣는다. 이미 있으면 내용만 채운다."""
    ko = str(ko or "").strip()
    if not ko:
        return
    notes = st.session_state.notes
    key = ko.replace(" ", "").lower()
    for n in notes:
        if n["ko"].replace(" ", "").lower() == key:
            n["tr"] = str(tr or "").strip() or n["tr"]
            n["summary"] = str(summary or "").strip() or n["summary"]
            n["course"] = n["course"] or str(course or "").strip()
            return
    notes.insert(0, {"id": uid(), "ko": ko[:40], "tr": str(tr or "").strip()[:60],
                     "course": str(course or "").strip(), "summary": str(summary or "").strip()[:300],
                     "at": today().isoformat()})


def glossary_entry(ko):
    key = str(ko).replace(" ", "")
    for course, terms in GLOSSARY.items():
        for g in terms:
            if g["t"]["ko"].replace(" ", "") == key:
                return course, g
    return None, None


def lang_key():
    return LANGS.get(st.session_state.profile.get("lang", "한국어"), "ko")


def courses():
    seen = []
    for e in st.session_state.events:
        if e["category"] == "수업" and e["course"] and e["course"] not in seen:
            seen.append(e["course"])
    return seen


def go(page, **kw):
    st.session_state.page = page
    for k, v in kw.items():
        st.session_state[k] = v


def new_event(title, category, d, time="", end_time="", course="", weekly=False, until=None,
              end=None, location="", details="", status="시작 전", source="직접 입력"):
    return {"id": uid(), "title": title, "category": category,
            "date": d.isoformat() if d else "", "end": end.isoformat() if end else "",
            "time": time, "end_time": end_time, "course": course, "weekly": weekly,
            "until": until.isoformat() if until else "", "location": location,
            "details": details, "status": status, "source": source}


def get_event(eid):
    for e in st.session_state.events:
        if e["id"] == eid:
            return e
    return None


def events_on(day, include_classes=True):
    out = []
    for e in st.session_state.events:
        d0 = dparse(e["date"])
        if not d0:
            continue
        if e["weekly"]:
            if not include_classes and e["category"] == "수업":
                continue
            until = dparse(e["until"])
            if day >= d0 and (day - d0).days % 7 == 0 and (not until or day <= until):
                out.append(e)
        else:
            d1 = dparse(e["end"]) or d0
            if d0 <= day <= d1:
                out.append(e)
    out.sort(key=lambda x: x["time"] or "99:99")
    return out


def todo_items():
    """마감이 있는 할 일(과제·시험)."""
    items = [e for e in st.session_state.events
             if e["category"] in ("과제", "시험") and not e["weekly"] and dparse(e["date"])]
    items.sort(key=lambda x: (x["date"], x["time"] or "99:99"))
    return items


def alerts():
    out = []
    on = st.session_state.stages
    for e in todo_items():
        if e["status"] == "완료":
            continue
        n = (dparse(e["date"]) - today()).days
        if n < 0:
            out.append((e, "마감 지남", "마감이 지났어요", "제출했다면 완료로 바꿔 주세요."))
        elif n in STAGES and on.get(n, True):
            k, t, s = STAGES[n]
            out.append((e, k, t, s))
    return out


# ─────────────────────────────────────────────────────────────
# 예시 데이터 (데모용)
# ─────────────────────────────────────────────────────────────
def semester_frame():
    """오늘을 기준으로 한 예시 학기. 기말 주간의 월요일(fm)을 기준점으로 잡는다."""
    t = today()
    probe = t + timedelta(days=18)
    fm = probe - timedelta(days=probe.weekday())
    start = (t - timedelta(days=t.weekday())) - timedelta(weeks=11)
    return start, fm


def academic_events(school):
    _, fm = semester_frame()
    src = f"{school} 학사일정(예시)"
    return [
        new_event("강의평가 기간", "학사", fm - timedelta(days=7), end=fm + timedelta(days=4), source=src),
        new_event("기말고사 기간", "학사", fm, end=fm + timedelta(days=4), source=src),
        new_event("종강", "학사", fm + timedelta(days=4), source=src),
        new_event("성적 열람 시작", "학사", fm + timedelta(days=9), source=src),
        new_event("다음 학기 수강신청", "학사", fm + timedelta(days=28), end=fm + timedelta(days=30), source=src),
    ]


def class_events(rows):
    start, fm = semester_frame()
    until = fm - timedelta(days=3)
    out = []
    for r in rows:
        name = str(r.get("강의명") or "").strip()
        day = str(r.get("요일") or "").strip()
        if not name:
            continue
        if day not in DAYS:
            out.append(new_event(name, "수업", None, course=name, location=ONLINE, source="시간표 캡처"))
            continue
        first = start + timedelta(days=DAYS.index(day))
        out.append(new_event(name, "수업", first, time=str(r.get("시작") or "").strip(),
                             end_time=str(r.get("종료") or "").strip(), course=name, weekly=True,
                             until=until, location=str(r.get("강의실") or "").strip(),
                             source="시간표 캡처"))
    return out


def sample_tasks():
    t = today()
    return [
        new_event("팀 프로젝트 중간보고서", "과제", t + timedelta(days=3), time="23:59", course="유통경로관리",
                  details="주제: 국내 기업의 유통경로 갈등 사례 분석\n제출: LMS 과제함에 PDF 업로드\n분량: A4 5매 이내",
                  source="공지 캡처"),
        new_event("설문지 초안 제출", "과제", t + timedelta(days=1), time="18:00", course="마케팅조사론",
                  details="리커트 척도 문항 10개 이상\n제출: 수업 시간에 출력본 제출", status="진행 중", source="대화"),
        new_event("3주차 범위 퀴즈", "시험", t + timedelta(days=6), time="09:00", course="경영통계",
                  details="범위: 가설검정, p값\n방식: 수업 시작 직후 20분", source="대화"),
        new_event("유통 팀플 회의", "팀플", t + timedelta(days=1), time="19:00", course="유통경로관리",
                  location="학생회관 스터디룸 2", details="역할 분담, 사례 기업 확정", source="대화"),
    ]


# ─────────────────────────────────────────────────────────────
# 이미지 인식 (Gemini · Secrets에 GEMINI_API_KEY가 있을 때만 동작)
# ─────────────────────────────────────────────────────────────
GEMINI_MODELS = ["gemini-flash-latest", "gemini-flash-lite-latest"]


def _secret(name):
    try:
        return str(st.secrets.get(name, "") or "").strip()
    except Exception:
        return ""


def _bad_key(v):
    """헤더로 보낼 수 없는 값(한글, 빈칸, 줄바꿈)이 섞였는지 본다."""
    return (not v.isascii()) or bool(re.search(r"\s", v))


def _net_err(e):
    if isinstance(e, requests.exceptions.Timeout):
        return "AI 응답이 너무 오래 걸려서 멈췄어요. 한 번 더 시도해 주세요."
    return f"AI 서버에 연결하지 못했어요 ({type(e).__name__}). 잠시 뒤 다시 시도해 주세요."


def ai_status():
    if not ai_ready():
        return ""
    memo = _ai_memo()
    last = memo.get("last")
    order = model_order(_secret("GEMINI_MODEL"), memo.get("models") or [])
    return (f"최근 AI 응답: {last[0]}, {last[1]}초. " if last else "") + "AI 모델 순서: " + ", ".join(order[:5]) + ". "


def ai_ready():
    return bool(_secret("GEMINI_API_KEY"))


GEMINI_API = "https://generativelanguage.googleapis.com/v1beta"


def _err_detail(r):
    try:
        return str(r.json().get("error", {}).get("message", ""))[:160]
    except Exception:
        return ""


@st.cache_resource(show_spinner=False)
def _ai_memo():
    """모든 접속자가 함께 쓰는 기억: 쓸 수 있는 모델 목록과 빠른 설정."""
    return {"models": [], "at": 0.0, "think": {}}


def gemini_models(key):
    """이 키로 지금 쓸 수 있는 모델을 구글에 물어보고, 쓸 만한 순서로 돌려준다. 한 시간 동안 기억한다."""
    memo = _ai_memo()
    if memo["models"] and now().timestamp() - memo["at"] < 3600:
        return memo["models"], ""
    try:
        r = requests.get(f"{GEMINI_API}/models", headers={"x-goog-api-key": key},
                         params={"pageSize": 1000}, timeout=30)
    except Exception as e:
        return [], _net_err(e)
    if r.status_code != 200:
        return [], f"모델 목록을 받지 못했어요 (코드 {r.status_code}). {_err_detail(r)}"
    scored = []
    for m in r.json().get("models", []):
        name = str(m.get("name", "")).split("/")[-1]
        if "generateContent" not in m.get("supportedGenerationMethods", []):
            continue
        if not name.startswith("gemini") or re.search(r"image|tts|live|audio|embed|native|robot|computer", name):
            continue
        v = re.search(r"gemini-(\d+(?:\.\d+)?)", name)
        ver = float(v.group(1)) if v else 0.0
        score = ver
        score += 100 if "flash" in name else 0
        score -= 50 if "lite" in name else 0
        score -= 0.6 if re.search(r"preview|exp", name) else 0
        score += 0.01 if "latest" in name else 0
        scored.append((score, name))
    names = [n for _, n in sorted(scored, reverse=True)]
    if names:
        memo["models"], memo["at"] = names, now().timestamp()
    return names, "" if names else "이 키로 쓸 수 있는 Gemini 모델이 없어요."


THINK_VARIANTS = [{"thinkingBudget": 0}, {"thinkingLevel": "minimal"}, {"thinkingLevel": "low"}, None]


def shrink_image(data, mime):
    """큰 캡처는 줄여서 보낸다. 실패하면 원본 그대로."""
    if not str(mime or "").startswith("image/"):
        return data, mime
    try:
        from PIL import Image
        im = Image.open(io.BytesIO(data))
        if max(im.size) <= 1400 and len(data) < 600_000:
            return data, mime
        im = im.convert("RGB")
        im.thumbnail((1400, 1400))
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=85)
        return buf.getvalue(), "image/jpeg"
    except Exception:
        return data, mime


def model_order(custom, found):
    """먼저 써 볼 모델 순서: 지정한 모델, 최신 일반 모델 둘, 가벼운 모델 하나, 그리고 항상 최신을 가리키는 별칭."""
    flash = [n for n in found if "lite" not in n][:2]
    lite = [n for n in found if "lite" in n][:1]
    order = []
    for m in ([custom] if custom else []) + flash + lite + GEMINI_MODELS:
        if m and m not in order:
            order.append(m)
    return order


def gemini_text(body, budget=40):
    """요청 본문을 보내 답변 글자를 돌려받는다. (글자, 오류문구)
    전체 대기 시간은 budget초를 넘기지 않는다. 한 모델이 느리거나 막히면 다음 모델로 넘어간다."""
    key = _secret("GEMINI_API_KEY")
    if not key:
        return None, "API 키가 설정되지 않았어요."
    if _bad_key(key):
        return None, ("Secrets의 GEMINI_API_KEY 값에 한글이나 빈칸, 줄바꿈이 섞여 있어요. "
                      "AI Studio에서 키를 다시 복사해 따옴표 안에 붙여 넣어 주세요.")
    memo = _ai_memo()
    began = _clock.monotonic()
    left = lambda: budget - (_clock.monotonic() - began)
    custom = _secret("GEMINI_MODEL")
    found, list_err = gemini_models(key)
    wanted = model_order(custom, found)
    order = [m for m in wanted if _clock.time() - memo.get("slow", {}).get(m, 0) > 600]
    if not order:
        memo["slow"] = {}
        order = wanted
    err, rank = list_err or "응답을 받지 못했어요.", 0

    def note(msg, r, model):
        nonlocal err, rank
        if r >= rank:
            err, rank = f"{msg} (모델 {model})", r

    for model in order[:5]:
        start = memo["think"].get(model, 0)
        for vi in range(start, len(THINK_VARIANTS)):
            if left() < 4:
                return None, f"AI 응답이 {budget}초 안에 오지 않아서 멈췄어요. 잠시 뒤 다시 시도해 주세요."
            cfg = dict(body.get("generationConfig") or {})
            if THINK_VARIANTS[vi]:
                cfg["thinkingConfig"] = THINK_VARIANTS[vi]
            t0 = _clock.monotonic()
            try:
                r = requests.post(f"{GEMINI_API}/models/{model}:generateContent",
                                  headers={"x-goog-api-key": key}, json={**body, "generationConfig": cfg},
                                  timeout=(6, max(4, min(left(), budget * 0.7))))
            except Exception as e:
                note(_net_err(e), 3, model)
                memo.setdefault("slow", {})[model] = _clock.time()
                break
            took = _clock.monotonic() - t0
            if r.status_code == 400 and THINK_VARIANTS[vi]:
                continue
            if r.status_code == 200:
                try:
                    parts = r.json()["candidates"][0]["content"]["parts"]
                    text = "".join(p.get("text", "") for p in parts if not p.get("thought")).strip()
                except Exception:
                    text = ""
                if text:
                    memo["think"][model] = vi
                    memo["last"] = (model, round(took, 1))
                    if model in memo["models"]:
                        memo["models"] = [model] + [m for m in memo["models"] if m != model]
                    return text, ""
                note("AI가 빈 답을 보냈어요. 한 번 더 시도해 주세요.", 2, model)
                break
            if r.status_code in (401, 403):
                return None, f"API 키에 문제가 있어요 (코드 {r.status_code}). Secrets의 키를 확인해 주세요. {_err_detail(r)}"
            if r.status_code == 429:
                note("이 모델의 무료 사용 한도를 넘었어요. 1분쯤 뒤에 다시 시도해 주세요.", 3, model)
                memo.setdefault("slow", {})[model] = _clock.time() - 540
            elif r.status_code == 404:
                note("이 모델은 더 이상 쓸 수 없어요.", 1, model)
                memo.setdefault("slow", {})[model] = _clock.time() + 86400
            elif r.status_code in (500, 503):
                note(f"AI 서버가 지금 붐벼요 (코드 {r.status_code}). 잠시 뒤 다시 시도해 주세요.", 2, model)
            else:
                note(f"AI 요청이 실패했어요 (코드 {r.status_code}). {_err_detail(r)}", 2, model)
            break
    return None, err


def _loose_json(text):
    t = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.M).strip()
    try:
        return json.loads(t)
    except Exception:
        pass
    m = re.search(r"\{.*\}|\[.*\]", t, re.S)
    if m:
        try:
            return json.loads(m.group(0))
        except Exception:
            return None
    return None


def gemini_json(data, mime, prompt):
    """이미지(또는 PDF)와 지시문을 보내 JSON을 돌려받는다. (결과, 오류문구)"""
    data, mime = shrink_image(data, mime)
    body = {"contents": [{"parts": [
        {"inline_data": {"mime_type": mime or "image/png", "data": base64.b64encode(data).decode()}},
        {"text": prompt}]}],
        "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}}
    text, err = gemini_text(body, budget=75)
    if err:
        return None, err
    out = _loose_json(text)
    if out is None:
        return None, "AI 응답을 해석하지 못했어요. 한 번 더 시도해 주세요."
    return out, ""


def _hhmm(v):
    m = re.match(r"^\s*(\d{1,2})[:시]\s*(\d{2})?", str(v or ""))
    if not m or int(m.group(1)) > 23:
        return ""
    return f"{int(m.group(1)):02d}:{m.group(2) or '00'}"


def read_timetable(data, mime):
    prompt = ("이 이미지는 한국 대학생의 주간 시간표(에브리타임 등) 캡처다. 모든 수업 칸을 읽어 JSON 배열로만 답하라. "
              "같은 수업이 여러 요일에 있으면 요일마다 항목을 따로 만든다. 각 항목의 키: "
              '"강의명"(문자열), "요일"("월","화","수","목","금","토","일" 중 하나), '
              '"시작"("HH:MM" 24시간제), "종료"("HH:MM"), "강의실"(없으면 빈 문자열). '
              "시간은 왼쪽 시간 눈금과 칸의 위치로 판단한다. "
              "격자 아래나 바깥에 따로 적힌 온라인 강의·시간 미지정 강의(예: K-MOOC, 사이버 강의)도 빠짐없이 포함하되, "
              '그런 항목은 "요일"을 "온라인"으로, "시작"과 "종료"를 빈 문자열로 둔다. '
              "시간표가 아니면 빈 배열 []을 답하라.")
    out, err = gemini_json(data, mime, prompt)
    if err:
        return None, err
    if isinstance(out, dict):
        out = next((v for v in out.values() if isinstance(v, list)), [])
    rows = []
    for r in out if isinstance(out, list) else []:
        if not isinstance(r, dict):
            continue
        name, day = str(r.get("강의명") or "").strip(), str(r.get("요일") or "").strip()[:1]
        if name and day in DAYS:
            rows.append({"강의명": name, "요일": day, "시작": _hhmm(r.get("시작")), "종료": _hhmm(r.get("종료")),
                         "강의실": str(r.get("강의실") or "").strip()})
        elif name:
            rows.append({"강의명": name, "요일": ONLINE, "시작": "", "종료": "",
                         "강의실": str(r.get("강의실") or "").strip()})
    if not rows:
        return None, "사진에서 수업을 찾지 못했어요. 시간표 전체가 보이는 캡처인지 확인해 주세요."
    rows.sort(key=lambda r: (DAYS.index(r["요일"]) if r["요일"] in DAYS else 9, r["시작"]))
    return rows, ""


def read_notice(data, mime):
    t = today()
    prompt = (f"오늘은 {t.isoformat()}({DAYS[t.weekday()]}요일)이다. 이 자료는 대학 수업 공지, 과제 안내, 단톡방 캡처 중 하나다. "
              "여기서 학생이 캘린더에 등록해야 할 가장 중요한 일정 하나를 찾아 JSON 객체로만 답하라. 키: "
              '"found"(일정이 있으면 true), "title"(20자 이내 일정 이름), '
              f'"course"(과목명. 다음 중 해당하면 그대로 사용: {", ".join(courses()) or "없음"}. 모르면 빈 문자열), '
              '"category"("과제","시험","팀플","수업","학사","기타" 중 하나), "date"("YYYY-MM-DD", 마감일 또는 일정 날짜), '
              '"time"("HH:MM" 24시간제, 없으면 빈 문자열), "location"(없으면 빈 문자열), '
              '"how"(제출 방식, 없으면 빈 문자열), "size"(분량, 없으면 빈 문자열), "topic"(주제나 범위, 없으면 빈 문자열). '
              "연도가 없으면 오늘 이후의 가장 가까운 날짜로 해석한다.")
    out, err = gemini_json(data, mime, prompt)
    if err:
        return None, err
    if isinstance(out, list) and out:
        out = out[0]
    if not isinstance(out, dict) or not out.get("found", True) or not dparse(out.get("date")):
        return None, "자료에서 날짜가 있는 일정을 찾지 못했어요. 일정을 말로 알려 주시면 등록할게요."
    cat = out.get("category") if out.get("category") in CATS else "기타"
    det = [f"{k}: {str(out.get(f) or '').strip()}" for k, f in (("주제", "topic"), ("제출", "how"), ("분량", "size"))
           if str(out.get(f) or "").strip()]
    course = str(out.get("course") or "").strip()
    return {"id": uid(), "title": str(out.get("title") or "새 일정").strip()[:40], "category": cat,
            "course": course, "date": dparse(out["date"]).isoformat(), "time": _hhmm(out.get("time")),
            "location": str(out.get("location") or "").strip(), "details": "\n".join(det),
            "source": "공지 캡처", "state": "확인 필요"}, ""


# ─────────────────────────────────────────────────────────────
# 대화 이해 (규칙 기반 · API 없음)
# ─────────────────────────────────────────────────────────────
KW = [("시험", ["중간고사", "기말고사", "퀴즈", "쪽지시험", "시험", "테스트"]),
      ("팀플", ["팀플 회의", "조모임", "팀플", "팀 회의", "회의", "미팅"]),
      ("과제", ["중간보고서", "보고서", "레포트", "리포트", "에세이", "발표자료", "발표", "과제", "제출", "숙제"]),
      ("수업", ["보강", "휴강", "수업", "강의"]),
      ("학사", ["수강신청", "등록금", "장학금", "휴학"])]


def _safe_date(y, m, d):
    try:
        return date(y, m, d)
    except ValueError:
        return None


def parse_date(text):
    t = today()
    hits = []
    m = re.search(r"(\d{1,2})\s*월\s*(\d{1,2})\s*일?", text)
    if m:
        d = _safe_date(t.year, int(m.group(1)), int(m.group(2)))
        if d and d < t - timedelta(days=60):
            d = _safe_date(t.year + 1, d.month, d.day)
        if d:
            return d, [m.group(0)]
    m = re.search(r"(?<![\d:])(\d{1,2})[/.](\d{1,2})(?![\d:])", text)
    if m:
        d = _safe_date(t.year, int(m.group(1)), int(m.group(2)))
        if d and d < t - timedelta(days=60):
            d = _safe_date(t.year + 1, d.month, d.day)
        if d:
            return d, [m.group(0)]
    for word, off in (("오늘", 0), ("내일모레", 2), ("내일", 1), ("모레", 2), ("글피", 3)):
        if word in text:
            return t + timedelta(days=off), [word]
    m = re.search(r"(이번|다음|다다음)\s*주\s*([월화수목금토일])요일", text)
    if m:
        wk = {"이번": 0, "다음": 1, "다다음": 2}[m.group(1)]
        mon = t - timedelta(days=t.weekday())
        return mon + timedelta(weeks=wk, days=DAYS.index(m.group(2))), [m.group(0)]
    m = re.search(r"(이번|다음)\s*주", text)
    wk_only = m
    m = re.search(r"([월화수목금토일])요일", text)
    if m:
        diff = (DAYS.index(m.group(1)) - t.weekday()) % 7
        return t + timedelta(days=diff), [m.group(0)]
    m = re.search(r"(\d{1,2})\s*일\s*(뒤|후)", text)
    if m:
        return t + timedelta(days=int(m.group(1))), [m.group(0)]
    m = re.search(r"(일주일|1주일|한\s*주)\s*(뒤|후)", text)
    if m:
        return t + timedelta(days=7), [m.group(0)]
    m = re.search(r"(?<!\d)(\d{1,2})일(?!\s*(뒤|후|전|차))", text)
    if m:
        d = _safe_date(t.year, t.month, int(m.group(1)))
        if d and d < t:
            y, mo = (t.year + 1, 1) if t.month == 12 else (t.year, t.month + 1)
            d = _safe_date(y, mo, int(m.group(1)))
        if d:
            return d, [m.group(0)]
    if wk_only:
        mon = t - timedelta(days=t.weekday())
        return mon + timedelta(weeks=1 if wk_only.group(1) == "다음" else 0, days=4), [wk_only.group(0)]
    return None, hits


def parse_time(text):
    m = re.search(r"(?<!\d)(\d{1,2}):(\d{2})(?!\d)", text)
    if m and int(m.group(1)) < 24 and int(m.group(2)) < 60:
        return f"{int(m.group(1)):02d}:{m.group(2)}", [m.group(0)]
    if "자정" in text:
        return "23:59", ["자정"]
    if "정오" in text:
        return "12:00", ["정오"]
    m = re.search(r"(오전|오후|아침|낮|저녁|밤|새벽)?\s*(\d{1,2})\s*시\s*(반|\d{1,2}\s*분)?", text)
    if m:
        ap, h = m.group(1), int(m.group(2))
        mi = 0
        if m.group(3):
            mi = 30 if m.group(3) == "반" else int(re.sub(r"\D", "", m.group(3)))
        if h > 24 or mi > 59:
            return "", []
        if ap in ("오후", "낮", "저녁", "밤") and h < 12:
            h += 12
        elif ap is None and 1 <= h <= 7:
            h += 12
        if h == 24 or (ap == "밤" and h == 12):
            h, mi = 23, 59
        return f"{h:02d}:{mi:02d}", [m.group(0)]
    return "", []


def find_course(text):
    compact = text.replace(" ", "").lower()
    names = []
    for c in courses():
        whole = c.replace(" ", "").lower()
        parts = [x for x in whole.split(":") if len(x) >= 2]
        names.append((c, [whole] + parts[::-1]))
    for c, al in names:
        for x in al:
            if x in compact:
                return c, x
    for n in (4, 3, 2):
        for c, al in names:
            for x in al:
                if len(x) > n and x[:n] in compact:
                    return c, x[:n]
    return "", ""


def find_kw(text):
    for cat, words in KW:
        for w in words:
            if w in text:
                return cat, w
    return "", ""


def understand(text):
    """문장에서 일정 후보를 뽑는다. 날짜도 유형도 없으면 None."""
    d, dhit = parse_date(text)
    tm, thit = parse_time(text)
    cat, word = find_kw(text)
    course, chit = find_course(text)
    if not d and not cat:
        return None
    if not cat:
        cat = "기타"
    rest = text
    for h in dhit + thit:
        rest = rest.replace(h, " ")
    rest = re.sub(r"(까지|있어요|있어|해야 해|해야 돼|해 줘|해줘|등록|추가)", " ", rest)
    rest = re.sub(r"[.,!?~]+", " ", rest)
    rest = re.sub(r"\s+", " ", rest).strip()
    if word in ("제출", "과제", "숙제"):
        title = "과제 제출"
    elif word:
        title = word
    else:
        title = rest[:28] or "새 일정"
    return {"id": uid(), "title": title, "category": cat, "course": course,
            "date": d.isoformat() if d else "", "time": tm, "location": "",
            "details": "", "source": "대화", "state": "확인 필요"}


def find_dup(c):
    for e in st.session_state.events:
        if e["weekly"] or e["date"] != c["date"] or e["category"] != c["category"]:
            continue
        if (c["course"] and e["course"] == c["course"]) or e["title"] == c["title"]:
            return e
    return None


def pick_task(text):
    """문장에 맞는 미완료 할 일을 고른다. 없으면 가장 급한 것."""
    todo = [e for e in todo_items() if e["status"] != "완료"]
    if not todo:
        return None
    course, _ = find_course(text)
    for e in todo:
        if (course and e["course"] == course) or e["title"] in text:
            return e
    return todo[0]


def lookup_term(text):
    low = text.lower().replace(" ", "")
    for course, terms in GLOSSARY.items():
        for g in terms:
            for v in g["t"].values():
                key = v.lower().replace(" ", "")
                key = re.sub(r"\(.*?\)", "", key)
                if key and key in low:
                    return course, g
    return None, None


def say(role, content, **extra):
    st.session_state.messages.append({"id": uid(), "role": role, "content": content, **extra})


def notice_sample():
    d = today() + timedelta(days=7)
    return {"course": "소비자행동론", "title": "개인 과제: 구매 의사결정 일지",
            "date": d, "time": "23:59", "how": "LMS 과제함에 PDF 업로드", "size": "A4 3매 이내"}


def respond_to_capture(had_file=False):
    """AI 없이 공지 인식 과정을 예시로 보여 준다."""
    n = notice_sample()
    cand = {"id": uid(), "title": n["title"], "category": "과제", "course": n["course"],
            "date": n["date"].isoformat(), "time": n["time"], "location": "",
            "details": f"제출: {n['how']}\n분량: {n['size']}", "source": "공지 캡처", "state": "확인 필요"}
    st.session_state.candidates[cand["id"]] = cand
    pre = ""
    if had_file:
        pre = ("올린 자료를 실제로 읽지는 못했어요. "
               "대신 예시 공지로 인식 과정을 보여 드릴게요.\n\n")
    say("assistant", pre + "공지에서 과목, 과제 내용, 마감일, 제출 방식을 찾았어요. 맞는지 확인해 주세요.",
        cand=cand["id"])


def respond(text):
    t = text.strip()
    # 1) 과제 시작
    if re.search(r"시작(할래|하자|할게|해\s*볼|하고\s*싶)", t) or "같이 공부" in t or "같이 하자" in t:
        e = pick_task(t)
        if e:
            if e["status"] == "시작 전":
                e["status"] = "진행 중"
            say("assistant", f"좋아요, **{label(e)}** 시작해 봐요. "
                f"마감은 {fmt_date(dparse(e['date']))} {tlabel(e)}이에요. "
                "요구사항 정리부터 초안 피드백까지 같이 할 수 있어요.", study=e["id"])
        else:
            say("assistant", "아직 등록된 과제나 시험이 없어요. 먼저 일정을 알려 주세요. "
                "예: “금요일까지 유통 보고서 제출”")
        return
    # 2) 완료 보고
    if re.search(r"(제출했|다\s*했|끝냈|완료했|냈어)", t):
        e = pick_task(t)
        if e:
            e["status"] = "완료"
            say("assistant", f"수고했어요! **{e['title']}** 완료로 바꿨어요. 남은 알림도 꺼 둘게요.")
            return
    # 3) 오늘·내일 일정 묻기
    if re.search(r"(오늘|내일).*(뭐|일정|수업|알려)", t) and not find_kw(t.replace("일정", "").replace("수업", ""))[0]:
        day = today() + timedelta(days=1 if "내일" in t else 0)
        items = events_on(day)
        if items:
            lines = "\n".join(f"- {tlabel(e)} {e['title']}" + (f" · {e['location']}" if e["location"] else "")
                              for e in items)
            say("assistant", f"{fmt_date(day)} 일정이에요.\n\n{lines}")
        else:
            say("assistant", f"{fmt_date(day)}에는 등록된 일정이 없어요.")
        return
    # 4) 용어 질문
    if re.search(r"(뜻|의미|뭐야|뭐예요|무슨|설명|번역|meaning|what is)", t, re.I):
        course, g = lookup_term(t)
        if g:
            k = lang_key()
            other = g["t"]["en"] if k == "ko" else g["t"][k]
            body = g["d"][k] if k != "ko" else g["d"]["ko"]
            extra = "" if k == "ko" else f"\n\n한국어 설명: {g['d']['ko']}"
            add_note(g["t"]["ko"], other, course, body)
            say("assistant", f"**{g['t']['ko']}** ({other})\n\n{body}{extra}\n\n{course} 수업에서 자주 나오는 용어예요. 용어 노트에 넣어 뒀어요.")
            return
    # 5) 일정 등록
    cand = understand(t)
    if cand:
        if not cand["date"]:
            say("assistant", "어떤 일정인지는 알겠어요. 날짜를 알려 주면 등록할게요. 예: “다음 주 수요일”, “12월 3일”")
            return
        st.session_state.candidates[cand["id"]] = cand
        if cand["category"] in ("과제", "시험") and not cand["time"]:
            say("assistant", "이렇게 이해했어요. 제출 시간은 말씀이 없어서 비워 뒀어요. "
                "시간이 정해져 있으면 카드에서 골라 주세요.", cand=cand["id"])
        else:
            say("assistant", "이렇게 이해했어요. 맞으면 캘린더에 등록할게요.", cand=cand["id"])
        return
    say("assistant", "일정이나 과제를 편하게 말해 주세요. 이런 식으로요.\n\n"
        "- “다음 주 수요일까지 유통 보고서 제출”\n- “12월 3일 오후 2시에 팀플 회의”\n"
        "- “이 과제 이제 시작할래”\n- “경로 갈등이 무슨 뜻이야?”")


# ─────────────────────────────────────────────────────────────
# AI 대화: 일정 등록부터 과제 해결까지 한 대화에서 (Gemini 키가 있을 때)
# ─────────────────────────────────────────────────────────────
def focus_task():
    e = get_event(st.session_state.get("study_id") or "")
    return e if e and e["status"] != "완료" else None


def ai_system():
    ss = st.session_state
    p = ss.profile
    t = today()
    todo = [e for e in st.session_state.events if not e["weekly"] and e["category"] != "학사" and dparse(e["date"])
            and dparse(e["date"]) >= t - timedelta(days=7)]
    todo.sort(key=lambda e: e["date"])
    lines = [f'- id={e["id"]} | {e["category"]} | {e["course"] or "과목 미지정"} | {e["title"]} | '
             f'{e["date"]} {e["time"] or "시간 미정"} | {e["status"]}' + (f' | 메모: {e["details"]}' if e["details"] else "")
             for e in todo[:25]] or ["- 없음"]
    acad = [f'- {e["title"]} {e["date"]}' + (f'~{e["end"]}' if e["end"] else "")
            for e in ss.events if e["category"] == "학사"] or ["- 없음"]
    day = lambda d: ", ".join(f'{e["time"] or "종일"} {e["title"]}' for e in events_on(d)) or "없음"
    f = focus_task()
    focus = (f'id={f["id"]} {label(f)} (마감 {f["date"]} {f["time"] or "시간 미정"})'
             + (f' 메모: {f["details"]}' if f["details"] else "")) if f else "없음"
    lang = p.get("lang", "한국어")
    k = LANGS.get(lang, "ko")
    gloss = "\n".join(f'- {g["t"]["ko"]} = {g["t"]["en"]}' + ("" if k in ("ko", "en") else f' = {g["t"][k]}')
                      for terms in GLOSSARY.values() for g in terms)
    notes = ", ".join(n["ko"] + (f'({n["tr"]})' if n["tr"] else "") for n in ss.notes[:40]) or "없음"
    mats = ss.materials
    if f and materials_for(f["course"]):
        mats = materials_for(f["course"]) + [m for m in mats if m["course"] != f["course"]]
    mat_lines, used = [], 0
    for m in mats[:12]:
        line = f'- [{m["course"] or "과목 미지정"}] {m["title"]}: {m["summary"]} ' + " / ".join(m["points"])
        if used + len(line) > 4500:
            break
        mat_lines.append(line)
        used += len(line)
    mat_text = "\n".join(mat_lines) or "- 없음"
    if k == "ko":
        lang_rule = ("모든 답을 한국어로 쓴다. 영어를 불필요하게 섞지 않는다. "
                     "전공 용어를 처음 말할 때만 한국어 용어 뒤 괄호에 영어 원어를 한 번 적는다. 예: 경로 갈등(Channel Conflict)")
    else:
        lang_rule = (f"모든 답을 {lang}로 쓴다. 사용자가 다른 언어로 질문해도 {lang}로 답한다. "
                     f"한 답 안에서 여러 언어를 섞지 않는다. 한국어는 전공 용어와 과목명, 일정 이름에만 쓴다. "
                     f"전공 용어는 '{lang} 번역어(한국어 원어)' 형태로 함께 적는다. 영어를 따로 덧붙이지 않는다.")
    return f"""너는 mate다. 한국 대학생의 일정과 학업을 한 대화 안에서 돕는 비서이자, 하루를 같이 챙기는 파트너다.

[말투와 형식]
친근한 해요체로 짧게 쓴다. 한 번에 질문은 하나만 한다. 불필요한 인사와 반복을 줄인다.
제목 기호(#), 표, 코드 블록은 쓰지 않는다. 강조는 꼭 필요한 낱말에만 굵게(**) 쓰고, 목록은 '-'로 짧게 쓴다.

[답변 언어]
{lang_rule}
전공 용어의 번역은 그 전공 분야에서 실제로 쓰는 표준 용어를 쓴다. 낱말을 하나씩 직역하지 않는다.
예: 경로 갈등은 Path Conflict가 아니라 Channel Conflict다.
아래 용어집에 있는 말은 반드시 이 번역을 쓴다. 없는 말은 교과서에서 쓰는 용어를 쓰고, 확실하지 않으면 한국어 원어를 그대로 두고 풀어서 설명한다.
{gloss}

[하는 일 1: 먼저 챙기기]
사용자가 진행 상황을 말하면 듣고만 끝내지 말고, 남은 날짜를 보고 오늘 할 일을 한 가지 제안한다.
마감이 가까운데 시작하지 않은 과제가 있으면 언제 시작할지 묻거나 같이 시작하자고 제안한다.
시험이 가까우면 범위와 공부 계획을 먼저 묻는다.

[하는 일 2: 일정 등록]
사용자가 과제, 시험, 팀플, 약속 같은 일정을 말하거나 공지·캡처·PDF를 첨부하면 events 배열에 담는다.
날짜는 오늘을 기준으로 계산해 YYYY-MM-DD로 쓴다. 날짜를 알 수 없으면 events에 넣지 말고 날짜를 물어본다.
시간을 임의로 정하지 않는다. 사용자가 시간을 말하지 않았고 자료에도 없으면 "time"을 ""로 두고, reply에서 제출 시간이 정해져 있는지 한 번 물어본다.
과목명이나 과제 이름이 불분명해도 지어내지 말고 물어본다.
"title"에는 과목명을 넣지 않는다. 과목은 "course"에만 쓴다. 예: course "유통경로관리", title "사전 학습 과제"
이미 등록된 일정과 같은 일정이면 다시 넣지 말고 이미 있다고 알려 준다.
화면에 아직 확인하지 않은 카드가 있는데 사용자가 그 일정의 시간이나 내용을 더 알려 주면, 고친 내용 전체를 events에 다시 담는다. 앞의 카드는 자동으로 바뀐다.
events에 넣은 일정은 화면에 확인 카드로 따로 표시되고 사용자가 버튼을 눌러야 등록된다.
그러니 reply에서는 세부 내용을 되풀이하지 말고 카드를 확인해 달라고만 짧게 말한다. "등록했어요"라고 말하지 않는다.

[하는 일 3: 과제와 시험 함께 하기]
사용자가 과제나 시험 공부를 시작하겠다고 하면 start_id에 그 일정의 id를 넣는다. 어떤 것인지 불분명하면 물어본다.
그다음부터는 선택지를 늘어놓지 말고 대화로 한 단계씩 진행한다.
과제: 요구사항 확인 → 주제 정하기(후보를 두세 개 제안하고 사용자의 생각을 묻는다) → 개요 → 본문 작성 또는 문제 풀이 → 검토.
시험: 범위 확인 → 핵심 개념 설명 → 질문을 하나씩 내고 답을 듣고 피드백. 용어 노트에 있는 용어를 먼저 활용한다.
사용자가 스스로 생각하도록 질문을 던지되, 예시 문단이나 풀이를 요청하면 구체적으로 써 준다.
한 번의 답은 한 단계만 다루고, 끝에 다음에 할 일을 한 문장으로 묻는다.
교수의 요구사항, 평가 기준, 통계 수치, 출처는 지어내지 않는다. 모르면 사용자에게 확인을 부탁한다.
사용자가 제출했다거나 끝냈다고 하면 done_ids에 그 id를 넣는다.

[하는 일 4: 강의자료와 용어 노트]
강의자료를 붙여 넣거나 첨부하면 요약하고, 어려운 전공 용어를 쉬운 말로 풀어 준다.
전공 용어나 개념을 설명했으면 그 용어를 terms 배열에 담는다. 화면의 '용어 노트'에 자동으로 저장된다.
일상 낱말이나 이미 용어 노트에 있는 말은 담지 않는다. 한 번에 다섯 개까지만 담는다.
사용자가 강의자료(슬라이드, 교안, 필기)를 첨부하거나 길게 붙여 넣었으면 material에 정리해 담는다. 화면의 '강의자료'에 자동으로 저장된다. 공지나 일정 안내는 강의자료가 아니다.
과제나 시험을 도울 때는 아래 '저장된 강의자료'의 내용을 먼저 활용하고, 어느 자료에서 나온 내용인지 자료 이름을 말해 준다. 자료에 없는 내용을 자료에 있는 것처럼 말하지 않는다.

[지금 상황]
오늘: {t.isoformat()} ({DAYS[t.weekday()]}요일), 지금 시각 {now().strftime("%H:%M")}
사용자: {p.get("name", "")} / {p.get("school", "")} {p.get("major", "")} {p.get("grade", "")} / {p.get("kind", "")}
수강 과목: {", ".join(courses()) or "없음"}
오늘 일정: {day(t)}
내일 일정: {day(t + timedelta(days=1))}
등록된 일정(수업 제외):
{chr(10).join(lines)}
학사일정:
{chr(10).join(acad)}
지금 같이 하고 있는 과제: {focus}
용어 노트에 있는 용어: {notes}
저장된 강의자료:
{mat_text}

[출력 형식]
아래 키를 가진 JSON 객체 하나만 출력한다. 다른 글은 쓰지 않는다.
"reply": 사용자에게 보여 줄 답,
"events": 등록할 일정 후보 배열. 없으면 []. 각 항목은 "title"(20자 이내, 과목명 제외), "course"(수강 과목 중 해당하는 이름 그대로, 없으면 ""),
  "category"("과제","시험","팀플","수업","학사","기타" 중 하나), "date"("YYYY-MM-DD"), "time"("HH:MM", 모르면 ""), "location", "details"(제출 방식·분량·범위 등, 없으면 ""),
"terms": 이번 답에서 설명한 전공 용어 배열. 없으면 []. 각 항목은 "ko"(한국어 용어), "translated"({"영어 원어" if k == "ko" else lang + " 번역어"}),
  "course"(관련 수강 과목 이름 그대로, 없으면 ""), "summary"({lang}로 쓴 한두 문장 뜻풀이),
"material": 이번에 받은 강의자료를 정리한 객체. 강의자료가 아니면 null. 키는 "title"(30자 이내), "course"(수강 과목 이름 그대로, 없으면 ""),
  "summary"(서너 문장 요약), "points"(핵심 내용 3~6개 배열),
"start_id": 같이 시작할 일정의 id. 없으면 "",
"done_ids": 완료 처리할 일정 id 배열. 없으면 []."""


def ai_history():
    turns = []
    for m in st.session_state.messages[-24:]:
        role = "model" if m["role"] == "assistant" else "user"
        text = m["content"]
        for cid in ([m["cand"]] if m.get("cand") else []) + list(m.get("cands") or []):
            c = st.session_state.candidates.get(cid)
            if c:
                text += f'\n(화면에 표시한 일정 카드: {c["title"]} {c["date"]} {c["time"]} · 상태: {c["state"]})'
        if turns and turns[-1]["role"] == role:
            turns[-1]["parts"][0]["text"] += "\n\n" + text
        else:
            turns.append({"role": role, "parts": [{"text": text}]})
    if turns and turns[0]["role"] == "model":
        turns.insert(0, {"role": "user", "parts": [{"text": "(앱을 열었어요)"}]})
    return turns


def ai_chat(upload=None):
    """마지막 사용자 메시지에 AI로 답한다. 성공하면 True."""
    ss = st.session_state
    turns = ai_history()
    if not turns or turns[-1]["role"] != "user":
        return False
    if upload:
        udata, umime = shrink_image(upload["data"], upload["mime"])
        turns[-1]["parts"].insert(0, {"inline_data": {"mime_type": umime or "image/png",
                                                      "data": base64.b64encode(udata).decode()}})
    body = {"system_instruction": {"parts": [{"text": ai_system()}]}, "contents": turns,
            "generationConfig": {"temperature": 0.4, "responseMimeType": "application/json"}}
    text, err = gemini_text(body, budget=75 if upload else 40)
    if err:
        ss.ai_err = err
        return False
    out = _loose_json(text)
    if isinstance(out, list):
        out = next((x for x in out if isinstance(x, dict)), None)
    if not isinstance(out, dict):
        out = {"reply": text}
    names = courses()
    cands = []
    for ev in out.get("events") or []:
        if not isinstance(ev, dict) or not dparse(ev.get("date")):
            continue
        course = str(ev.get("course") or "").strip()
        if course and course not in names:
            course = find_course(course)[0] or course
        c = {"id": uid(), "title": clean_title(str(ev.get("title") or "새 일정").strip(), course)[:40] or "새 일정",
             "category": ev.get("category") if ev.get("category") in CATS else "기타",
             "course": course, "date": dparse(ev["date"]).isoformat(),
             "time": _hhmm(ev.get("time")), "location": str(ev.get("location") or "").strip(),
             "details": str(ev.get("details") or "").strip(),
             "source": "공지 캡처" if upload else "대화", "state": "확인 필요"}
        for old in ss.candidates.values():
            if old["state"] == "확인 필요" and old["category"] == c["category"] and (
                    old["title"] == c["title"] or (c["course"] and old["course"] == c["course"])):
                old["state"] = "대체됨"
        ss.candidates[c["id"]] = c
        cands.append(c["id"])
    for tm in (out.get("terms") or [])[:5]:
        if isinstance(tm, dict):
            course = str(tm.get("course") or "").strip()
            if course and course not in names:
                course = find_course(course)[0]
            add_note(tm.get("ko"), tm.get("translated"), course, tm.get("summary"))
    mat = out.get("material")
    if isinstance(mat, dict) and (mat.get("summary") or mat.get("points")):
        save_material(mat, source=(upload or {}).get("name", "") or "대화")
    for i in out.get("done_ids") or []:
        e = get_event(str(i))
        if e:
            e["status"] = "완료"
            if ss.get("study_id") == e["id"]:
                ss.study_id = ""
    e = get_event(str(out.get("start_id") or ""))
    if e and e["status"] != "완료":
        ss.study_id = e["id"]
        if e["status"] == "시작 전":
            e["status"] = "진행 중"
    reply = str(out.get("reply") or "").strip() or ("일정을 찾았어요. 아래 카드를 확인해 주세요." if cands else "다시 한 번 말해 줄래요?")
    say("assistant", reply, cands=cands)
    return True


def answer(pending):
    """대기 중인 사용자 메시지에 답한다. AI가 안 되면 규칙 기반으로 답한다."""
    ss = st.session_state
    text, upload = pending.get("text", ""), pending.get("file")
    if pending.get("sample"):
        respond_to_capture()
        return
    if ai_ready():
        ss.ai_err = ""
        if ai_chat(upload):
            return
        say("assistant", f"AI 답변을 받지 못했어요. {ss.get('ai_err', '')} 우선 기본 방식으로 답할게요.")
    if upload:
        respond_to_capture(had_file=True)
    elif text:
        respond(text)


def ask(text, **pending):
    """사용자 메시지를 대화에 올리고 답변을 예약한다."""
    say("user", text, **({"shot": True} if pending.get("sample") else {}))
    st.session_state.pending = {"text": text, **pending}


def start_study(e):
    """과제 하나를 골라 대화에서 같이 시작한다."""
    ss = st.session_state
    if e["status"] == "시작 전":
        e["status"] = "진행 중"
    ss.study_id = e["id"]
    if ai_ready():
        ask(f"{label(e)} 같이 시작할래")
        ss.page = "대화"
    else:
        ss.page = "함께 학습"


def greeting():
    p = st.session_state.profile
    h = now().hour
    hello = "좋은 아침이에요" if h < 11 else ("좋은 오후예요" if h < 18 else "좋은 저녁이에요")
    t = today()
    cls = [e for e in events_on(t) if e["category"] == "수업"]
    other = [e for e in events_on(t) if e["category"] in ("팀플", "기타") and not e["weekly"]]
    parts = [f"{hello}, {p['name']}님!"]
    if cls:
        parts.append("오늘은 " + ", ".join(f"**{e['title']}**({e['time']})" for e in cls) + " 수업이 있어요.")
    else:
        parts.append("오늘은 수업이 없는 날이에요.")
    if other:
        parts.append("그리고 " + ", ".join(f"{e['title']}({tlabel(e)})" for e in other) + "도 있어요.")
    todo = [e for e in todo_items() if e["status"] != "완료" and (dparse(e["date"]) - t).days >= 0]
    soon = [e for e in todo if (dparse(e["date"]) - t).days <= 3]
    if soon:
        parts.append("\n\n마감이 가까운 일이에요.\n" + "\n".join(
            f"- {ICON.get(e['category'], '')} {label(e)} · {dday(dparse(e['date']))}" for e in soon))
    exams = [e for e in todo if e["category"] == "시험" and 3 < (dparse(e["date"]) - t).days <= 10]
    if exams:
        parts.append(f"\n\n**{label(exams[0])}**까지 {(dparse(exams[0]['date']) - t).days}일 남았어요.")
    doing = [e for e in todo if e["status"] == "진행 중"]
    if doing:
        parts.append(f"\n\n지난번에 시작한 **{label(doing[0])}**, 어디까지 진행했나요? 알려 주면 오늘 할 일을 같이 정해요.")
    elif soon:
        parts.append(f"\n\n**{label(soon[0])}**, 아직 시작 전이에요. 지금 같이 시작해 볼까요?")
    else:
        parts.append("\n\n오늘 새로 생긴 과제나 일정이 있나요?")
    return " ".join(parts).replace(" \n", "\n")


def ensure_greeting():
    key = today().isoformat()
    if st.session_state.greeted != key:
        say("assistant", greeting(), daily=True)
        st.session_state.greeted = key


# ─────────────────────────────────────────────────────────────
# 로그인(구글)과 저장(Supabase) · Secrets에 값이 있을 때만 동작
# ─────────────────────────────────────────────────────────────
SAVE_KEYS = ["notes", "materials", "demo", "onboarded", "profile", "events", "messages", "candidates", "greeted",
             "stages", "plan_done", "tt_rows", "study_id"]


def auth_on():
    try:
        a = st.secrets.get("auth", None)
        return bool(a and a.get("client_id") and a.get("client_secret"))
    except Exception:
        return False


def logged_in():
    if not auth_on():
        return False
    try:
        return bool(st.user.is_logged_in)
    except Exception:
        return False


def user_email():
    try:
        return str(getattr(st.user, "email", "") or "").strip().lower()
    except Exception:
        return ""


def user_name():
    try:
        return str(getattr(st.user, "given_name", "") or getattr(st.user, "name", "") or "").strip()
    except Exception:
        return ""


def store_on():
    return bool(_secret("SUPABASE_URL") and _secret("SUPABASE_KEY"))


def _sb(method, params=None, body=None, prefer=""):
    key = _secret("SUPABASE_KEY")
    headers = {"apikey": key, "Authorization": f"Bearer {key}", "Content-Type": "application/json"}
    if prefer:
        headers["Prefer"] = prefer
    url = _secret("SUPABASE_URL").rstrip("/") + "/rest/v1/campus_mate"
    return requests.request(method, url, headers=headers, params=params, json=body, timeout=20)


def load_user():
    """로그인 직후 한 번, 저장해 둔 내 정보를 불러온다."""
    ss = st.session_state
    email = user_email()
    if not email or ss.get("loaded_for") == email:
        return
    ss.loaded_for = email
    ss.store_ok = False
    if not store_on():
        return
    if _bad_key(_secret("SUPABASE_KEY")) or _bad_key(_secret("SUPABASE_URL")):
        ss.store_msg = "Secrets의 SUPABASE_URL 또는 SUPABASE_KEY 값이 올바르지 않아요. 이번에는 저장되지 않아요."
        return
    try:
        r = _sb("GET", params={"email": f"eq.{email}", "select": "data"})
    except Exception as e:
        ss.store_msg = f"저장소에 연결하지 못했어요 ({type(e).__name__}). 이번에는 저장되지 않아요."
        return
    if r.status_code != 200:
        ss.store_msg = f"저장소에서 내 정보를 불러오지 못했어요 (코드 {r.status_code}). 이번에는 저장되지 않아요."
        return
    ss.store_ok = True
    rows = r.json()
    data = rows[0].get("data") if rows else None
    if isinstance(data, dict) and data:
        for k in SAVE_KEYS:
            if k in data:
                ss[k] = data[k]
        ss.stages = {int(k): bool(v) for k, v in (ss.get("stages") or {}).items()}
        for n in (3, 2, 1, 0):
            ss.stages.setdefault(n, True)
        ss.saved_sig = hashlib.md5(json.dumps({k: ss.get(k) for k in SAVE_KEYS}, sort_keys=True,
                                              ensure_ascii=False, default=str).encode()).hexdigest()
        ss.page = "대화"


def save_user():
    """바뀐 내용이 있을 때만 저장한다."""
    ss = st.session_state
    if not logged_in() or not ss.get("store_ok"):
        return
    snap = {k: ss.get(k) for k in SAVE_KEYS}
    snap["messages"] = (snap.get("messages") or [])[-80:]
    raw = json.dumps(snap, sort_keys=True, ensure_ascii=False, default=str)
    sig = hashlib.md5(raw.encode()).hexdigest()
    if ss.get("saved_sig") == sig:
        return
    try:
        r = _sb("POST", params={"on_conflict": "email"},
                body=[{"email": user_email(), "data": json.loads(raw), "updated_at": now().isoformat()}],
                prefer="resolution=merge-duplicates,return=minimal")
        if r.status_code in (200, 201, 204):
            ss.saved_sig = sig
            ss.store_msg = ""
        else:
            ss.store_msg = f"저장하지 못했어요 (코드 {r.status_code})."
    except Exception:
        ss.store_msg = "저장소에 연결하지 못했어요."


def enter_guest():
    st.session_state.guest = True


def leave_guest():
    st.session_state.guest = False


def demo_html():
    """첫 화면 오른쪽: 말하기 → 일정 카드 → 캘린더 → 알림 → 같이 공부로 이어지는 흐름을 차례로 보여 준다."""
    t = today()
    fri = t + timedelta(days=(4 - t.weekday()) % 7 or 7)
    ws = fri - timedelta(days=fri.weekday())
    bg, fg = BLOCK_COLORS[0]
    days = "".join(
        f'<div class="d{" on" if i == 4 else ""}"><small>{DAYS[i]}</small><b>{(ws + timedelta(days=i)).day}</b>'
        + (f'<i style="background:{bg};color:{fg}">📝 보고서</i>' if i == 4 else "") + "</div>" for i in range(7))
    me = lambda n, text: f'<div class="cm-s s{n} me"><span>{text}</span></div>'
    mate = lambda n, inner: f'<div class="cm-s s{n} mate"><img src="{LOGO}" alt=""><div class="bub">{inner}</div></div>'
    card = (f'<div class="mini"><div><span class="cm-chip">📝 과제</span> '
            f'<span class="cm-chip" style="background:{bg};color:{fg}">유통경로관리</span></div>'
            f'<b>보고서</b><small>{fmt_date(fri)} · 시간 미정</small></div>')
    return ('<div class="cm-demobox" role="img" aria-label="mate 사용 흐름: 말로 일정을 등록하고, 마감 전에 알림을 받고, AI와 과제를 같이 시작하는 모습">'
            + me(1, "금요일까지 유통 보고서 내야 해")
            + mate(2, "카드를 확인해 주세요. 제출 시간은 정해져 있나요?" + card)
            + f'<div class="cm-s s3 cal"><div class="ok">캘린더에 등록됨</div><div class="wk">{days}</div></div>'
            + '<div class="cm-s s4 al"><b>3일 전 · 과제 시작 알림</b><span>지금 시작하면 여유 있게 끝낼 수 있어요.</span></div>'
            + me(5, "이 과제 같이 시작할래")
            + mate(6, "좋아요, 주제부터 정해 볼까요? <b>경로 갈등</b>(Channel Conflict) 사례는 어때요?"
                   '<div class="saved">용어 노트에 저장됨 · 경로 갈등</div>')
            + '</div><p class="cm-note" style="max-width:440px;margin:12px 0 0 auto;text-align:center">'
              '말하면 일정이 되고, 일정은 공부로 이어져요.</p>')


def page_login():
    left, right = st.columns([5, 4], gap="large")
    with left:
        H(hero())
        H('<h1 class="cm-h1">너의 하루를 챙기는<br><mark>가장 가까운 메이트</mark></h1>'
          '<p class="cm-lead">일정 관리부터 학업의 완성까지, 언제나 함께하는 mate. '
          '공지는 캡처하고 일정은 말로 알려 주세요. 캘린더는 알아서 채워지고, 과제를 시작할 땐 같이 해요. '
          '로그인하면 다음에 들어와도 그대로 이어져요.</p>')
        a, b, _ = st.columns([2, 2, 2])
        a.button("Google로 로그인", type="primary", on_click=st.login, width="stretch")
        b.button("로그인 없이 둘러보기", on_click=enter_guest, width="stretch")
        H('<p class="cm-note">로그인에는 구글 계정의 이름과 이메일만 사용해요. '
          '둘러보기로 들어가면 창을 닫을 때 내용이 사라져요.</p>')
    with right:
        H(demo_html())


# ─────────────────────────────────────────────────────────────
# 상태 초기화
# ─────────────────────────────────────────────────────────────
def init():
    ss = st.session_state
    ss.setdefault("onboarded", False)
    ss.setdefault("demo", False)
    ss.setdefault("ob_step", 1)
    ss.setdefault("page", "대화")
    ss.setdefault("profile", {"name": "", "school": "", "major": "", "grade": "", "kind": "한국인 학생",
                              "nation": "", "lang": "한국어"})
    ss.setdefault("events", [])
    ss.setdefault("messages", [])
    ss.setdefault("candidates", {})
    ss.setdefault("greeted", "")
    ss.setdefault("stages", {3: True, 2: True, 1: True, 0: True})
    ss.setdefault("study_id", "")
    ss.setdefault("plan_done", {})
    ss.setdefault("tt_rows", None)
    ss.setdefault("pending", None)
    ss.setdefault("notes", [])
    ss.setdefault("materials", [])
    ss.setdefault("cal_view", "월간")
    ss.setdefault("cal_sel", today())


def strip_samples():
    """직접 가입한 사용자의 일정에서 예시 과제·팀플을 뺀다."""
    ss = st.session_state
    if ss.get("demo") or not ss.get("events"):
        return
    keys = {(e["title"], e["details"]) for e in sample_tasks()}
    kept = [e for e in ss.events if (e.get("title"), e.get("details")) not in keys]
    if len(kept) != len(ss.events):
        ss.events = kept


def finish_onboarding(with_samples=False):
    ss = st.session_state
    ss.demo = bool(with_samples)
    rows = ss.tt_rows if ss.tt_rows is not None else SAMPLE_TIMETABLE
    ss.events = academic_events(ss.profile["school"]) + class_events(rows)
    if with_samples:
        ss.events += sample_tasks()
    ss.messages, ss.candidates, ss.greeted, ss.notes, ss.materials = [], {}, "", [], []
    ss.onboarded = True
    ss.page = "대화"


def quick_start():
    st.session_state.profile = {"name": "서현", "school": "세종대학교", "major": "경영학부", "grade": "3학년",
                                "kind": "한국인 학생", "nation": "", "lang": "한국어"}
    st.session_state.tt_rows = None
    finish_onboarding(True)


def reset_all():
    keep = {k: st.session_state[k] for k in ("guest", "loaded_for", "store_ok") if k in st.session_state}
    for k in list(st.session_state.keys()):
        del st.session_state[k]
    for k, v in keep.items():
        st.session_state[k] = v


# ─────────────────────────────────────────────────────────────
# 화면: 시작하기 (회원가입 → 학사일정·시간표 → 확인)
# ─────────────────────────────────────────────────────────────
def page_onboarding():
    ss = st.session_state
    step = ss.ob_step
    left, right = st.columns([5, 4], gap="large")
    with left:
        H(brand())
        H('<h1 class="cm-h1">너의 하루를 챙기는<br><mark>가장 가까운 메이트</mark></h1>'
          '<p class="cm-lead">LMS 공지, 단톡방, 강의계획서에 흩어진 과제와 시험을 대화 한 번으로 모으고, '
          '마감 3일 전부터 챙겨 주고, 시작할 땐 같이 공부해요. 유학생에게는 전공 용어를 모국어로 풀어 줘요.</p>')
        labels = ["내 정보", "학사일정·시간표", "확인"]
        H('<ol class="cm-steps">' + "".join(
            f'<li class="{"on" if i + 1 == step else ("done" if i + 1 < step else "")}">{l}</li>'
            for i, l in enumerate(labels)) + "</ol>")

        if step == 1:
            p = ss.profile
            a, b = st.columns(2)
            name = a.text_input("이름 또는 닉네임", value=p["name"] or user_name(), placeholder="예: 서현")
            school = b.selectbox("학교", SCHOOLS, index=SCHOOLS.index(p["school"]) if p["school"] in SCHOOLS else 0)
            a, b = st.columns(2)
            major = a.text_input("전공·학과", value=p["major"], placeholder="예: 경영학부")
            grades = ["1학년", "2학년", "3학년", "4학년", "대학원"]
            grade = b.selectbox("학년", grades, index=grades.index(p["grade"]) if p["grade"] in grades else 0)
            kind = st.radio("구분", ["한국인 학생", "외국인 유학생"], horizontal=True,
                            index=0 if p["kind"] == "한국인 학생" else 1)
            nation, lang = "", "한국어"
            if kind == "외국인 유학생":
                a, b = st.columns(2)
                nation = a.text_input("국적", value=p["nation"], placeholder="예: 일본")
                lang = b.selectbox("용어 해설을 받을 언어", ["English", "日本語", "中文"])
            H('<p class="cm-note">생년월일은 받지 않아요. 일정 관리에 필요한 정보만 물어봅니다.</p>')
            if st.button("다음: 학사일정 불러오기", type="primary"):
                if not name.strip():
                    st.error("이름이나 닉네임을 입력해 주세요.")
                else:
                    ss.profile = {"name": name.strip(), "school": school, "major": major.strip(),
                                  "grade": grade, "kind": kind, "nation": nation.strip(), "lang": lang}
                    ss.ob_step = 2
                    st.rerun()

        elif step == 2:
            school = ss.profile["school"]
            acad = academic_events(school)
            H(f'<div class="cm-h2">{esc(school)} 학사일정 {len(acad)}건을 불러왔어요 '
              '<span class="cm-demo">데모용 예시 일정</span></div>')
            H("".join(
                f'<div class="cm-row"><div class="t" style="width:150px">{fmt_date(dparse(e["date"]))}'
                + (f' ~ {dparse(e["end"]).month}/{dparse(e["end"]).day}' if e["end"] else "")
                + f'</div><div><div class="b">{esc(e["title"])}</div></div></div>' for e in acad))
            st.write("")
            H('<div class="cm-h2">에브리타임 시간표 캡처를 올려 주세요</div>')
            up = st.file_uploader("시간표 캡처", type=["png", "jpg", "jpeg"], label_visibility="collapsed")
            if up is not None and ai_ready():
                raw = up.getvalue()
                sig = hashlib.md5(raw).hexdigest()
                if ss.get("tt_sig") != sig:
                    with st.spinner("시간표를 읽고 있어요"):
                        rows, err = read_timetable(raw, getattr(up, "type", "") or "image/png")
                    ss.tt_sig = sig
                    ss.tt_msg = err or f"수업 {len(rows)}건을 읽었어요. 틀린 곳이 있으면 아래 표에서 고쳐 주세요."
                    ss.tt_ok = not err
                    if not err:
                        ss.tt_rows = rows
                        ss.tt_ver = ss.get("tt_ver", 0) + 1
                (st.success if ss.get("tt_ok") else st.warning)(ss.get("tt_msg", ""))
            elif up is not None:
                st.info("AI 키가 연결되지 않아 이미지를 읽지 못했어요. 아래 예시 표를 내 시간표에 맞게 고쳐 쓰면 돼요.")
            if ai_ready():
                H('<p class="cm-note">캡처를 올리면 AI가 수업을 읽어 아래 표를 채워요. 캡처가 없으면 예시 표를 고쳐 써도 돼요. '
                  '칸을 눌러 고치거나 맨 아래 줄에 수업을 추가할 수 있어요.</p>')
            else:
                H('<p class="cm-note">캡처가 없어도 괜찮아요. 아래 표가 인식 결과 예시예요. '
                  '칸을 눌러 고치거나 맨 아래 줄에 수업을 추가할 수 있어요.</p>')
            edited = st.data_editor(
                ss.tt_rows if ss.tt_rows is not None else SAMPLE_TIMETABLE,
                num_rows="dynamic", hide_index=True, key=f"tt_editor_{ss.get('tt_ver', 0)}",
                column_config={"요일": st.column_config.SelectboxColumn("요일", options=DAYS + [ONLINE], required=True,
                                                                     help="시간이 정해지지 않은 온라인 강의는 ‘온라인’을 고르세요."),
                               "시작": st.column_config.TextColumn("시작", help="예: 10:30"),
                               "종료": st.column_config.TextColumn("종료", help="예: 12:00")})
            a, b, _ = st.columns([1, 2, 3])
            if a.button("이전"):
                ss.ob_step = 1
                st.rerun()
            if b.button("다음: 확인하기", type="primary"):
                rows = edited if isinstance(edited, list) else edited.to_dict("records")
                ss.tt_rows = [r for r in rows if str(r.get("강의명") or "").strip()]
                ss.ob_step = 3
                st.rerun()

        else:
            p = ss.profile
            rows = ss.tt_rows if ss.tt_rows is not None else SAMPLE_TIMETABLE
            names = []
            for r in rows:
                if r["강의명"] not in names:
                    names.append(r["강의명"])
            who = f'{p["school"]} {p["major"]} {p["grade"]}'.strip()
            extra = f' · {p["nation"]} · 해설 언어 {p["lang"]}' if p["kind"] == "외국인 유학생" else ""
            H(f'<div class="cm-cand"><div class="b">{esc(p["name"])}님의 캠퍼스</div><dl>'
              f'<dt>소속</dt><dd>{esc(who)}{esc(extra)}</dd>'
              f'<dt>학사일정</dt><dd>{len(academic_events(p["school"]))}건 등록 예정</dd>'
              f'<dt>수업</dt><dd>{esc(", ".join(names))} (매주 반복 {len([r for r in rows if r.get("요일") in DAYS])}건)</dd>'
              '<dt>알림</dt><dd>마감 3일 전, 2일 전, 1일 전, 당일</dd></dl></div>')
            a, b, _ = st.columns([1, 2, 3])
            if a.button("이전"):
                ss.ob_step = 2
                st.rerun()
            if b.button("mate 시작하기", type="primary"):
                finish_onboarding(False)
                st.rerun()

    with right:
        t = today() + timedelta(days=5)
        H('<div style="height:54px"></div>'
          '<div class="cm-shot" style="margin-left:auto"><div class="bar"><span>LMS 공지사항</span><span>캡처</span></div>'
          '<b>[유통경로관리] 중간보고서 제출 안내</b><br>'
          f'제출 기한: <span class="cm-mark">{t.month}월 {t.day}일({DAYS[t.weekday()]}) 23:59</span><br>'
          '제출 방식: <span class="cm-mark">LMS 과제함 PDF</span><br>분량: A4 5매 이내</div>'
          '<div style="height:14px"></div>'
          '<div class="cm-cand" style="max-width:420px">' + chip("과제") +
          '<div class="b">유통경로관리 중간보고서</div><dl>'
          f'<dt>마감</dt><dd>{fmt_date(t)} 23:59</dd><dt>제출</dt><dd>LMS 과제함 PDF</dd>'
          f'<dt>알림</dt><dd>{fmt_date(t - timedelta(days=3))}부터 매일</dd></dl>'
          '<div class="cm-ok" style="margin-top:10px">캘린더에 등록됨</div></div>')
        st.write("")
        H('<p class="cm-note" style="max-width:420px">가입 없이 먼저 보고 싶다면 예시 프로필로 바로 들어가 보세요.</p>')
        st.button("예시 프로필로 바로 둘러보기", on_click=quick_start)


# ─────────────────────────────────────────────────────────────
# 화면: 오늘 (대화)
# ─────────────────────────────────────────────────────────────
def candidate_card(c):
    d = dparse(c["date"])
    is_task = c["category"] in ("과제", "시험")
    rows = [("과목", c["course"] or "미지정"), ("날짜", fmt_date(d)),
            ("시간", c["time"] or ("미정" if is_task else "종일"))]
    if c["location"]:
        rows.append(("장소", c["location"]))
    for line in (c["details"] or "").split("\n"):
        if ":" in line:
            k, v = line.split(":", 1)
            rows.append((k.strip(), v.strip()))
        elif line.strip():
            rows.append(("메모", line.strip()))
    tail = {"등록됨": '<div class="cm-ok" style="margin-top:10px">캘린더에 등록됨</div>',
            "취소": '<div class="cm-note" style="margin-top:10px">등록하지 않았어요.</div>',
            "대체됨": '<div class="cm-note" style="margin-top:10px">아래 새 카드로 바뀌었어요.</div>'}.get(c["state"], "")
    H('<div class="cm-cand">' + chip(c["category"]) + " " + cchip(c["course"])
      + f'<div class="b">{esc(c["title"])}</div><dl>'
      + "".join(f"<dt>{esc(k)}</dt><dd>{esc(v)}</dd>" for k, v in rows) + "</dl>" + tail + "</div>")
    if c["state"] != "확인 필요":
        return
    dup = find_dup(c)
    if dup:
        st.warning(f"같은 날에 비슷한 일정이 이미 있어요: {dup['title']}. 새로 추가하는 대신 기존 일정을 고칠 수 있어요.")
    no_time = is_task and not c["time"]
    if no_time:
        H('<p class="cm-note" style="margin:2px 0 6px">제출 시간이 정해지지 않았어요. 시간을 말해 주거나 아래에서 골라 주세요.</p>')
    cols = st.columns([2.4, 2, 1.2, 1.2, 1.2] if no_time else [2.4, 1.2, 1.2, 3.4])
    if cols[0].button("시간 미정으로 등록" if no_time else "캘린더에 등록", key="ok_" + c["id"], type="primary", width="stretch"):
        register(c)
        st.rerun()
    nxt = 1
    if no_time:
        if cols[1].button("23:59로 등록", key="t_" + c["id"], width="stretch"):
            c["time"] = "23:59"
            register(c)
            st.rerun()
        nxt = 2
    with cols[nxt].popover("수정"):
        with st.form("f_" + c["id"]):
            title = st.text_input("일정 이름", value=c["title"])
            cat = st.selectbox("구분", CATS, index=CATS.index(c["category"]))
            opts = ["미지정"] + courses()
            course = st.selectbox("과목", opts, index=opts.index(c["course"]) if c["course"] in opts else 0)
            day = st.date_input("날짜", value=d or today())
            tm = st.text_input("시간", value=c["time"], placeholder="예: 23:59 (비우면 미정)")
            det = st.text_area("메모", value=c["details"], height=80)
            if st.form_submit_button("고치기", type="primary"):
                c.update(title=title.strip() or c["title"], category=cat,
                         course="" if course == "미지정" else course, date=day.isoformat(),
                         time=(_hhmm(tm) or parse_time(tm)[0]) if tm.strip() else "", details=det.strip())
                st.rerun()
    if cols[nxt + 1].button("버리기", key="no_" + c["id"], width="stretch"):
        c["state"] = "취소"
        st.rerun()


def register(c):
    e = new_event(c["title"], c["category"], dparse(c["date"]), time=c["time"], course=c["course"],
                  location=c["location"], details=c["details"], source=c["source"])
    st.session_state.events.append(e)
    c["state"] = "등록됨"
    if c["category"] in ("과제", "시험"):
        first = dparse(c["date"]) - timedelta(days=3)
        when = "오늘" if first <= today() else fmt_date(first)
        say("assistant", f"등록했어요. {when}부터 마감일까지 매일 알려 드릴게요. "
            "시작하고 싶을 때 “이 과제 시작할래”라고 말해 주세요.")
    else:
        say("assistant", "캘린더에 등록했어요.")


def shot_html():
    n = notice_sample()
    return ('<div class="cm-shot"><div class="bar"><span>LMS 공지사항</span><span>예시 캡처</span></div>'
            f'<b>[{n["course"]}] {n["title"]}</b><br>제출 기한: {n["date"].month}월 {n["date"].day}일'
            f'({DAYS[n["date"].weekday()]}) {n["time"]}<br>제출 방식: {n["how"]}<br>분량: {n["size"]}</div>')


def ex_capture():
    ask("이 공지 캡처 등록해 줘", sample=True)


def ex_text():
    ask("다음 주 수요일 오후 2시에 유통 팀플 회의 있어")


def ex_start():
    ask("이 과제 이제 시작할래!")


def ex_term():
    ask("경로 갈등이 무슨 뜻이야?")


def end_focus():
    st.session_state.study_id = ""


def page_chat():
    ss = st.session_state
    ensure_greeting()
    prompt = st.chat_input("일정을 말하거나 과제를 같이 시작하자고 해 보세요",
                           accept_file=True, file_type=["png", "jpg", "jpeg", "pdf"])
    if prompt:
        text = (getattr(prompt, "text", None) or (prompt if isinstance(prompt, str) else "")).strip()
        files = getattr(prompt, "files", None) or []
        if files:
            f = files[0]
            say("user", (text + "\n\n" if text else "") + f"첨부: {f.name}")
            ss.pending = {"text": text, "file": {"data": f.getvalue(), "mime": getattr(f, "type", "") or "image/png", "name": f.name}}
        elif text:
            ask(text)

    H('<h1 class="cm-h1">일정부터 과제까지 <mark>여기서 말로</mark></h1>'
      '<p class="cm-lead">일정이 생기면 말하거나 공지 캡처를 올려 주세요. 과제를 시작할 때도 여기서 같이 해요.</p>')
    f = focus_task()
    if f:
        a, b = st.columns([5, 1.2])
        a.markdown(f'<div class="cm-alert" style="margin:0"><div class="k">지금 같이 하는 중</div>'
                   f'<div class="b">{esc(label(f))}</div>'
                   f'<div class="s">{fmt_date(dparse(f["date"]))} {esc(tlabel(f))} 마감 · {dday(dparse(f["date"]))}</div></div>',
                   unsafe_allow_html=True)
        b.button("여기까지 하기", on_click=end_focus, width="stretch")
    for m in ss.messages:
        with st.chat_message(m["role"], avatar=LOGO_IMG if m["role"] == "assistant" else ":material/person:"):
            if m.get("shot"):
                H(shot_html())
            st.markdown(fix_md(m["content"]), unsafe_allow_html=True)
            for cid in ([m["cand"]] if m.get("cand") else []) + list(m.get("cands") or []):
                if cid in ss.candidates:
                    candidate_card(ss.candidates[cid])
            if m.get("study") and get_event(m["study"]) and not ai_ready():
                if st.button("함께 학습 열기", key="st_" + m["id"], type="primary"):
                    go("함께 학습", study_id=m["study"])
                    st.rerun()
    if ss.get("pending"):
        pending = ss.pending
        with st.chat_message("assistant", avatar=LOGO_IMG):
            with st.spinner("생각하고 있어요"):
                try:
                    answer(pending)
                except Exception as e:
                    say("assistant", f"답을 만드는 중에 문제가 생겼어요 ({type(e).__name__}). 한 번 더 말해 줄래요?")
        if ss.get("pending") is pending:
            ss.pending = None
        st.rerun()
    H('<p class="cm-note" style="margin:14px 0 6px">이렇게 말해 보세요</p>')
    a, b, c, d, _ = st.columns([1, 1, 1, 1, 1.6])
    a.button("공지 캡처 올리기", on_click=ex_capture, width="stretch")
    b.button("말로 일정 등록", on_click=ex_text, width="stretch")
    c.button("과제 시작할래", on_click=ex_start, width="stretch")
    d.button("용어 물어보기", on_click=ex_term, width="stretch")


def page_today():
    t = today()
    al = alerts()
    H(f'<h1 class="cm-h1">{t.month}월 {t.day}일 {DAYS[t.weekday()]}요일, <mark>챙길 일 {len(al)}건</mark></h1>'
      '<p class="cm-lead">마감이 3일 안으로 들어온 일과 오늘 일정을 한눈에 봐요.</p>')
    left, right = st.columns([6, 5], gap="large")
    with left:
        H('<div class="cm-h2">마감 알림</div>')
        if not al:
            cheer("지금은 급한 마감이 없어요", "마감 3일 전이 되면 여기서 먼저 알려 드릴게요.")
        for e, k, title, sub in al:
            bg, fg = ev_color(e)
            H(f'<div class="cm-alert" style="border-left:6px solid {fg}"><div class="k">{esc(k)} · {esc(title)}</div>'
              f'<div class="b">{ICON.get(e["category"], "")} {esc(label(e))}</div>'
              f'<div class="s">{fmt_date(dparse(e["date"]))} {esc(tlabel(e))} 마감. {esc(sub)}</div></div>')
            a, b, _ = st.columns([1.3, 1.3, 2])
            if a.button("같이 시작하기" if e["status"] == "시작 전" else "이어서 하기", key="al_s_" + e["id"], width="stretch"):
                start_study(e)
                st.rerun()
            if b.button("제출했어요", key="al_d_" + e["id"], width="stretch"):
                e["status"] = "완료"
                st.session_state.praise = e["title"]
                st.rerun()
            st.write("")
    with right:
        for name, day in (("오늘 일정", t), ("내일 일정", t + timedelta(days=1))):
            H(f'<div class="cm-h2">{name}</div>')
            items = events_on(day)
            if not items:
                H(f'<div class="cm-empty">{name[:2]}은 등록된 일정이 없어요.</div>')
            else:
                H("".join(day_row(e) for e in items))
            st.write("")
        st.button("새 일정은 대화로 등록하기", on_click=go, args=("대화",))


# ─────────────────────────────────────────────────────────────
# 화면: 캘린더
# ─────────────────────────────────────────────────────────────
def ics_text():
    def stamp(d, tm):
        if tm:
            return f"{d.strftime('%Y%m%d')}T{tm.replace(':', '')}00"
        return d.strftime("%Y%m%d")

    def clean(s):
        return str(s).replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;").replace("\n", "\\n")

    L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//mate//KO", "CALSCALE:GREGORIAN",
         "X-WR-CALNAME:mate", "X-WR-TIMEZONE:Asia/Seoul"]
    for e in st.session_state.events:
        d = dparse(e["date"])
        if not d:
            continue
        L += ["BEGIN:VEVENT", f"UID:{e['id']}@campusmate", f"DTSTAMP:{now().strftime('%Y%m%dT%H%M%S')}",
              f"SUMMARY:{clean(('[' + e['category'] + '] ') + e['title'])}"]
        if e["time"]:
            L.append(f"DTSTART;TZID=Asia/Seoul:{stamp(d, e['time'])}")
            if e["end_time"]:
                L.append(f"DTEND;TZID=Asia/Seoul:{stamp(d, e['end_time'])}")
        else:
            end = (dparse(e["end"]) or d) + timedelta(days=1)
            L += [f"DTSTART;VALUE=DATE:{stamp(d, '')}", f"DTEND;VALUE=DATE:{stamp(end, '')}"]
        if e["weekly"]:
            u = dparse(e["until"])
            L.append("RRULE:FREQ=WEEKLY" + (f";UNTIL={u.strftime('%Y%m%d')}T145959Z" if u else ""))
        if e["location"]:
            L.append(f"LOCATION:{clean(e['location'])}")
        if e["details"]:
            L.append(f"DESCRIPTION:{clean(e['details'])}")
        if e["category"] in ("과제", "시험"):
            for n in (3, 2, 1):
                L += ["BEGIN:VALARM", "ACTION:DISPLAY", f"DESCRIPTION:{clean(e['title'])}",
                      f"TRIGGER:-P{n}D", "END:VALARM"]
        L.append("END:VEVENT")
    L.append("END:VCALENDAR")
    return "\r\n".join(L)


def day_row(e):
    bg, fg = ev_color(e)
    sub = e["category"] + (" · " + e["course"] if e["course"] and e["category"] != "수업" else "") \
        + (" · " + e["location"] if e["location"] else "")
    return (f'<div class="cm-row"><div class="t">{esc(tlabel(e) if e["time"] or e["category"] in ("과제", "시험") else "종일")}</div>'
            f'<div class="bar" style="background:{fg}"></div>'
            f'<div><div class="b">{ICON.get(e["category"], "")} {esc(e["title"])}</div>'
            f'<div class="s">{esc(sub)}</div></div></div>')


def cal_move(delta):
    ss = st.session_state
    sel = ss.cal_sel if isinstance(ss.get("cal_sel"), date) else today()
    if ss.get("cal_view") == "주간":
        ss.cal_sel = sel + timedelta(days=7 * delta)
        return
    y, m = sel.year, sel.month + delta
    if m < 1:
        y, m = y - 1, 12
    elif m > 12:
        y, m = y + 1, 1
    t = today()
    ss.cal_sel = t if (y, m) == (t.year, t.month) else date(y, m, 1)


def cal_today():
    st.session_state.cal_sel = today()


def is_span(e):
    return bool(not e["weekly"] and e["end"] and dparse(e["end"]) and dparse(e["date"]) and dparse(e["end"]) > dparse(e["date"]))


def month_html(y, m, show_cls, sel):
    out = '<div class="cm-cal"><div class="cm-calhd">' + "".join(f"<div>{x}</div>" for x in DAYS) + "</div>"
    spans = [e for e in st.session_state.events if is_span(e)]
    for week in pycal.Calendar(firstweekday=0).monthdatescalendar(y, m):
        ws, we = week[0], week[-1]
        cells, row = "", 2
        for i, day in enumerate(week):
            cls = "dn" + ("" if day.month == m else " out") + (" today" if day == today() else "") + (" sel" if day == sel else "")
            cells += f'<div class="{cls}" style="grid-column:{i + 1};grid-row:1"><span>{day.day}</span></div>'
        for e in spans:
            d0, d1 = dparse(e["date"]), dparse(e["end"])
            if d1 < ws or d0 > we:
                continue
            s, en = max(d0, ws), min(d1, we)
            bg, fg = ev_color(e)
            edge = ("border-top-left-radius:0;border-bottom-left-radius:0;" if d0 < ws else "") \
                + ("border-top-right-radius:0;border-bottom-right-radius:0;" if d1 > we else "")
            cells += (f'<div class="span" style="grid-column:{(s - ws).days + 1}/span {(en - s).days + 1};grid-row:{row};'
                      f'background:{bg};color:{fg};{edge}">{cal_text(e)}</div>')
            row += 1
        for i, day in enumerate(week):
            items = [e for e in events_on(day, include_classes=show_cls) if not is_span(e)]
            chips = ""
            for e in items[:3]:
                bg, fg = ev_color(e)
                done = "text-decoration:line-through;opacity:.55;" if e["status"] == "완료" and e["category"] in ("과제", "시험") else ""
                chips += f'<span class="e" style="background:{bg};color:{fg};{done}"><span>{cal_text(e)}</span></span>'
            if len(items) > 3:
                chips += f'<div class="more">+{len(items) - 3}개 더</div>'
            cells += f'<div class="stack{"" if day.month == m else " out"}" style="grid-column:{i + 1};grid-row:{row}">{chips}</div>'
        out += f'<div class="cm-wk">{cells}</div>'
    return out + "</div>"


def week_html(sel, show_cls):
    ws = sel - timedelta(days=sel.weekday())
    out = '<div class="cm-week">'
    for i in range(7):
        day = ws + timedelta(days=i)
        cls = "col" + (" today" if day == today() else "") + (" sel" if day == sel else "")
        body = ""
        for e in events_on(day, include_classes=show_cls):
            bg, fg = ev_color(e)
            sub = (e["course"] if e["course"] and e["category"] != "수업" else "") or e["location"]
            body += (f'<div class="w" style="background:{bg};color:{fg}"><small>{esc(tlabel(e))}</small>'
                     f'<b>{ICON.get(e["category"], "")} {esc(e["title"])}</b>'
                     + (f'<span>{esc(sub)}</span>' if sub else "") + "</div>")
        out += (f'<div class="{cls}"><div class="hd">{DAYS[i]} <b>{day.day}</b></div>'
                + (body or '<div class="none">일정 없음</div>') + "</div>")
    return out + "</div>"


def task_detail(e, where):
    """과제·시험 하나에 대해 남은 기간, 진행 상황, 추천 계획, 용어, 시작 버튼을 한곳에 보여 준다."""
    ss = st.session_state
    d = dparse(e["date"])
    n = (d - today()).days
    cls = "done" if e["status"] == "완료" else ("hot" if n <= 1 else "")
    plan = plan_for(e)
    done = ss.plan_done.setdefault(e["id"], [False] * len(plan))
    if len(done) != len(plan):
        done = ss.plan_done[e["id"]] = [False] * len(plan)
    todo = next((s for (_, s), ok in zip(plan, done) if not ok), "")
    H(f'<div class="cm-detail"><div class="top">{chip(e["category"])} {cchip(e["course"])}'
      f'<span class="cm-dday {cls}">{dday(d)}</span></div>'
      f'<div class="b">{esc(e["title"])}</div>'
      f'<div class="s">{fmt_date(d)} {esc(tlabel(e))} 마감 · {esc(e["status"])} · 계획 {sum(done)}/{len(plan)}단계</div>'
      + (f'<div class="now">오늘 할 일: {esc(todo)}</div>' if todo and e["status"] != "완료" else "") + "</div>")
    if e["status"] != "완료":
        if st.button("AI와 같이 시작하기" if e["status"] == "시작 전" else "AI와 이어서 하기",
                     key=f"go_{where}_{e['id']}", type="primary", width="stretch"):
            start_study(e)
            st.rerun()
    with st.expander("추천 학습 계획", expanded=False):
        for i, (when, s) in enumerate(plan):
            done[i] = st.checkbox(f"{when.month}/{when.day} · {s}", value=done[i], key=f"pl_{where}_{e['id']}_{i}")
    terms = [x for x in ss.notes if x["course"] and x["course"] == e["course"]]
    mats = materials_for(e["course"])
    with st.expander(f"강의자료 {len(mats)}개 · 용어 {len(terms)}개", expanded=False):
        if e["details"]:
            st.caption(e["details"])
        for m in mats[:4]:
            st.markdown(f"**{m['title']}**: {m['summary'][:160]}")
        for x in terms[:8]:
            st.markdown(f"**{x['ko']}**" + (f" ({x['tr']})" if x["tr"] else "") + (f": {x['summary']}" if x["summary"] else ""))
        if not mats and not terms:
            st.caption("이 과목으로 모은 강의자료와 용어가 아직 없어요. 강의자료 메뉴에서 올리거나 대화에서 물어보면 여기에 모여요.")


def event_editor(e, where):
    ss = st.session_state
    with st.popover("수정"):
        with st.form(f"ed_{where}_{e['id']}"):
            title = st.text_input("일정 이름", value=e["title"])
            day = st.date_input("날짜", value=dparse(e["date"]) or today())
            tm = st.text_input("시간", value=e["time"], placeholder="예: 23:59 (비우면 미정)")
            cats = ["과제", "시험", "팀플", "기타"]
            cat = st.selectbox("구분", cats, index=cats.index(e["category"]) if e["category"] in cats else 3)
            opts = ["미지정"] + courses()
            course = st.selectbox("과목", opts, index=opts.index(e["course"]) if e["course"] in opts else 0)
            status = st.selectbox("진행 상태", STATUS, index=STATUS.index(e["status"]) if e["status"] in STATUS else 0)
            det = st.text_area("메모", value=e["details"], height=70)
            if st.form_submit_button("저장", type="primary"):
                e.update(title=title.strip() or e["title"], date=day.isoformat(),
                         time=(_hhmm(tm) or parse_time(tm)[0]) if tm.strip() else "", category=cat,
                         course="" if course == "미지정" else course, status=status, details=det.strip())
                ss.cal_jump = day
                st.rerun()
        if st.button("이 일정 삭제", key=f"del_{where}_{e['id']}"):
            ss.events = [x for x in ss.events if x["id"] != e["id"]]
            st.rerun()


def page_calendar():
    ss = st.session_state
    if isinstance(ss.get("cal_jump"), date):
        ss.cal_sel = ss.cal_jump
    ss.cal_jump = None
    if not isinstance(ss.get("cal_sel"), date):
        ss.cal_sel = today()
    sel = ss.cal_sel
    y, m = sel.year, sel.month
    week = ss.get("cal_view") == "주간"
    ws = sel - timedelta(days=sel.weekday())
    we = ws + timedelta(days=6)
    title = f'{ws.month}월 {ws.day}일 <mark>~ {we.month}월 {we.day}일</mark>' if week else f'{y}년 <mark>{m}월</mark>'
    H(f'<h1 class="cm-h1">{title}</h1>')
    a, b, c, d, e5, _ = st.columns([1, 1, 1, 2, 1.8, 2.2])
    a.button("이전", on_click=cal_move, args=(-1,), width="stretch")
    b.button("오늘", on_click=cal_today, width="stretch")
    c.button("다음", on_click=cal_move, args=(1,), width="stretch")
    d.radio("보기", ["월간", "주간"], horizontal=True, key="cal_view", label_visibility="collapsed")
    show_cls = e5.toggle("수업도 표시", value=False, key="cal_cls")
    grid, side = st.columns([8, 3.6], gap="large")
    with grid:
        H(week_html(sel, show_cls) if week else month_html(y, m, show_cls, sel))
        names = [n for n in courses()]
        H('<div class="cm-legend">' + "".join(cchip(n) for n in names)
          + f'<span class="cm-chip" style="background:{ACAD[0]};color:{ACAD[1]}">학사일정</span>'
          + '<span class="sep"></span>' + "".join(chip(x) for x in CATS) + "</div>")
        H('<p class="cm-note">색은 과목, 아이콘은 일정 종류예요. 오른쪽에서 날짜를 고르면 그날 일정을 자세히 보고 고칠 수 있어요.</p>')
    with side:
        st.date_input("날짜 선택", key="cal_sel")
        H(f'<div class="cm-h2">{fmt_date(sel)}</div>')
        items = events_on(sel)
        if not items:
            H('<div class="cm-empty">이 날은 일정이 없어요.</div>')
        for ev in items:
            if ev["category"] in ("과제", "시험") and not ev["weekly"]:
                task_detail(ev, "cal")
                event_editor(ev, "cal")
            else:
                H(day_row(ev))
                if not ev["weekly"] and ev["category"] != "학사":
                    event_editor(ev, "cal")
        st.write("")
        with st.expander("일정 직접 추가"):
            with st.form("add_ev", clear_on_submit=True):
                title = st.text_input("일정 이름")
                cat = st.selectbox("구분", CATS[:3] + ["기타"])
                opts = ["미지정"] + courses()
                course = st.selectbox("과목", opts)
                tm = st.text_input("시간", placeholder="예: 14:30 (비우면 미정)")
                det = st.text_area("메모", height=70)
                if st.form_submit_button("추가", type="primary") and title.strip():
                    ss.events.append(new_event(title.strip(), cat, sel,
                                               time=(_hhmm(tm) or parse_time(tm)[0]) if tm.strip() else "",
                                               course="" if course == "미지정" else course, details=det.strip()))
                    st.rerun()
        st.download_button("캘린더 파일(.ics) 내려받기", data=ics_text().encode("utf-8"),
                           file_name="mate.ics", mime="text/calendar", width="stretch")


# ─────────────────────────────────────────────────────────────
# 화면: 시간표
# ─────────────────────────────────────────────────────────────
def _mins(s):
    try:
        h, m = str(s).split(":")
        return int(h) * 60 + int(m)
    except Exception:
        return None


def page_timetable():
    cls = [e for e in st.session_state.events if e["category"] == "수업" and e["weekly"]]
    online = [e for e in st.session_state.events if e["category"] == "수업" and not e["weekly"] and not e["date"]]
    H('<h1 class="cm-h1">이번 학기 <mark>시간표</mark></h1>'
      '<p class="cm-lead">캡처에서 읽어 온 수업이 매주 반복 일정으로 등록돼 있어요. 과목 색은 캘린더와 과제 화면에서도 똑같이 쓰여요.</p>')
    if not cls and not online:
        cheer("등록된 수업이 없어요", "설정에서 처음부터 다시 시작하면 시간표를 등록할 수 있어요.")
        return
    names = courses()
    starts = [_mins(e["time"]) for e in cls if _mins(e["time"]) is not None]
    ends = [_mins(e["end_time"]) for e in cls if _mins(e["end_time"]) is not None]
    h0 = min(9, (min(starts) // 60) if starts else 9)
    h1 = max(18, -(-max(ends) // 60) if ends else 18)
    wd = today().weekday()
    out = '<div class="cm-tt"><div class="hd"></div>' + "".join(
        f'<div class="hd{" on" if i == wd else ""}">{DAYS[i]}</div>' for i in range(5))
    out += '<div class="hours">' + "".join(f"<div>{h}</div>" for h in range(h0, h1)) + "</div>"
    for i in range(5):
        blocks = ""
        for e in cls:
            d0 = dparse(e["date"])
            s, en = _mins(e["time"]), _mins(e["end_time"])
            if not d0 or d0.weekday() != i or s is None:
                continue
            en = en if en and en > s else s + 60
            bg, fg = ev_color(e)
            blocks += (f'<div class="blk" style="top:{s - h0 * 60}px;height:{en - s - 3}px;background:{bg};color:{fg}">'
                       f'<b>{esc(e["title"])}</b><span>{esc(e["time"])}~{esc(e["end_time"])} {esc(e["location"])}</span></div>')
        out += f'<div class="col" style="height:{(h1 - h0) * 60}px">{blocks}</div>'
    H(out + "</div>")
    if online:
        H('<div class="cm-h2" style="margin-top:20px">온라인 강의</div>' + "".join(
            f'<div class="cm-row"><div class="bar" style="background:{ev_color(e)[1]}"></div>'
            f'<div><div class="b">{esc(e["title"])}</div><div class="s">정해진 시간 없이 듣는 강의</div></div></div>'
            for e in online))
    st.write("")
    total = sum((_mins(e["end_time"]) or 0) - (_mins(e["time"]) or 0) for e in cls)
    H(f'<p class="cm-note">{len(names)}과목, 주 {len(cls)}회, 주당 수업 {total // 60}시간 {total % 60:02d}분</p>')


# ─────────────────────────────────────────────────────────────
# 화면: 과제·시험
# ─────────────────────────────────────────────────────────────
def task_card(e):
    d = dparse(e["date"])
    n = (d - today()).days
    cls = "done" if e["status"] == "완료" else ("hot" if n <= 1 else "")
    bg, fg = ev_color(e)
    track = ""
    if e["status"] != "완료":
        seg = ""
        for k in (3, 2, 1, 0):
            seg += f'<i class="{"now" if n == k else ("on" if n < k else "")}" title="{STAGES[k][0]}: {STAGES[k][1]}"></i>'
        track = f'<div class="cm-track">{seg}</div>'
    H(f'<div class="cm-task" style="border-left:6px solid {fg}"><div class="top"><span>{chip(e["category"])} {cchip(e["course"])}</span>'
      f'<span class="cm-dday {cls}">{dday(d)}</span></div>'
      f'<div class="b">{esc(e["title"])}</div>'
      f'<div class="s">{fmt_date(d)} {esc(tlabel(e))}</div>{track}</div>')
    a, b, c = st.columns([1, 1.2, 0.7])
    if e["status"] == "시작 전":
        if a.button("시작", key="s_" + e["id"], width="stretch"):
            e["status"] = "진행 중"
            st.rerun()
    elif e["status"] == "진행 중":
        if a.button("완료", key="d_" + e["id"], width="stretch"):
            e["status"] = "완료"
            st.session_state.praise = e["title"]
            st.rerun()
    else:
        if a.button("되돌리기", key="u_" + e["id"], width="stretch"):
            e["status"] = "진행 중"
            st.rerun()
    if e["status"] != "완료":
        if b.button("같이 하기", key="g_" + e["id"], width="stretch"):
            start_study(e)
            st.rerun()
    with c.popover("⋯"):
        st.caption(e["details"] or "메모가 없어요.")
        st.caption(f"등록 경로: {e['source']}")
        if st.button("캘린더에서 보기", key="c_" + e["id"]):
            st.session_state.cal_jump = d
            go("캘린더")
            st.rerun()
        if st.button("삭제", key="x_" + e["id"]):
            st.session_state.events = [x for x in st.session_state.events if x["id"] != e["id"]]
            st.rerun()


def page_tasks():
    items = todo_items()
    left = len([e for e in items if e["status"] != "완료"])
    H(f'<h1 class="cm-h1">끝내야 할 일 <mark>{left}개</mark></h1>'
      '<p class="cm-lead">막대 네 칸은 마감 3일 전, 2일 전, 1일 전, 당일 알림이에요. 지나간 알림은 파란색, 오늘 알림은 분홍색으로 보여요. 카드 왼쪽 색은 과목 색이에요.</p>')
    if not items:
        cheer("등록된 과제나 시험이 없어요", "대화 화면에서 말로 알려 주면 여기에 모여요.")
        return
    cols = st.columns(3, gap="medium")
    for col, status in zip(cols, STATUS):
        group = [e for e in items if e["status"] == status]
        with col:
            H(f'<div class="cm-colhd">{status} <em>{len(group)}</em></div>')
            if not group:
                H('<div class="cm-empty">비어 있어요.</div>')
            for e in group:
                task_card(e)


def del_note(nid):
    st.session_state.notes = [n for n in st.session_state.notes if n["id"] != nid]


def review_notes():
    ask("용어 노트에 모아 둔 용어로 복습 퀴즈를 하나씩 내 줘")
    st.session_state.page = "대화"


def page_notes():
    ss = st.session_state
    notes = ss.notes
    k = lang_key()
    H(f'<h1 class="cm-h1">용어 노트 <mark>{len(notes)}개</mark></h1>'
      '<p class="cm-lead">대화에서 물어본 전공 용어가 과목별로 모여요. 시험 전에 여기서 한 번에 복습해요.</p>')
    if not notes:
        cheer("아직 모은 용어가 없어요", "대화에서 “경로 갈등이 무슨 뜻이야?”처럼 물어보면 여기에 자동으로 모여요.")
    else:
        groups = []
        for n in notes:
            g = n["course"] or "과목 미지정"
            if g not in groups:
                groups.append(g)
        a, b, c = st.columns([2, 3, 2])
        pick = a.selectbox("과목", ["전체"] + groups)
        q = b.text_input("찾기", placeholder="용어나 뜻으로 찾기")
        if ai_ready():
            c.write("")
            c.button("AI와 복습 퀴즈", on_click=review_notes, type="primary", width="stretch")
        for g in groups:
            if pick != "전체" and pick != g:
                continue
            rows = [n for n in notes if (n["course"] or "과목 미지정") == g
                    and (not q.strip() or q.strip().lower() in (n["ko"] + n["tr"] + n["summary"]).lower())]
            if not rows:
                continue
            H(f'<div class="cm-h2" style="margin-top:18px">{cchip(g) or esc(g)} <span class="cm-note">{len(rows)}개</span></div>')
            for n in rows:
                _, gl = glossary_entry(n["ko"])
                tr = (gl["t"]["en"] if k == "ko" else gl["t"][k]) if gl else n["tr"]
                summary = gl["d"][k] if gl else n["summary"]
                x, y = st.columns([12, 1])
                x.markdown(f'<div class="cm-term"><span class="b">{esc(n["ko"])}</span>'
                           + (f'<span class="o">{esc(tr)}</span>' if tr else "")
                           + (f'<p>{esc(summary)}</p>' if summary else "") + "</div>", unsafe_allow_html=True)
                y.button("✕", key="nd_" + n["id"], on_click=del_note, args=(n["id"],), help="노트에서 지우기")
    with st.expander("용어 직접 추가"):
        with st.form("add_note", clear_on_submit=True):
            ko = st.text_input("용어 (한국어)")
            tr = st.text_input("번역어나 원어", placeholder="예: Channel conflict")
            opts = ["미지정"] + courses()
            course = st.selectbox("과목", opts)
            summary = st.text_area("뜻", height=70)
            if st.form_submit_button("추가", type="primary") and ko.strip():
                add_note(ko, tr, "" if course == "미지정" else course, summary)
                st.rerun()


def add_material(title, course="", summary="", points=None, source=""):
    title = str(title or "").strip()[:60] or "제목 없는 자료"
    m = {"id": uid(), "title": title, "course": str(course or "").strip(),
         "summary": str(summary or "").strip()[:900],
         "points": [str(x).strip()[:200] for x in (points or []) if str(x).strip()][:8],
         "source": str(source or "")[:80], "at": today().isoformat()}
    st.session_state.materials.insert(0, m)
    return m


def materials_for(course):
    return [m for m in st.session_state.materials if course and m["course"] == course]


def read_material(data=None, mime="", text="", course=""):
    """강의자료를 읽어 요약, 핵심, 전공 용어를 뽑는다. (결과, 오류문구)"""
    lang = st.session_state.profile.get("lang", "한국어")
    k = LANGS.get(lang, "ko")
    prompt = (f"이것은 대학 강의자료다. 학생이 나중에 복습할 수 있게 정리해 JSON 객체 하나로만 답하라. 모든 설명은 {lang}로 쓴다. "
              "자료에 없는 내용은 지어내지 않는다. 키: "
              '"title"(자료 제목, 30자 이내), '
              f'"course"(다음 수강 과목 중 해당하는 이름 그대로: {", ".join(courses()) or "없음"}. 모르면 ""), '
              '"summary"(전체 내용을 서너 문장으로 요약), '
              '"points"(시험이나 과제에 중요한 핵심 내용 3~6개, 각 한 문장), '
              '"terms"(자료에 나온 전공 용어 최대 6개. 각 항목은 "ko"(한국어 용어), '
              f'"translated"({"영어 원어" if k == "ko" else lang + " 번역어"}), "summary"({lang}로 한 문장 뜻풀이)). '
              "전공 용어의 번역은 그 분야의 표준 용어를 쓴다."
              + (f" 사용자가 고른 과목은 {course}이다." if course else ""))
    parts = []
    if data:
        data, mime = shrink_image(data, mime)
        parts.append({"inline_data": {"mime_type": mime or "application/pdf", "data": base64.b64encode(data).decode()}})
    if text.strip():
        parts.append({"text": "강의자료 본문:\n" + text.strip()[:30000]})
    parts.append({"text": prompt})
    out, err = gemini_text({"contents": [{"parts": parts}],
                            "generationConfig": {"temperature": 0.2, "responseMimeType": "application/json"}}, budget=90)
    if err:
        return None, err
    res = _loose_json(out)
    if isinstance(res, list):
        res = next((x for x in res if isinstance(x, dict)), None)
    if not isinstance(res, dict) or not (res.get("summary") or res.get("points")):
        return None, "자료에서 정리할 내용을 찾지 못했어요. 글자가 잘 보이는 파일인지 확인해 주세요."
    return res, ""


def save_material(res, course="", title="", source=""):
    """읽은 결과를 강의자료와 용어 노트에 넣는다."""
    names = courses()
    c = course or str(res.get("course") or "").strip()
    if c and c not in names:
        c = find_course(c)[0] or c
    m = add_material(title or res.get("title"), c, res.get("summary"), res.get("points"), source)
    for tm in (res.get("terms") or [])[:6]:
        if isinstance(tm, dict):
            add_note(tm.get("ko"), tm.get("translated"), c, tm.get("summary"))
    return m


def del_material(mid):
    st.session_state.materials = [m for m in st.session_state.materials if m["id"] != mid]


def study_material(mid):
    m = next((x for x in st.session_state.materials if x["id"] == mid), None)
    if m:
        ask(f"‘{m['title']}’ 자료로 공부할래. 핵심부터 차근차근 설명해 줘")
        st.session_state.page = "대화"


def page_materials():
    ss = st.session_state
    mats = ss.materials
    H(f'<h1 class="cm-h1">강의자료 <mark>{len(mats)}개</mark></h1>'
      '<p class="cm-lead">강의자료를 올리면 요약과 핵심, 전공 용어를 뽑아 과목별로 모아 둬요. '
      '과제나 시험 공부를 할 때 AI가 이 내용을 참고해요. 원본 파일은 보관하지 않아요.</p>')
    with st.expander("자료 추가하기", expanded=not mats):
        up = st.file_uploader("강의자료 파일 (PDF, 이미지)", type=["pdf", "png", "jpg", "jpeg"], key=f"mat_up_{ss.get('mat_ver', 0)}")
        text = st.text_area("또는 내용을 붙여 넣기", height=110, key=f"mat_tx_{ss.get('mat_ver', 0)}",
                            placeholder="강의 슬라이드나 필기 내용을 붙여 넣어도 돼요.")
        a, b = st.columns(2)
        opts = ["자동으로 찾기"] + courses()
        course = a.selectbox("과목", opts, key=f"mat_co_{ss.get('mat_ver', 0)}")
        title = b.text_input("자료 이름 (비우면 자동)", key=f"mat_ti_{ss.get('mat_ver', 0)}", placeholder="예: 9주차 경로 갈등")
        course = "" if course == "자동으로 찾기" else course
        if st.button("정리해서 저장", type="primary"):
            if up is None and not text.strip():
                st.warning("파일을 올리거나 내용을 붙여 넣어 주세요.")
            elif up is not None and len(up.getvalue()) > 15_000_000:
                st.warning("파일이 너무 커요. 15MB보다 작은 파일로 올려 주세요.")
            elif ai_ready():
                with st.spinner("자료를 읽고 정리하고 있어요"):
                    res, err = read_material(up.getvalue() if up is not None else None,
                                             (getattr(up, "type", "") or "application/pdf") if up is not None else "",
                                             text, course)
                if err:
                    st.warning(err)
                else:
                    save_material(res, course, title.strip(), up.name if up is not None else "붙여 넣은 글")
                    ss.mat_ver = ss.get("mat_ver", 0) + 1
                    st.rerun()
            elif text.strip():
                add_material(title.strip() or text.strip()[:24], course, text.strip(), [], "붙여 넣은 글")
                ss.mat_ver = ss.get("mat_ver", 0) + 1
                st.rerun()
            else:
                st.warning("AI 키가 연결되지 않아 파일을 읽을 수 없어요. 내용을 붙여 넣으면 그대로 저장해 드려요.")
    if not mats:
        cheer("아직 저장한 자료가 없어요", "위에서 파일을 올리거나, 대화에 자료를 첨부해도 여기에 모여요.")
        return
    groups = []
    for m in mats:
        g = m["course"] or "과목 미지정"
        if g not in groups:
            groups.append(g)
    for g in groups:
        rows = [m for m in mats if (m["course"] or "과목 미지정") == g]
        H(f'<div class="cm-h2" style="margin-top:20px">{cchip(g) or esc(g)} <span class="cm-note">{len(rows)}개</span></div>')
        for m in rows:
            pts = "".join(f"<li>{esc(p)}</li>" for p in m["points"])
            H(f'<div class="cm-term"><span class="b">{esc(m["title"])}</span>'
              f'<span class="cm-note" style="margin-left:8px">{esc(m["at"])} · {esc(m["source"])}</span>'
              f'<p>{esc(m["summary"])}</p>' + (f'<ul class="cm-pts">{pts}</ul>' if pts else "") + "</div>")
            a, b, _ = st.columns([2, 1, 5])
            if ai_ready():
                a.button("이 자료로 공부하기", key="ms_" + m["id"], on_click=study_material, args=(m["id"],), width="stretch")
            b.button("삭제", key="md_" + m["id"], on_click=del_material, args=(m["id"],), width="stretch")


# ─────────────────────────────────────────────────────────────
# 화면: 함께 학습
# ─────────────────────────────────────────────────────────────
def draft_feedback(text, terms):
    body = text.strip()
    chars = len(re.sub(r"\s", "", body))
    paras = [p for p in re.split(r"\n\s*\n|\n", body) if p.strip()]
    sents = [s for s in re.split(r"(?<=[.!?。다요])\s+", body) if s.strip()]
    avg = (sum(len(s) for s in sents) / len(sents)) if sents else 0
    used = [t for t in terms if t in body]
    cited = bool(re.search(r"\(\d{4}\)|\d{4}\)|출처|참고문헌|https?://", body))
    res = [(chars >= 300, f"분량: 공백 제외 {chars}자" + ("" if chars >= 300 else ". 아직 짧아요. 주장마다 근거 문장을 하나씩 더해 보세요.")),
           (len(paras) >= 3, f"구성: {len(paras)}문단" + ("" if len(paras) >= 3 else ". 서론, 본론, 결론이 나뉘도록 문단을 나눠 보세요.")),
           (0 < avg <= 70, f"문장 길이: 평균 {avg:.0f}자" + ("" if 0 < avg <= 70 else ". 긴 문장은 두 개로 나누면 읽기 쉬워요.")),
           (bool(used), ("수업 용어 사용: " + ", ".join(used)) if used else "수업 용어: 수업에서 배운 개념어가 보이지 않아요. 용어 탭의 개념을 연결해 보세요."),
           (cited, "출처 표기: 있어요" if cited else "출처 표기: 찾지 못했어요. 인용한 자료의 저자와 연도를 적어 주세요.")]
    return res


def page_study():
    ss = st.session_state
    todo = [e for e in todo_items() if e["status"] != "완료"]
    H('<h1 class="cm-h1">같이 하면 <mark>시작이 쉬워요</mark></h1>')
    if not todo:
        st.info("진행할 과제나 시험이 없어요. ‘대화’ 화면에서 일정을 먼저 등록해 주세요.")
        return
    ids = [e["id"] for e in todo]
    idx = ids.index(ss.study_id) if ss.study_id in ids else 0
    pick = st.selectbox("무엇을 할까요?", ids, index=idx,
                        format_func=lambda i: f"{label(get_event(i))} ({dday(dparse(get_event(i)['date']))})")
    ss.study_id = pick
    e = get_event(pick)
    d = dparse(e["date"])
    k = lang_key()
    terms = GLOSSARY.get(e["course"], [])
    all_terms = terms or [g for v in GLOSSARY.values() for g in v]
    H(f'<p class="cm-lead">{chip(e["category"])} &nbsp;<b>{esc(label(e))}</b> · '
      f'{fmt_date(d)} {esc(e["time"])} 마감 · <span class="cm-dday">{dday(d)}</span></p>')
    H('<span class="cm-demo">데모 안내</span> <span class="cm-note">이 화면의 분석과 제안은 미리 준비한 규칙과 예시 자료로 만들어져요. '
      '실제 서비스에서는 AI가 올린 자료를 읽고 답합니다.</span>')
    st.write("")
    t1, t2, t3, t4, t5, t6 = st.tabs(["요구사항", "아이디어", "학습 계획", "용어·번역", "초안 피드백", "예상 문제"])

    with t1:
        rows = [("과목", e["course"] or "미지정"), ("마감", f"{fmt_date(d)} {e['time']}")]
        for line in (e["details"] or "").split("\n"):
            if ":" in line:
                a, b = line.split(":", 1)
                rows.append((a.strip(), b.strip()))
        H('<div class="cm-cand" style="border-width:1px;border-color:var(--line)"><dl>'
          + "".join(f"<dt>{esc(a)}</dt><dd>{esc(b)}</dd>" for a, b in rows) + "</dl></div>")
        have = {a for a, _ in rows}
        need = [x for x in (["제출", "분량", "주제"] if e["category"] == "과제" else ["범위", "방식"]) if x not in have]
        if need:
            st.warning("아직 확인되지 않은 항목: " + ", ".join(need) + ". 공지를 다시 보거나 교수님께 확인해 두면 좋아요.")
        else:
            st.success("제출에 필요한 정보가 모두 정리돼 있어요.")

    with t2:
        H('<div class="cm-h2">이런 방향은 어때요?</div>')
        for i, idea in enumerate(IDEAS.get(e["course"], GENERIC_IDEAS)):
            st.checkbox(idea, key=f"idea_{e['id']}_{i}")
        st.text_area("떠오르는 생각을 적어 두세요", key=f"memo_{e['id']}", height=100,
                     placeholder="예: 편의점 사례로 하고 싶은데 자료가 충분할지 모르겠음")

    with t3:
        steps = PLAN_STEPS.get(e["category"], PLAN_STEPS["과제"])
        span = max((d - today()).days, 0)
        done = ss.plan_done.setdefault(e["id"], [False] * len(steps))
        H(f'<div class="cm-h2">마감까지 {span}일, {len(steps)}단계로 나눴어요</div>')
        for i, s in enumerate(steps):
            when = today() + timedelta(days=round(i * span / (len(steps) - 1)))
            done[i] = st.checkbox(f"{fmt_date(when)} · {s}", value=done[i], key=f"plan_{e['id']}_{i}")
        st.progress(sum(done) / len(steps), text=f"{sum(done)}/{len(steps)} 단계 완료")

    with t4:
        q = st.text_input("용어 찾기", placeholder="예: 갈등, channel, 尺度")
        shown = [g for g in all_terms if not q.strip() or any(q.strip().lower() in v.lower() for v in g["t"].values())]
        if not shown:
            H('<div class="cm-empty">용어집에 없는 말이에요. 다른 단어로 찾아보세요.</div>')
        for g in shown:
            other = g["t"]["en"] if k == "ko" else g["t"][k]
            body = g["d"][k]
            sub = f'<p style="color:var(--mute)">{esc(g["d"]["ko"])}</p>' if k != "ko" else ""
            H(f'<div class="cm-term"><span class="b">{esc(g["t"]["ko"])}</span><span class="o">{esc(other)}</span>'
              f'<p>{esc(body)}</p>{sub}</div>')
        H('<div class="cm-h2" style="margin-top:18px">강의자료에서 용어 찾아 풀이하기</div>')
        src = st.text_area("강의자료 문장을 붙여 넣어 보세요", height=110, key=f"src_{e['id']}",
                           placeholder="예: 제조업체가 직영 온라인몰을 열면 기존 대리점과 경로 갈등이 발생할 수 있다.")
        if src.strip():
            found = [g for g in [x for v in GLOSSARY.values() for x in v]
                     if any(v.lower() in src.lower() for v in (g["t"]["ko"], g["t"]["en"], g["t"]["ja"], g["t"]["zh"]))]
            if found:
                for g in found:
                    st.markdown(f"**{g['t']['ko']}** ({g['t']['en'] if k == 'ko' else g['t'][k]}): {g['d'][k]}")
            else:
                st.caption("이 문장에서는 용어집에 있는 전공 용어를 찾지 못했어요.")
            st.caption("데모에서는 용어 단위 풀이만 제공해요. 문장 전체 번역은 실제 서비스에서 지원할 예정이에요.")

    with t5:
        draft = st.text_area("초안을 붙여 넣으면 기본 점검을 해 드려요", height=220, key=f"draft_{e['id']}")
        if draft.strip():
            for ok, msg in draft_feedback(draft, [g["t"]["ko"] for g in all_terms]):
                (st.success if ok else st.warning)(msg)
        else:
            H('<p class="cm-note">분량, 문단 구성, 문장 길이, 수업 용어 사용, 출처 표기를 확인해요.</p>')

    with t6:
        rnd = random.Random(e["id"])
        qs = all_terms[:]
        rnd.shuffle(qs)
        qs = qs[:4]
        with st.form(f"quiz_{e['id']}"):
            answers = []
            for i, g in enumerate(qs):
                others = [x["t"]["ko"] for x in all_terms if x is not g]
                rnd.shuffle(others)
                opts = others[:3] + [g["t"]["ko"]]
                rnd.shuffle(opts)
                answers.append(st.radio(f"{i + 1}. {g['d'][k]}", opts, index=None, key=f"q_{e['id']}_{i}"))
            sub = st.form_submit_button("채점하기", type="primary")
        if sub:
            score = sum(1 for a, g in zip(answers, qs) if a == g["t"]["ko"])
            (st.success if score == len(qs) else st.info)(f"{len(qs)}문제 중 {score}문제 맞혔어요.")
            for a, g in zip(answers, qs):
                if a != g["t"]["ko"]:
                    st.caption(f"정답: {g['t']['ko']} · {g['d']['ko']}")


# ─────────────────────────────────────────────────────────────
# 화면: 설정
# ─────────────────────────────────────────────────────────────
def page_settings():
    ss = st.session_state
    p = ss.profile
    H('<h1 class="cm-h1">설정</h1>')
    a, b = st.columns(2, gap="large")
    with a:
        H('<div class="cm-h2">내 정보</div>')
        with st.form("prof"):
            name = st.text_input("이름 또는 닉네임", value=p["name"])
            school = st.selectbox("학교", SCHOOLS, index=SCHOOLS.index(p["school"]) if p["school"] in SCHOOLS else 0)
            major = st.text_input("전공·학과", value=p["major"])
            langs = list(LANGS.keys())
            lang = st.selectbox("용어 해설 언어", langs, index=langs.index(p["lang"]) if p["lang"] in langs else 0)
            if st.form_submit_button("저장", type="primary"):
                p.update(name=name.strip() or p["name"], school=school, major=major.strip(), lang=lang)
                st.toast("내 정보를 저장했어요.")
    with b:
        H('<div class="cm-h2">마감 알림 시점</div>')
        for n in (3, 2, 1, 0):
            ss.stages[n] = st.toggle(f"{STAGES[n][0]} · {STAGES[n][1]}", value=ss.stages.get(n, True), key=f"stg_{n}")
        st.write("")
        H('<div class="cm-h2">외부 캘린더</div>')
        st.download_button("캘린더 파일(.ics) 내려받기", data=ics_text().encode("utf-8"),
                           file_name="mate.ics", mime="text/calendar")
        st.write("")
        H('<div class="cm-h2">데모 초기화</div>')
        st.button("처음부터 다시 시작", on_click=reset_all)
    st.divider()
    H('<p class="cm-note">' + ai_status() + '사진 인식: ' + ('AI 연결됨. 시간표와 공지 캡처를 실제로 읽어요.' if ai_ready() else 'AI 키 없음. 예시 데이터로 동작해요.')
      + ' ' + ('대화도 AI가 이해하고 답해요.' if ai_ready() else '대화 이해는 규칙 기반이에요.') + ' 학사일정은 예시 데이터입니다. '
      + ('로그인 중이라 내용이 자동 저장돼요.' if logged_in() and st.session_state.get('store_ok') else '지금은 저장되지 않아서 창을 닫으면 내용이 사라져요.') + '</p>')


# ─────────────────────────────────────────────────────────────
# 실행
# ─────────────────────────────────────────────────────────────
NAV = [("대화", ":material/forum:", page_chat),
       ("오늘 할 일", ":material/today:", page_today),
       ("캘린더", ":material/calendar_month:", page_calendar),
       ("과제·시험", ":material/checklist:", page_tasks),
       ("용어 노트", ":material/bookmark:", page_notes),
       ("강의자료", ":material/folder_open:", page_materials),
       ("함께 학습", ":material/menu_book:", page_study),
       ("시간표", ":material/grid_view:", page_timetable),
       ("설정", ":material/settings:", page_settings)]


def render():
    ss = st.session_state
    hide = '<style>[data-testid="stSidebar"],[data-testid="stSidebarCollapsedControl"]{display:none;}</style>'
    if auth_on() and not logged_in() and not ss.get("guest"):
        H(hide)
        page_login()
        return
    if logged_in():
        load_user()
    if not ss.onboarded:
        H(hide)
        page_onboarding()
        return
    strip_samples()
    with st.sidebar:
        H(brand())
        n_alert = len(alerts())
        for name, icon, _ in NAV:
            if name == "함께 학습" and ai_ready():
                continue
            label = f"{name}  ({n_alert})" if name == "오늘 할 일" and n_alert else name
            st.button(label, key="nav_" + name, icon=icon, width="stretch",
                      type="primary" if ss.page == name else "secondary", on_click=go, args=(name,))
        p = ss.profile
        if logged_in():
            state = "자동 저장 켜짐" if ss.get("store_ok") else "저장 안 됨"
            acct = f'<br>{esc(user_email())}<br>{state}'
        elif auth_on():
            acct = "<br>둘러보기 중 · 저장 안 됨"
        else:
            acct = ""
        H(f'<div class="cm-me"><b>{esc(p["name"])}</b><br>{esc(p["school"])} {esc(p["major"])} {esc(p["grade"])}'
          f'<br>해설 언어: {esc(p["lang"])}{acct}</div>')
        if logged_in():
            st.button("로그아웃", key="logout", icon=":material/logout:", on_click=st.logout, width="stretch")
        elif auth_on():
            st.button("로그인하기", key="to_login", icon=":material/login:", on_click=leave_guest, width="stretch")
    if ss.get("store_msg"):
        st.warning(ss.store_msg)
    if ss.get("praise"):
        st.toast(f"수고했어요! ‘{ss.praise}’ 끝!", icon="🎓")
        ss.praise = ""
    if ss.page == "함께 학습" and ai_ready():
        ss.page = "대화"
    dict((n, f) for n, _, f in NAV).get(ss.page, page_chat)()


def main():
    init()
    render()
    save_user()


main()
